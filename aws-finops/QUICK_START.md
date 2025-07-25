# AWS FinOps Demo - Quick Start Guide

## 🚀 Essential Commands

### 1. Deploy Resources
```bash
cd aws-finops
./scripts/deploy.sh
```

### 2. Check Deployment Status
```bash
cd terraform
terraform output deployment_summary
```

### 3. Clean Up Resources
```bash
./scripts/cleanup.sh
```

## 📋 Prerequisites Checklist

- [ ] AWS CLI installed and configured
- [ ] Terraform (>= 1.0) installed
- [ ] AWS credentials configured
- [ ] jq installed (for script parsing)
- [ ] S3 bucket `askdevops-s3-terraform-backend` exists and accessible

## 🔧 Quick Setup

### Configure AWS (if not done)
```bash
aws configure
# Enter: Access Key, Secret Key, Region (eu-central-1), Output format (json)
```

### Verify Setup
```bash
aws sts get-caller-identity
terraform version
```

## 📊 What Gets Created

**Team A (Fully Tagged):**
- 3 EC2 instances
- 4 EBS volumes
- 2 S3 buckets
- 2 DynamoDB tables

**Team B (Mixed Tagging):**
- 1 EC2 instance (tagged)
- 1 EBS volume (tagged)
- 1 S3 bucket (untagged)
- 1 DynamoDB table (untagged)

## 💰 Cost Analysis

1. **Wait 2-3 days** for cost data
2. **Go to AWS Cost Explorer**
3. **Filter by tags**: `Team = team-a` or `Team = team-b`
4. **Compare** tagged vs untagged resource costs

## 🧹 Cleanup Commands

### Quick Cleanup
```bash
./scripts/cleanup.sh
```

### Manual Cleanup
```bash
cd terraform
terraform destroy -auto-approve
```

### Complete Cleanup
```bash
cd terraform
rm -rf .terraform terraform.tfstate* .terraform.lock.hcl
```

## ⚠️ Important Notes

- **Cost**: ~$2/day
- **Region**: eu-central-1
- **Duration**: Run for 2-3 days
- **Always cleanup** to avoid charges

## 🆘 Troubleshooting

### Common Issues
```bash
# Check AWS credentials
aws sts get-caller-identity

# Check Terraform state
cd terraform
terraform state list

# Validate configuration
terraform validate
```

### Get Help
- Check the main README.md for detailed instructions
- Review terraform outputs for resource details
- Use AWS Cost Explorer for cost analysis 