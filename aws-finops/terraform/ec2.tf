# EC2 Instances for Team A (Fully Tagged)
resource "aws_instance" "team_a" {
  count = var.resource_distribution.ec2["team-a"]
  
  ami                    = data.aws_ami.amazon_linux_2.id
  instance_type          = var.ec2_instance_type
  subnet_id              = data.aws_subnets.default.ids[0]
  vpc_security_group_ids = [aws_security_group.finops_demo.id]
  
  root_block_device {
    volume_size = var.ec2_root_volume_size
    volume_type = var.ebs_volume_type
    encrypted   = true
    
    tags = merge(local.team_tags["team-a"], {
      Name = "${local.name_prefix}-team-a-ec2-${count.index + 1}"
    })
  }

  tags = merge(local.team_tags["team-a"], {
    Name = "${local.name_prefix}-team-a-ec2-${count.index + 1}"
  })

  lifecycle {
    create_before_destroy = true
  }
}

# EC2 Instances for Team B (Tagged)
resource "aws_instance" "team_b" {
  count = var.resource_distribution.ec2["team-b"]
  
  ami                    = data.aws_ami.amazon_linux_2.id
  instance_type          = var.ec2_instance_type
  subnet_id              = data.aws_subnets.default.ids[0]
  vpc_security_group_ids = [aws_security_group.finops_demo.id]
  
  root_block_device {
    volume_size = var.ec2_root_volume_size
    volume_type = var.ebs_volume_type
    encrypted   = true
    
    tags = merge(local.team_tags["team-b"], {
      Name = "${local.name_prefix}-team-b-ec2-${count.index + 1}"
    })
  }

  tags = merge(local.team_tags["team-b"], {
    Name = "${local.name_prefix}-team-b-ec2-${count.index + 1}"
  })

  lifecycle {
    create_before_destroy = true
  }
}

# Get subnet details to extract availability zone
data "aws_subnet" "default" {
  id = data.aws_subnets.default.ids[0]
}

# Additional EBS Volumes for Team A (Tagged)
resource "aws_ebs_volume" "team_a" {
  count = var.resource_distribution.ebs["team-a"]
  
  availability_zone = data.aws_subnet.default.availability_zone
  size              = var.ebs_volume_sizes[count.index % length(var.ebs_volume_sizes)]
  type              = var.ebs_volume_type
  encrypted         = true

  tags = merge(local.team_tags["team-a"], {
    Name = "${local.name_prefix}-team-a-ebs-${count.index + 1}"
  })
}

# Additional EBS Volumes for Team B (Tagged)
resource "aws_ebs_volume" "team_b" {
  count = var.resource_distribution.ebs["team-b"]
  
  availability_zone = data.aws_subnet.default.availability_zone
  size              = var.ebs_volume_sizes[count.index % length(var.ebs_volume_sizes)]
  type              = var.ebs_volume_type
  encrypted         = true

  tags = merge(local.team_tags["team-b"], {
    Name = "${local.name_prefix}-team-b-ebs-${count.index + 1}"
  })
} 