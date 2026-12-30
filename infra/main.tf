
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

# Docker network
resource "docker_network" "infraguard" {
  name = "infraguard-network"
}

# Quotes API image
resource "docker_image" "quotes_api" {
  name = "quotes-api:latest"

  build {
    context = "../quotes-api"
  }
}

# Web image
resource "docker_image" "web" {
  name = "infraguard-web:latest"

  build {
    context = "../web"
  }
}

# Nginx image
resource "docker_image" "nginx" {
  name = "nginx:alpine"
}

# PostgreSQL volume
resource "docker_volume" "postgres_data" {
  name = "infraguard-postgres-data"
}

# PostgreSQL container
resource "docker_container" "db" {
  name  = "infraguard-db"
  image = "postgres:16-alpine"

  env = [
    "POSTGRES_DB=${var.db_name}",
    "POSTGRES_USER=${var.db_user}",
    "POSTGRES_PASSWORD=${var.db_password}"
  ]

  volumes {
    volume_name    = docker_volume.postgres_data.name
    container_path = "/var/lib/postgresql/data"
  }

  networks_advanced {
    name    = docker_network.infraguard.name
    aliases = ["db"]
  }
}

# Web container
resource "docker_container" "web" {
  name  = "infraguard-web"
  image = docker_image.web.image_id

  env = [
    "QUOTES_URL=http://quotes-api:5000/quote"
  ]

  networks_advanced {
    name    = docker_network.infraguard.name
    aliases = ["web"]
  }
}

# Quotes API container
resource "docker_container" "quotes_api" {
  name  = "infraguard-quotes-api"
  image = docker_image.quotes_api.image_id

  env = [
    "DB_HOST=db",
    "DB_NAME=${var.db_name}",
    "DB_USER=${var.db_user}",
    "DB_PASSWORD=${var.db_password}"
  ]

  networks_advanced {
    name    = docker_network.infraguard.name
    aliases = ["quotes-api"]
  }
}

# Nginx container
resource "docker_container" "nginx" {
  name  = "infraguard-nginx"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.web_port
  }

  volumes {
    host_path      = abspath("${path.module}/../nginx/nginx.conf")
    container_path = "/etc/nginx/nginx.conf"
    read_only      = true
  }

  networks_advanced {
    name = docker_network.infraguard.name
  }
}
