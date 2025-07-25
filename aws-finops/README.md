# AWS FinOps Demo

A comprehensive AWS FinOps demonstration project that creates resources with different tagging strategies to showcase cost allocation and visibility differences between properly tagged and untagged resources.

## 🎯 Project Overview

This project demonstrates the importance of proper resource tagging for cost allocation in AWS. It creates a controlled environment with two teams:

- **Team A**: Larger team with all resources properly tagged
- **Team B**: Smaller team with mixed tagging (some tagged, some untagged)

This setup allows you to analyze cost visibility differences and demonstrate the value of proper tagging strategies.

## 📊 Resource Distribution

### Team A (Larger Team - Fully Tagged)
- **3 EC2 instances** (t3.micro)
- **4 EBS volumes** (8GB, 10GB, 15GB, 20GB)
- **2 S3 buckets** with sample data
- **2 DynamoDB tables** with sample data
- **All resources properly tagged** with team, cost center, and project tags

### Team B (Smaller Team - Mixed Tagging)
- **1 EC2 instance** (t3.micro) - **Tagged**
- **1 EBS volume** (8GB) - **Tagged**
- **1 S3 bucket** with sample data - **Untagged**
- **1 DynamoDB table** with sample data - **Untagged**

## 🏗️ Architecture

```
AWS eu-central-1 Region
├── Default VPC
│   ├── Security Group (finops-demo-sg)
│   │   ├── SSH (22), HTTP (80), HTTPS (443) access
│   │   └── All outbound traffic allowed
│   └── Default Subnets
│       ├── EC2 Instances (4 total)
│       └── EBS Volumes (5 total)
├── S3 Buckets (3 total)
│   ├── Versioning enabled
│   ├── Lifecycle policies (move to IA after 30 days)
│   └── Sample data files
└── DynamoDB Tables (3 total)
    ├── On-demand billing
    └── Sample data records
```

## 🚀 Quick Start

### Prerequisites

1. **AWS CLI** installed and configured
2. **Terraform** (version >= 1.0) installed
3. **AWS credentials** configured with appropriate permissions
4. **jq** (for JSON parsing in scripts)
5. **S3 bucket** `askdevops-s3-terraform-backend` exists and is accessible

### Installation

1. **Clone or download** this project
2. **Navigate** to the project directory:
   ```bash
   cd aws-finops
   ```

3. **Configure AWS credentials** (if not already done):
   ```bash
   aws configure
   # Enter your AWS Access Key ID, Secret Access Key, and Region (eu-central-1)
   ```

### Deployment

#### Option 1: Using the Deployment Script (Recommended)
```bash
./scripts/deploy.sh
```

#### Option 2: Manual Terraform Commands
```bash
cd terraform
terraform init
terraform plan
terraform apply
```

### Verification

After deployment, you can verify the resources:

```bash
# Check deployment summary
cd terraform
terraform output deployment_summary

# Check specific resources
terraform output ec2_instances
terraform output s3_buckets
terraform output dynamodb_tables
```

## 💰 Cost Analysis

### Expected Costs
- **Daily cost**: ~$2.00
- **Monthly cost**: ~$60.00
- **Team A**: ~75% of total costs
- **Team B**: ~25% of total costs

### Cost Analysis Steps

1. **Wait 2-3 days** for cost data to accumulate in AWS Cost Explorer

2. **Access AWS Cost Explorer**:
   - Go to AWS Console → Billing → Cost Explorer
   - Set date range to cover your deployment period

3. **Filter by tags**:
   - Filter by `Team = team-a` to see Team A costs
   - Filter by `Team = team-b` to see Team B costs
   - Look for "unallocated" costs (untagged resources)

4. **Expected Results**:
   - **Team A**: Complete cost visibility with all resources tagged
   - **Team B**: Partial cost visibility (only tagged resources visible)
   - **Untagged resources**: Appear as "unallocated" costs

### Cost Allocation Tags

The following tags are applied to resources:

```json
{
  "Project": "finops-demo",
  "Environment": "demo",
  "Owner": "finops-admin",
  "Purpose": "cost-analysis-demo",
  "Team": "team-a|team-b",
  "CostCenter": "finops-001|finops-002"
}
```

