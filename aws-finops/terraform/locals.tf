# Common tags for all resources
locals {
  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    Owner       = "finops-admin"
    Purpose     = "cost-analysis-demo"
  }
  
  # Team-specific tags
  team_tags = {
    team-a = merge(local.common_tags, {
      Team        = "team-a"
      CostCenter  = "finops-001"
    })
    team-b = merge(local.common_tags, {
      Team        = "team-b"
      CostCenter  = "finops-002"
    })
  }
  
  # Resource naming convention
  name_prefix = var.project_name
}

# Data sources
data "aws_region" "current" {}

data "aws_caller_identity" "current" {}

# Get default VPC
data "aws_vpc" "default" {
  default = true
}

# Get default subnets
data "aws_subnets" "default" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
}

# Get latest Amazon Linux 2 AMI
data "aws_ami" "amazon_linux_2" {
  most_recent = true
  owners      = ["amazon"]
  
  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }
  
  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
} 