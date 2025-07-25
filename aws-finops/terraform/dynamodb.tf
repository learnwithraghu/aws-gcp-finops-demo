# DynamoDB Tables for Team A (Tagged)
resource "aws_dynamodb_table" "team_a" {
  count = var.resource_distribution.dynamodb["team-a"]
  
  name           = "${local.name_prefix}-team-a-dynamodb-${count.index + 1}"
  billing_mode   = var.dynamodb_billing_mode
  hash_key       = "id"
  
  attribute {
    name = "id"
    type = "S"
  }
  
  tags = merge(local.team_tags["team-a"], {
    Name = "${local.name_prefix}-team-a-dynamodb-${count.index + 1}"
  })
}

# DynamoDB Tables for Team B (Untagged)
resource "aws_dynamodb_table" "team_b" {
  count = var.resource_distribution.dynamodb["team-b"]
  
  name           = "${local.name_prefix}-team-b-dynamodb-${count.index + 1}"
  billing_mode   = var.dynamodb_billing_mode
  hash_key       = "id"
  
  attribute {
    name = "id"
    type = "S"
  }
  
  tags = {
    Name = "${local.name_prefix}-team-b-dynamodb-${count.index + 1}"
  }
}

# Sample data for DynamoDB tables
resource "aws_dynamodb_table_item" "team_a_sample_data" {
  for_each = {
    for idx, table in aws_dynamodb_table.team_a : idx => table
  }
  
  table_name = each.value.name
  
  hash_key = "id"
  
  item = jsonencode({
    id = {
      S = "team-a-record-${each.key + 1}"
    }
    name = {
      S = "Sample Item ${each.key + 1}"
    }
    value = {
      N = tostring(each.key + 1)
    }
    timestamp = {
      S = "2024-01-01T00:00:00Z"
    }
    team = {
      S = "team-a"
    }
    purpose = {
      S = "finops-demo"
    }
  })
}

resource "aws_dynamodb_table_item" "team_b_sample_data" {
  for_each = {
    for idx, table in aws_dynamodb_table.team_b : idx => table
  }
  
  table_name = each.value.name
  
  hash_key = "id"
  
  item = jsonencode({
    id = {
      S = "team-b-record-${each.key + 1}"
    }
    name = {
      S = "Sample Item ${each.key + 1}"
    }
    value = {
      N = tostring(each.key + 1)
    }
    timestamp = {
      S = "2024-01-01T00:00:00Z"
    }
    team = {
      S = "team-b"
    }
    purpose = {
      S = "finops-demo"
    }
  })
} 