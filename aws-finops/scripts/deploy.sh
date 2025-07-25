#!/bin/bash

# AWS FinOps Demo - Terraform Deployment Script
# This script deploys all AWS resources for the FinOps cost analysis demo

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
TERRAFORM_DIR="$PROJECT_DIR/terraform"

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  AWS FinOps Demo - Terraform Deployment${NC}"
echo -e "${BLUE}========================================${NC}"

# Check if Terraform is installed
if ! command -v terraform &> /dev/null; then
    echo -e "${RED}Error: Terraform is not installed${NC}"
    echo -e "${YELLOW}Please install Terraform from: https://www.terraform.io/downloads.html${NC}"
    exit 1
fi

# Check Terraform version
TERRAFORM_VERSION=$(terraform version -json | jq -r '.terraform_version')
echo -e "${BLUE}Terraform version: ${TERRAFORM_VERSION}${NC}"

# Check if AWS credentials are configured
if ! aws sts get-caller-identity &> /dev/null; then
    echo -e "${RED}Error: AWS credentials are not configured${NC}"
    echo -e "${YELLOW}Please configure your AWS credentials using:${NC}"
    echo -e "  aws configure"
    echo -e "  or"
    echo -e "  export AWS_ACCESS_KEY_ID=your_access_key"
    echo -e "  export AWS_SECRET_ACCESS_KEY=your_secret_key"
    echo -e "  export AWS_DEFAULT_REGION=eu-central-1"
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "$TERRAFORM_DIR/providers.tf" ]; then
    echo -e "${RED}Error: Terraform configuration not found. Please run this script from the aws-finops directory.${NC}"
    exit 1
fi

# Change to Terraform directory
cd "$TERRAFORM_DIR"

# Confirm deployment
echo -e "${YELLOW}This will create the following resources in eu-central-1:${NC}"
echo -e "  - 1 Security Group"
echo -e "  - 4 EC2 instances (t3.micro)"
echo -e "  - 5 EBS volumes (8GB, 10GB, 15GB, 20GB)"
echo -e "  - 3 S3 buckets with sample data"
echo -e "  - 3 DynamoDB tables with sample data"
echo -e ""
echo -e "${YELLOW}Resource Distribution:${NC}"
echo -e "  Team A (Larger team, fully tagged):"
echo -e "    - 3 EC2 instances"
echo -e "    - 4 EBS volumes"
echo -e "    - 2 S3 buckets"
echo -e "    - 2 DynamoDB tables"
echo -e ""
echo -e "  Team B (Smaller team, mixed tagging):"
echo -e "    - 1 EC2 instance (tagged)"
echo -e "    - 1 EBS volume (tagged)"
echo -e "    - 1 S3 bucket (untagged)"
echo -e "    - 1 DynamoDB table (untagged)"
echo -e ""
echo -e "${YELLOW}Estimated daily cost: ~$2.00${NC}"
echo -e ""

read -p "Do you want to proceed with deployment? (y/N): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}Deployment cancelled.${NC}"
    exit 0
fi

# Initialize Terraform with S3 backend
echo -e "${BLUE}Initializing Terraform with S3 backend...${NC}"
terraform init

if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Terraform initialization failed${NC}"
    echo -e "${YELLOW}Make sure the S3 bucket 'askdevops-s3-terraform-backend' exists and is accessible${NC}"
    exit 1
fi

# Plan Terraform deployment
echo -e "${BLUE}Planning Terraform deployment...${NC}"
terraform plan -out=tfplan

if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Terraform plan failed${NC}"
    exit 1
fi

# Apply Terraform deployment
echo -e "${BLUE}Applying Terraform deployment...${NC}"
terraform apply tfplan

if [ $? -eq 0 ]; then
    echo -e "${GREEN}Deployment completed successfully!${NC}"
    echo -e ""
    echo -e "${BLUE}Deployment Summary:${NC}"
    terraform output deployment_summary
    echo -e ""
    echo -e "${BLUE}Cost Analysis Instructions:${NC}"
    terraform output cost_analysis_instructions
    echo -e ""
    echo -e "${BLUE}Next steps:${NC}"
    echo -e "1. Wait 2-3 days for cost data to accumulate"
    echo -e "2. Run cost analysis using AWS Cost Explorer"
    echo -e "3. Use the cleanup script to remove all resources:"
    echo -e "   ./scripts/cleanup.sh"
else
    echo -e "${RED}Deployment failed!${NC}"
    echo -e "${YELLOW}Attempting cleanup...${NC}"
    terraform destroy -auto-approve
    exit 1
fi

# Clean up plan file
rm -f tfplan 