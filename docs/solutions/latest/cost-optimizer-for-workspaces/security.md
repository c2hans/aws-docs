---
source_url: https://docs.aws.amazon.com/solutions/latest/cost-optimizer-for-workspaces/security.html
---

# Security

When you build systems on AWS infrastructure, security responsibilities are shared between you and AWS. This [shared model](https://aws.amazon.com/compliance/shared-responsibility-model/) can reduce your operational burden as AWS operates, manages, and controls the components from the host operating system and virtualization layer down to the physical security of the facilities in which the services operate. For more information about security on AWS, visit the [AWS Security Center](http://aws.amazon.com/security/).

## IAM roles
<a name="iam-roles"></a>

This solution creates IAM roles to control and isolate permissions, following the best practice of least privilege. The solution grants services the following permissions:

## Hub template
<a name="hub-template"></a>

 `RegisterSpokeAccountsFunctionLambdaRole`
+ Write permission to Amazon DynamoDB table where spoke accounts are registered

 `InvokeECSTaskRole`
+ Permission to create and run Amazon ECS tasks

 `CostOptimizerAdminRole`
+ Read permissions to an Amazon DynamoDB table where spoke accounts are registered
+ Read and write permissions to the Amazon DynamoDB usage and user session tables
+ Assume role permissions to the `Workspaces-Admin-Spoke-<region>` role in spoke accounts
+ Write permissions to Amazon CloudWatch Logs
+ Read permissions to Amazon CloudWatch metrics, and write permissions to the solution’s custom metrics
+ Read and write permissions to the solution’s Amazon S3 report bucket
+ Read and write permissions to WorkSpaces

 `SolutionHelperRole`
+ Permission to invoke an AWS Lambda function to generate a universally unique identifier (UUID) for solution metrics

## Spoke template
<a name="spoke-template"></a>

 `WorkSpacesManagementRole` (`Workspaces-Admin-Spoke-<region>`)
+ Read and write permissions to WorkSpaces
+ Read permissions to Amazon CloudWatch metrics

The hub account’s Amazon ECS task role is the only principal that can assume this role.

 `AccountRegistrationProviderRole`
+ Invoke Lambda function to register spoke account with hub account stack
