# Outputs for AWS FinOps Demo

output "deployment_summary" {
  description = "Summary of deployed resources"
  value = {
    region = var.aws_region
    project = var.project_name
    environment = var.environment
    
    teams = {
      team_a = {
        name = var.teams["team-a"].name
        description = var.teams["team-a"].description
        tagging = var.teams["team-a"].tagging
      }
      team_b = {
        name = var.teams["team-b"].name
        description = var.teams["team-b"].description
        tagging = var.teams["team-b"].tagging
      }
    }
    
    resource_counts = {
      ec2_instances = {
        team_a = var.resource_distribution.ec2["team-a"]
        team_b = var.resource_distribution.ec2["team-b"]
        total = var.resource_distribution.ec2["team-a"] + var.resource_distribution.ec2["team-b"]
      }
      ebs_volumes = {
        team_a = var.resource_distribution.ebs["team-a"]
        team_b = var.resource_distribution.ebs["team-b"]
        total = var.resource_distribution.ebs["team-a"] + var.resource_distribution.ebs["team-b"]
      }
      s3_buckets = {
        team_a = var.resource_distribution.s3["team-a"]
        team_b = var.resource_distribution.s3["team-b"]
        total = var.resource_distribution.s3["team-a"] + var.resource_distribution.s3["team-b"]
      }
      dynamodb_tables = {
        team_a = var.resource_distribution.dynamodb["team-a"]
        team_b = var.resource_distribution.dynamodb["team-b"]
        total = var.resource_distribution.dynamodb["team-a"] + var.resource_distribution.dynamodb["team-b"]
      }
    }
  }
}

output "security_group_id" {
  description = "ID of the security group"
  value       = aws_security_group.finops_demo.id
}

output "ec2_instances" {
  description = "EC2 instance details"
  value = {
    team_a = [
      for instance in aws_instance.team_a : {
        id = instance.id
        name = instance.tags["Name"]
        private_ip = instance.private_ip
        public_ip = instance.public_ip
        instance_type = instance.instance_type
      }
    ]
    team_b = [
      for instance in aws_instance.team_b : {
        id = instance.id
        name = instance.tags["Name"]
        private_ip = instance.private_ip
        public_ip = instance.public_ip
        instance_type = instance.instance_type
      }
    ]
  }
}

output "ebs_volumes" {
  description = "EBS volume details"
  value = {
    team_a = [
      for volume in aws_ebs_volume.team_a : {
        id = volume.id
        name = volume.tags["Name"]
        size = volume.size
        type = volume.type
        availability_zone = volume.availability_zone
      }
    ]
    team_b = [
      for volume in aws_ebs_volume.team_b : {
        id = volume.id
        name = volume.tags["Name"]
        size = volume.size
        type = volume.type
        availability_zone = volume.availability_zone
      }
    ]
  }
}

output "s3_buckets" {
  description = "S3 bucket details"
  value = {
    team_a = [
      for bucket in aws_s3_bucket.team_a : {
        id = bucket.id
        name = bucket.tags["Name"]
        arn = bucket.arn
      }
    ]
    team_b = [
      for bucket in aws_s3_bucket.team_b : {
        id = bucket.id
        name = bucket.tags["Name"]
        arn = bucket.arn
      }
    ]
  }
}

output "dynamodb_tables" {
  description = "DynamoDB table details"
  value = {
    team_a = [
      for table in aws_dynamodb_table.team_a : {
        id = table.id
        name = table.tags["Name"]
        arn = table.arn
        billing_mode = table.billing_mode
      }
    ]
    team_b = [
      for table in aws_dynamodb_table.team_b : {
        id = table.id
        name = table.tags["Name"]
        arn = table.arn
        billing_mode = table.billing_mode
      }
    ]
  }
}

output "cost_analysis_instructions" {
  description = "Instructions for cost analysis"
  value = <<-EOT
    ========================================
    AWS FINOPS DEMO - COST ANALYSIS GUIDE
    ========================================
    
    RESOURCE DISTRIBUTION:
    Team A (Larger team, fully tagged):
      - ${var.resource_distribution.ec2["team-a"]} EC2 instances
      - ${var.resource_distribution.ebs["team-a"]} EBS volumes
      - ${var.resource_distribution.s3["team-a"]} S3 buckets
      - ${var.resource_distribution.dynamodb["team-a"]} DynamoDB tables
    
    Team B (Smaller team, mixed tagging):
      - ${var.resource_distribution.ec2["team-b"]} EC2 instances (tagged)
      - ${var.resource_distribution.ebs["team-b"]} EBS volumes (tagged)
      - ${var.resource_distribution.s3["team-b"]} S3 buckets (untagged)
      - ${var.resource_distribution.dynamodb["team-b"]} DynamoDB tables (untagged)
    
    COST ANALYSIS STEPS:
    1. Wait 2-3 days for cost data to accumulate
    2. Go to AWS Cost Explorer
    3. Filter by tags: Team = team-a or team-b
    4. Compare costs between tagged and untagged resources
    5. Analyze cost allocation effectiveness
    
    EXPECTED RESULTS:
    - Team A should have complete cost visibility
    - Team B should show partial cost visibility
    - Untagged resources will appear as "unallocated"
    
    CLEANUP:
    Run: terraform destroy
    EOT
} 