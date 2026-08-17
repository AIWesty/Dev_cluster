
terraform {
  required_version = ">= 1.0"

  required_providers {
    kubernetes = { 
        source = "hashicorp/kubernetes"
        version = "3.2.1"
    }
  }
}

provider "kubernetes" {
  config_path = "C:/Users/user1/.kube/config"
}