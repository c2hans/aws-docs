---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/lambda-py.html
---

# Using AWS Lambda and Python

This solution is similar to the .NET custom implementation solution. However, because this approach uses AWS Lambda, it's a serverless solution. The solution can read directly from the source DynamoDB table and write directly to the target DynamoDB table, or it can use the DynamoDB export feature. Using the export feature requires converting the data so that you can use the DynamoDB API BatchWriteItem operation to write that data to the target table.

This solution is well suited for DynamoDB tables that are smaller than 500 MB.

## Advantages
<a name="advantages.f0443d44-fc44-5fc9-9d6d-da8b78478d4b"></a>
+ It's a serverless solution.
+ When you use the export feature, the solution doesn't consume any provisioned throughput on the source table.

## Drawbacks
<a name="drawbacks.c94a933d-6f49-594c-8313-95470c13a0f3"></a>
+ When reading and writing directly, the solution consumes provisioned throughput on both the source and the target tables, so it can affect performance and availability.
+ The solution requires an additional AWS service, Lambda, and additional code that you must manage.
+ Lambda functions have a maximum runtime of 15 minutes.
