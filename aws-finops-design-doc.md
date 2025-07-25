# AWS FinOps Design Document

## Project Overview

This project creates a controlled AWS environment for FinOps cost analysis and team-based cost allocation. The system will provision various AWS resources across two teams with different tagging strategies to demonstrate cost tracking and allocation capabilities.

## Objectives

1. **Resource Provisioning**: Create AWS resources (EC2, EBS, S3, DynamoDB) in eu-central-1 region
2. **Tagging Strategy**: Implement different tagging approaches for cost allocation
3. **Team-based Cost Analysis**: Enable cost tracking per team (Team A vs Team B)
4. **Automated Management**: Scripts for resource creation and destruction
5. **Cost Reporting**: Generate reports to analyze costs by project/team

## Architecture

### Resource Distribution

#### Team A Resources (Tagged) - Larger Team
- **EC2 Instances**: 3 instances with proper tagging
- **EBS Volumes**: 4 volumes attached to EC2 instances
- **S3 Buckets**: 2 buckets with lifecycle policies
- **DynamoDB Tables**: 2 tables with on-demand capacity

#### Team B Resources (Mixed Tagging) - Smaller Team
- **EC2 Instances**: 1 instance (tagged)
- **EBS Volumes**: 1 volume (tagged)
- **S3 Buckets**: 1 bucket without tagging
- **DynamoDB Tables**: 1 table without tagging

### Tagging Strategy

#### Standard Tags
```json
{
  "Project": "finops-demo",
  "Team": "team-a|team-b",
  "Environment": "demo",
  "Owner": "finops-admin",
  "CostCenter": "finops-001",
  "Purpose": "cost-analysis-demo"
}
```

#### Tagged Resources
- All Team A resources will have complete tagging (100% tagged)
- Team B resources: 50% tagged (EC2 and EBS), 50% untagged (S3 and DynamoDB)

### Resource Specifications

#### EC2 Instances
- **Instance Type**: t3.micro (cost-effective for demo)
- **AMI**: Amazon Linux 2
- **Storage**: 8GB gp2 EBS root volume
- **Security Groups**: Basic HTTP/HTTPS/SSH access
- **Distribution**: Team A (3 instances), Team B (1 instance)

#### EBS Volumes
- **Volume Types**: gp2 (General Purpose SSD)
- **Sizes**: 8GB, 10GB, 15GB, 20GB (distributed across teams)
- **Encryption**: Enabled by default
- **Distribution**: Team A (4 volumes), Team B (1 volume)

#### S3 Buckets
- **Storage Class**: Standard
- **Versioning**: Enabled
- **Lifecycle Policies**: Move to IA after 30 days
- **Sample Data**: Upload small test files (1-5MB each) for cost generation
- **Distribution**: Team A (2 buckets), Team B (1 bucket, untagged)

#### DynamoDB Tables
- **Capacity Mode**: On-demand (pay-per-request)
- **Partition Key**: String type
- **Sample Data**: Insert 10-20 test records for cost generation
- **Distribution**: Team A (2 tables), Team B (1 table, untagged)

## Implementation Plan

### Phase 1: Infrastructure Setup
1. Create VPC and networking components
2. Set up IAM roles and policies
3. Create security groups

### Phase 2: Resource Provisioning
1. Deploy EC2 instances with EBS volumes
2. Create S3 buckets with sample data
3. Provision DynamoDB tables with test data
4. Apply tagging strategy

### Phase 3: Cost Analysis
1. Generate cost reports using AWS Cost Explorer
2. Create custom cost allocation tags
3. Set up cost alerts and budgets

### Phase 4: Cleanup
1. Resource termination scripts
2. Cost validation after cleanup

## File Structure

```
aws-finops/
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── providers.tf
│   └── modules/
│       ├── vpc/
│       ├── ec2/
│       ├── s3/
│       └── dynamodb/
├── scripts/
│   ├── deploy.sh
│   ├── destroy.sh
│   ├── cost-report.sh
│   └── sample-data/
├── docs/
│   ├── README.md
│   └── cost-analysis-guide.md
└── reports/
    └── cost-reports/
```

## Cost Estimation

### Expected Daily Costs (eu-central-1)
- **EC2 t3.micro**: ~$0.01/hour = $0.24/day per instance
- **EBS gp2**: ~$0.10/GB/month = minimal daily cost
- **S3 Standard**: ~$0.023/GB/month = minimal for demo data
- **DynamoDB On-demand**: ~$1.25 per million requests = minimal for demo

### Total Estimated Daily Cost
- **Team A (11 resources)**: ~$1.50/day
- **Team B (4 resources)**: ~$0.50/day
- **Total Project**: ~$2.00/day

## Security Considerations

1. **IAM**: Least privilege access for resource creation
2. **Network**: VPC with private subnets for EC2 instances
3. **Encryption**: EBS volumes and S3 buckets encrypted at rest
4. **Monitoring**: CloudTrail enabled for audit trails

## Monitoring and Reporting

### Cost Tracking
- AWS Cost Explorer integration
- Custom cost allocation tags
- Daily cost reports by team
- Resource utilization metrics

### Alerts
- Budget alerts when costs exceed thresholds
- Resource creation/destruction notifications
- Cost anomaly detection

## Success Criteria

1. **Resource Creation**: All resources successfully provisioned with correct tagging
2. **Cost Allocation**: Ability to generate team-based cost reports showing Team A (~75% of costs) vs Team B (~25% of costs)
3. **Tagged vs Untagged**: Clear cost visibility difference between tagged and untagged resources
4. **Unequal Distribution**: Demonstrate cost impact of resource distribution (Team A having more resources)
5. **Cleanup**: Complete resource destruction without orphaned resources
6. **Documentation**: Clear documentation for replication and analysis

## Risk Mitigation

1. **Cost Overruns**: Set up AWS budgets and alerts
2. **Resource Limits**: Monitor AWS service quotas
3. **Data Loss**: Implement backup strategies for demo data
4. **Security**: Regular security group reviews and updates

## Next Steps

1. **Requirements Clarification**: Address the three clarifying questions
2. **Terraform Implementation**: Create infrastructure as code
3. **Script Development**: Build deployment and cleanup scripts
4. **Testing**: Validate in a sandbox environment
5. **Documentation**: Create user guides and runbooks 