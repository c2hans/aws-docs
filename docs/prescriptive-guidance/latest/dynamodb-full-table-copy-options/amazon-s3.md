---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/amazon-s3.html
---

# Using DynamoDB with Amazon S3 to export and import table data

Amazon DynamoDB supports exporting table data to Amazon S3 using the Export to S3 feature. You can export data in DynamoDB JSON and Amazon Ion formats. Exported data is compressed and can be encrypted by using an Amazon S3 key or an AWS Key Management Service (AWS KMS) key. Exporting a table does not consume read capacity on the table, and it has no impact on table performance and availability during the export. You can export to an S3 bucket within the account or to a different account, even in a different AWS Region. Before you export to Amazon S3, activate point-in-time recovery (PITR) on the source table.

Amazon DynamoDB supports importing table data directly from Amazon S3 by using the Import from S3 feature. Previously, after you exported table data using Export to S3, you had to rely on extract, transform, and load (ETL) tools to parse the table data in the S3 bucket, infer the schema, and load or copy the data to the target DynamoDB table. This process was complex and didn't provide flexibility when the table data structure changed over time. Also, using ETL tools such as [AWS Glue](https://aws.amazon.com/glue/) incurred additional charges for infrastructure and for write capacity consumed during the import.

The Import from S3 feature doesn't consume write capacity on the target table, and it supports different data formats, including DynamoDB JSON, Amazon Ion, and comma-separated values (CSV). Data can also be in uncompressed or compressed (gzip or zstd) format.

You can perform import and export by using the AWS Management Console, the AWS Command Line Interface (AWS CLI), or the DynamoDB API.

The following diagram shows the data moving from the DynamoDB table in the source account to an S3 bucket in the target account and then to a DynamoDB table in the target account.

![](https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/images/guide-img/b39c4f99-8119-4c72-9813-d6420f64f36c/images/fdae5ba6-f050-4e24-be45-5b81bea9135a.png)

At a high level, to export and import a DynamoDB table from one account to another by using Amazon S3, do the following:

1. In the target account, create an S3 bucket. Then attach a bucket policy that allows the source account to write export files to the bucket. For a sample policy, see the *Sample policies for cross-account export* section that follows.

1. In the source account, confirm that the [AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/IAM/latest/UserGuide/) role or user that runs the export has permissions to export the table and to write to the target bucket. For a sample identity-based policy, see the *Sample policies for cross-account export* section.

1. In the source account, on the DynamoDB console, choose **Export to S3**. Select the source DynamoDB table, and specify the S3 bucket in the target account. When you export to a bucket that another account owns, provide the target account ID as the bucket owner. For more information, see the [DynamoDB documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html).

1. In the target account, on the DynamoDB console, choose **Import from S3**, and specify the S3 bucket in the target account. For more information, see the [DynamoDB documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html).

## Sample policies for cross-account export
<a name="sample-policies-for-cross-account-export.6c8981f2-98fd-583f-ba82-49919b9e3ee7"></a>

**S3 bucket policy (target account)**

Attach the following policy to the S3 bucket in the target account. Replace `<SOURCE_ACCOUNT_ID>`, `<SOURCE_ROLE_NAME>`, and `<TARGET_BUCKET_NAME>` with your values.

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowDynamoDBExportFromSourceAccount",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::<SOURCE_ACCOUNT_ID>:role/<SOURCE_ROLE_NAME>"
      },
      "Action": [
        "s3:PutObject",
        "s3:PutObjectAcl",
        "s3:AbortMultipartUpload"
      ],
      "Resource": "arn:aws:s3:::<TARGET_BUCKET_NAME>/*"
    },
    {
      "Sid": "DenyInsecureTransport",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::<TARGET_BUCKET_NAME>",
        "arn:aws:s3:::<TARGET_BUCKET_NAME>/*"
      ],
      "Condition": { "Bool": { "aws:SecureTransport": "false" } }
    }
  ]
}
```

**IAM policy (source account)**

Attach the following policy to the IAM role in the source account that runs the export. Replace `<SOURCE_TABLE_ARN>` and `<TARGET_BUCKET_NAME>` with your values.

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "dynamodb:ExportTableToPointInTime",
      "Resource": "<SOURCE_TABLE_ARN>"
    },
    {
      "Effect": "Allow",
      "Action": "dynamodb:DescribeExport",
      "Resource": "<SOURCE_TABLE_ARN>/export/*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:PutObjectAcl",
        "s3:AbortMultipartUpload"
      ],
      "Resource": "arn:aws:s3:::<TARGET_BUCKET_NAME>/*"
    }
  ]
}
```

### Advantages
<a name="advantages.222b134d-d9af-5b81-9596-c34c499514b2"></a>
+ It's a serverless solution.
+ The solution works for large datasets, up to terabytes.
+ It doesn't consume any provisioned capacity on the source and destination tables.
+ There is no impact on the performance or availability of the source table.

### Drawbacks
<a name="drawbacks.0137f024-5171-551c-9dee-695a26bccf43"></a>
+ Import into existing tables is not currently supported by this feature. The import process creates a new table.
