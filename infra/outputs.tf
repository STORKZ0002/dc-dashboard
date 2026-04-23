output "alb_dns_name" {
  description = "URL pública del Dashboard (Entregar esta URL)"
  value       = aws_lb.main.dns_name
}

output "ecr_repository_url" {
  description = "URL del repositorio para subir la imagen de Docker"
  value       = aws_ecr_repository.app.repository_url
}