---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/amazon-emr.html
---

# Using Amazon EMR

This solution uses EMR clusters to perform the migration. The EMR clusters in the source account read from the source Amazon DynamoDB table and write to a destination Amazon S3 bucket. The EMR clusters in the target account read from the destination S3 bucket and write to the target DynamoDB table.

To replicate DynamoDB tables using this approach, launch EMR clusters configured with Apache Hive in both the source and target accounts. Configure both EMR clusters with read/write permissions for the destination S3 bucket.

## Advantages
<a name="advantages.4f62a635-d809-5bd4-89be-bc0c703db509"></a>
+ The solution provides more customization options and more control over the data migration process.

## Drawbacks
<a name="drawbacks.bb0c26ad-152b-5351-a359-dbf4a72a9d34"></a>
+ The process is more involved because you must run Hive queries on the source and the target and create an external table on the S3 location to contain the data.
+ You must set up the clusters and terminate them after the job completes.
