# S3 Buckets for Team A (Tagged)
resource "aws_s3_bucket" "team_a" {
  count = var.resource_distribution.s3["team-a"]
  
  bucket = "${local.name_prefix}-team-a-s3-${count.index + 1}-${random_string.bucket_suffix.result}"
  
  tags = merge(local.team_tags["team-a"], {
    Name = "${local.name_prefix}-team-a-s3-${count.index + 1}"
  })
}

# S3 Buckets for Team B (Untagged)
resource "aws_s3_bucket" "team_b" {
  count = var.resource_distribution.s3["team-b"]
  
  bucket = "${local.name_prefix}-team-b-s3-${count.index + 1}-${random_string.bucket_suffix.result}"
  
  tags = {
    Name = "${local.name_prefix}-team-b-s3-${count.index + 1}"
  }
}

# Random string for bucket name uniqueness
resource "random_string" "bucket_suffix" {
  length  = 8
  special = false
  upper   = false
}

# S3 Bucket Versioning for Team A
resource "aws_s3_bucket_versioning" "team_a" {
  count = var.resource_distribution.s3["team-a"]
  
  bucket = aws_s3_bucket.team_a[count.index].id
  
  versioning_configuration {
    status = "Enabled"
  }
}

# S3 Bucket Versioning for Team B
resource "aws_s3_bucket_versioning" "team_b" {
  count = var.resource_distribution.s3["team-b"]
  
  bucket = aws_s3_bucket.team_b[count.index].id
  
  versioning_configuration {
    status = "Enabled"
  }
}

# S3 Bucket Lifecycle Rules for Team A
resource "aws_s3_bucket_lifecycle_configuration" "team_a" {
  count = var.resource_distribution.s3["team-a"]
  
  bucket = aws_s3_bucket.team_a[count.index].id
  
  rule {
    id     = "MoveToIA"
    status = "Enabled"
    
    transition {
      days          = 30
      storage_class = "STANDARD_IA"
    }
  }
}

# S3 Bucket Lifecycle Rules for Team B
resource "aws_s3_bucket_lifecycle_configuration" "team_b" {
  count = var.resource_distribution.s3["team-b"]
  
  bucket = aws_s3_bucket.team_b[count.index].id
  
  rule {
    id     = "MoveToIA"
    status = "Enabled"
    
    transition {
      days          = 30
      storage_class = "STANDARD_IA"
    }
  }
}

# Sample data for S3 buckets
resource "aws_s3_object" "team_a_sample_data" {
  for_each = {
    for idx, bucket in aws_s3_bucket.team_a : idx => bucket
  }
  
  bucket = each.value.id
  key    = "sample-data-${each.key + 1}.txt"
  content = "This is sample data file ${each.key + 1} for Team A FinOps demo. This file contains sample content to generate storage costs for cost analysis purposes."
  
  tags = merge(local.team_tags["team-a"], {
    Name = "sample-data-${each.key + 1}"
  })
}

resource "aws_s3_object" "team_b_sample_data" {
  for_each = {
    for idx, bucket in aws_s3_bucket.team_b : idx => bucket
  }
  
  bucket = each.value.id
  key    = "sample-data-${each.key + 1}.txt"
  content = "This is sample data file ${each.key + 1} for Team B FinOps demo. This file contains sample content to generate storage costs for cost analysis purposes."
  
  tags = {
    Name = "sample-data-${each.key + 1}"
  }
} 