output "application_url" {
  description = "URL to access the InfraGuard application"
  value       = "http://localhost:${var.web_port}"
}

output "docker_network_name" {
  description = "Name of the Docker network"
  value       = docker_network.infraguard.name
}

output "application_container" {
  description = "Name of the Nginx container"
  value       = docker_container.nginx.name
}