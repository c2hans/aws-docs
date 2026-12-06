---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/aws-backup.html
---

# Using AWS Backup

[AWS Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html) is a web service that you can use to automate data backups and data protection across AWS services. Using this service, you can configure backup policies and monitor backup activity for your AWS resources in one place. AWS Backup supports cross-Region and cross-account backup and restore of data for Amazon DynamoDB, [Amazon Simple Storage Service (Amazon S3)](https://aws.amazon.com/s3/), and other AWS services. For cross-account backup and restore of DynamoDB tables, the source and target accounts must be part of an AWS Organizations organization.

You can use backup and restore to copy a DynamoDB table across accounts. At a high level, to copy a DynamoDB table from the source account to the target account, where both accounts are part of an organization, complete the following steps.

1. Turn on the cross-account management feature in AWS Backup for both accounts.

1. Create new backup vaults in the source and target accounts.

1. Create a new DynamoDB table backup from the source account.

1. After the backup job completes, copy the backup from the source account to the target account.

1. Restore the backup in the target account.

For more detailed instructions, see the [Copy Amazon DynamoDB tables across accounts using AWS Backup](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/copy-amazon-dynamodb-tables-across-accounts-using-aws-backup.html) pattern. For more information about AWS Backup for DynamoDB, see the [AWS documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.html).

## Advantages
<a name="advantages.fe79f0d5-cb9d-5f21-aee8-a1d294b513dc"></a>
+ The process doesn't consume DynamoDB read capacity units (RCUs) or write capacity units (WCUs).
+ No new code is required.
+ You can schedule the backup and restore process.

## Drawbacks
<a name="drawbacks.38775581-a0e7-56e4-93d7-5886a718d871"></a>
+ Both source and target accounts must be part of an [AWS Organizations](https://aws.amazon.com/organizations/) organization.
