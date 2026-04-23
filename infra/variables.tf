variable "project_name" {
  description = "Nombre único para el proyecto"
  type        = string
  default     = "dc-dashboard-diego-2026" # Cámbialo si es necesario
}

variable "aws_region" {
  type    = string
  default = "us-east-1"
}