provider "aws" {
  region = var.aws_region
}

# 1. Crear el Repositorio de Imágenes (ECR)
resource "aws_ecr_repository" "app" {
  name         = "${var.project_name}-repo"
  force_delete = true
  image_scanning_configuration {
    scan_on_push = true
  }
}

# 2. Red Básica (VPC y Subnets)
resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
}

resource "aws_subnet" "public" {
  count                   = 2
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.${count.index}.0/24"
  availability_zone       = data.aws_availability_zones.available.names[count.index]
  map_public_ip_on_launch = true
}

data "aws_availability_zones" "available" {}

resource "aws_internet_gateway" "gw" {
  vpc_id = aws_vpc.main.id
}

resource "aws_route_table" "rc" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.gw.id
  }
}

resource "aws_route_table_association" "a" {
  count          = 2
  subnet_id      = aws_subnet.public[count.index].id
  route_table_id = aws_route_table.rc.id
}

# 3. Security Groups (El "Firewall")
resource "aws_security_group" "lb" {
  name   = "${var.project_name}-lb-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_security_group" "ecs_tasks" {
  name   = "${var.project_name}-ecs-tasks-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port       = 8501
    to_port         = 8501
    protocol        = "tcp"
    security_groups = [aws_security_group.lb.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# 4. Balanceador de Carga (ALB) - Aquí obtienes tu URL
resource "aws_lb" "main" {
  name               = "${var.project_name}-alb"
  internal           = false
  load_balancer_type = "application"
  security_groups    = [aws_security_group.lb.id]
  subnets            = aws_subnet.public.*.id
}

resource "aws_lb_target_group" "app" {
  # ... (resto de tu config)
  port        = 8501
  protocol    = "HTTP"
  target_type = "ip"
  vpc_id      = aws_vpc.main.id

  health_check {
    path                = "/_stcore/health"
    port                = "8501"
    protocol            = "HTTP"
    matcher             = "200"
    interval            = 60 # Revisa cada minuto
    timeout             = 30 # Espera 30 segundos la respuesta
    healthy_threshold   = 2
    unhealthy_threshold = 5 # No lo mates hasta que falle 5 veces
  }
}

resource "aws_lb_listener" "front_end" {
  load_balancer_arn = aws_lb.main.arn
  port              = "80"
  protocol          = "HTTP"

  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.app.arn
  }
}

# 5. Cluster de ECS (Fargate)
resource "aws_ecs_cluster" "main" {
  name = "${var.project_name}-cluster"
}
# 6. Definición de la Tarea (Qué va a correr)
resource "aws_ecs_task_definition" "app" {
  family                   = "dc-dashboard-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  execution_role_arn       = "arn:aws:iam::261142222560:role/ecsTaskExecutionRole" # Asegúrate que este rol exista o créalo

  container_definitions = jsonencode([
    {
      name  = "dc-dashboard-app"
      image = "261142222560.dkr.ecr.us-east-1.amazonaws.com/dc-dashboard-diego-2026-repo:latest"
      portMappings = [
        {
          containerPort = 8501
          hostPort      = 8501
        }
      ]
    }
  ])
}

# 7. El Servicio (Mantiene el contenedor vivo)
resource "aws_ecs_service" "main" {
  name            = "dc-dashboard-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.app.arn
  desired_count   = 1
  launch_type     = "FARGATE"

  # AÑADE ESTA LÍNEA (Dales 2 minutos de gracia)
  health_check_grace_period_seconds = 120

  network_configuration {
    subnets          = aws_subnet.public.*.id
    assign_public_ip = true
    security_groups  = [aws_security_group.ecs_tasks.id]
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.app.arn
    container_name   = "dc-dashboard-app"
    container_port   = 8501
  }
}