#!/bin/bash

# AWS FinOps Demo - Terraform Cleanup Script
# This script removes all AWS resources created by the FinOps demo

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
echo -e "${BLUE}  AWS FinOps Demo - Terraform Cleanup${NC}"
echo -e "${BLUE}========================================${NC}"

# Check if Terraform is installed
if ! command -v terraform &> /dev/null; then
    echo -e "${RED}Error: Terraform is not installed${NC}"
    echo -e "${YELLOW}Please install Terraform from: https://www.terraform.io/downloads.html${NC}"
    exit 1
fi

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

# Check if Terraform state exists
if [ ! -f "terraform.tfstate" ]; then
    echo -e "${YELLOW}No Terraform state found. Nothing to clean up.${NC}"
    exit 0
fi

# Confirm cleanup
echo -e "${YELLOW}This will remove ALL resources created by the FinOps demo:${NC}"
echo -e "  - All EC2 instances"
echo -e "  - All EBS volumes"
echo -e "  - All S3 buckets and their contents"
echo -e "  - All DynamoDB tables and their data"
echo -e "  - Security group"
echo -e ""
echo -e "${RED}This action cannot be undone!${NC}"
echo -e ""

read -p "Are you sure you want to proceed with cleanup? (y/N): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}Cleanup cancelled.${NC}"
    exit 0
fi

# Double confirmation
echo -e "${RED}Final confirmation: This will permanently delete all demo resources.${NC}"
read -p "Type 'DELETE' to confirm: " -r
echo
if [[ $REPLY != "DELETE" ]]; then
    echo -e "${YELLOW}Cleanup cancelled.${NC}"
    exit 0
fi

# Run Terraform destroy
echo -e "${BLUE}Starting Terraform destroy...${NC}"
terraform destroy -auto-approve

if [ $? -eq 0 ]; then
    echo -e "${GREEN}Cleanup completed successfully!${NC}"
    echo -e ""
    echo -e "${BLUE}All FinOps demo resources have been removed.${NC}"
    echo -e ""
    echo -e "${YELLOW}Note: Terraform state files have been preserved.${NC}"
    echo -e "To completely clean up, you can also remove:"
    echo -e "  - terraform.tfstate"
    echo -e "  - terraform.tfstate.backup"
    echo -e "  - .terraform/ directory"
else
    echo -e "${RED}Cleanup failed!${NC}"
    echo -e "${YELLOW}Some resources may still exist. Please check the AWS console manually.${NC}"
    exit 1
fi 