## 🧹 Cleanup

### Option 1: Using the Cleanup Script (Recommended)
```bash
./scripts/cleanup.sh
```

### Option 2: Manual Terraform Commands
```bash
cd terraform
terraform destroy
```

### Complete Cleanup
To remove all Terraform files:
```bash
cd terraform
rm -rf .terraform terraform.tfstate* .terraform.lock.hcl
```

## 📁 Project Structure

```
aws-finops/
├── README.md                 # This file
├── terraform/                # Terraform configuration
│   ├── providers.tf         # AWS provider and S3 backend configuration
│   ├── variables.tf         # Input variables
│   ├── locals.tf            # Local values and data sources
│   ├── security.tf          # Security group configuration
│   ├── ec2.tf              # EC2 instances and EBS volumes
│   ├── s3.tf               # S3 buckets and objects
│   ├── dynamodb.tf         # DynamoDB tables and items
│   └── outputs.tf          # Output values
├── scripts/                 # Deployment and cleanup scripts
│   ├── deploy.sh           # Deployment script
│   └── cleanup.sh          # Cleanup script
└── docs/                   # Additional documentation
```

## 🔐 State Management

This project uses **S3 backend** for Terraform state management:

- **S3 Bucket**: `askdevops-s3-terraform-backend`
- **State Key**: `aws-finops-demo/terraform.tfstate`
- **Region**: `eu-central-1`

### Benefits of S3 Backend:
- **Team Collaboration**: Multiple team members can work on the same infrastructure
- **State Persistence**: State is stored remotely and survives local machine changes
- **State Locking**: Prevents concurrent modifications (when DynamoDB table is configured)
- **Version Control**: S3 provides versioning for state files

## 🔧 Configuration

### Customizing Resource Distribution

Edit `terraform/variables.tf` to modify resource distribution:

```hcl
variable "resource_distribution" {
  default = {
    ec2 = {
      team-a = 3  # Change number of EC2 instances for Team A
      team-b = 1  # Change number of EC2 instances for Team B
    }
    # ... other resources
  }
}
```

### Customizing Instance Types

```hcl
variable "ec2_instance_type" {
  default = "t3.micro"  # Change to t3.small, t3.medium, etc.
}
```

### Customizing EBS Volume Sizes

```hcl
variable "ebs_volume_sizes" {
  default = [8, 10, 15, 20]  # Modify volume sizes in GB
}
```

## 🔍 Monitoring and Troubleshooting

### Common Issues

1. **Terraform initialization fails**:
   - Check AWS credentials: `aws sts get-caller-identity`
   - Verify Terraform version: `terraform version`

2. **Resource creation fails**:
   - Check AWS service quotas
   - Verify IAM permissions
   - Check for existing resources with same names

3. **Cost data not appearing**:
   - Wait 24-48 hours for AWS Cost Explorer to update
   - Verify tags are applied correctly
   - Check AWS Cost Explorer settings

### Useful Commands

```bash
# Check AWS identity
aws sts get-caller-identity

# List all resources
cd terraform
terraform state list

# Show resource details
terraform show

# Validate configuration
terraform validate

# Format configuration
terraform fmt
```

## 📈 Learning Outcomes

After running this demo, you should understand:

1. **Cost Allocation**: How proper tagging enables cost allocation by team/project
2. **Cost Visibility**: The difference between tagged and untagged resources
3. **Resource Management**: How to organize resources for cost analysis
4. **Tagging Best Practices**: Standard tags for cost allocation
5. **FinOps Principles**: The importance of cost transparency and accountability

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this demo.

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## ⚠️ Important Notes

- **Cost**: This demo will incur AWS charges (~$2/day)
- **Duration**: Run for 2-3 days to see meaningful cost data
- **Cleanup**: Always run cleanup to avoid ongoing charges
- **Security**: Resources are created with basic security (not production-ready)
- **Region**: All resources are created in eu-central-1

---

**Happy FinOps Learning! 🎉** 