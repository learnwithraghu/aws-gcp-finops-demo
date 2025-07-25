terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  
  backend "s3" {
    bucket = "askdevops-s3-terraform-backend"
    key    = "aws-finops-demo/terraform.tfstate"
    region = "eu-central-1"
    
    # Optional: Enable state locking with DynamoDB
    # dynamodb_table = "terraform-state-lock"
    # encrypt        = true
  }
}

provider "aws" {
  region = "eu-central-1"
  
  default_tags {
    tags = {
      Project     = "finops-demo"
      Environment = "demo"
      Owner       = "finops-admin"
      Purpose     = "cost-analysis-demo"
    }
  }
} 