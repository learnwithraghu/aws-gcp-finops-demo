# AWS Configuration
variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "eu-central-1"
}

# Project Configuration
variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "finops-demo"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "demo"
}

# Team Configuration
variable "teams" {
  description = "Team configurations"
  type = map(object({
    name        = string
    description = string
    tagging     = string
  }))
  default = {
    team-a = {
      name        = "Team A"
      description = "Larger team with all resources tagged"
      tagging     = "full"
    }
    team-b = {
      name        = "Team B"
      description = "Smaller team with mixed tagging"
      tagging     = "mixed"
    }
  }
}

# Resource Distribution
variable "resource_distribution" {
  description = "Resource distribution across teams"
  type = object({
    ec2 = map(number)
    ebs = map(number)
    s3  = map(number)
    dynamodb = map(number)
  })
  default = {
    ec2 = {
      team-a = 3
      team-b = 1
    }
    ebs = {
      team-a = 4
      team-b = 1
    }
    s3 = {
      team-a = 2
      team-b = 1
    }
    dynamodb = {
      team-a = 2
      team-b = 1
    }
  }
}

# EC2 Configuration
variable "ec2_instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "ec2_root_volume_size" {
  description = "EC2 root volume size in GB"
  type        = number
  default     = 8
}

# EBS Configuration
variable "ebs_volume_sizes" {
  description = "EBS volume sizes in GB"
  type        = list(number)
  default     = [8, 10, 15, 20]
}

variable "ebs_volume_type" {
  description = "EBS volume type"
  type        = string
  default     = "gp2"
}

# S3 Configuration
variable "s3_versioning" {
  description = "Enable S3 versioning"
  type        = bool
  default     = true
}

variable "s3_lifecycle_rules" {
  description = "Enable S3 lifecycle rules"
  type        = bool
  default     = true
}

# DynamoDB Configuration
variable "dynamodb_billing_mode" {
  description = "DynamoDB billing mode"
  type        = string
  default     = "PAY_PER_REQUEST"
}

# Security Configuration
variable "security_group_name" {
  description = "Name of the security group"
  type        = string
  default     = "finops-demo-sg"
}

variable "allowed_cidr_blocks" {
  description = "CIDR blocks allowed for SSH/HTTP access"
  type        = list(string)
  default     = ["0.0.0.0/0"]
} 