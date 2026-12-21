terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "notes_api" {
  name = "notes-api:latest"

  build {
    context = "."
  }
}

resource "docker_container" "notes_api" {
  name  = "notes-api-container"
  image = docker_image.notes_api.image_id

  ports {
    internal = 5000
    external = 5000
  }
}
