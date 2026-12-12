---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_LoggingEnabled.html
---

# LoggingEnabled

Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a vector bucket.

## Contents
<a name="API_S3VectorBuckets_LoggingEnabled_Contents"></a>

 ** targetBucket **   <a name="AmazonS3-Type-S3VectorBuckets_LoggingEnabled-targetBucket"></a>
The name of the general purpose bucket that logs are delivered to. The bucket must be in the same AWS Region and owned by the same AWS account as the vector bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption and can't have S3 Object Lock enabled.
The bucket also can't have Requester Pays enabled. S3 Vectors doesn't check for Requester Pays when you enable or update logging. If the target bucket has Requester Pays enabled, log records can't be delivered and are lost.
You can deliver logs from multiple vector buckets to the same target bucket. In this case, choose a different `targetPrefix` for each vector bucket so that you can tell their log objects apart.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Required: Yes

 ** targetObjectKeyFormat **   <a name="AmazonS3-Type-S3VectorBuckets_LoggingEnabled-targetObjectKeyFormat"></a>
The key format of the log objects. Log object keys are always partitioned by date.
Type: [TargetObjectKeyFormat](API_S3VectorBuckets_TargetObjectKeyFormat.md) object
Required: Yes

 ** targetPrefix **   <a name="AmazonS3-Type-S3VectorBuckets_LoggingEnabled-targetPrefix"></a>
The prefix for the keys of the log objects that are delivered to the target bucket. Specify an empty string if you don't want to add a prefix. The prefix can be up to 800 bytes in UTF-8 encoding.
Type: String
Required: Yes

## See Also
<a name="API_S3VectorBuckets_LoggingEnabled_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3vectors-2025-07-15/LoggingEnabled)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3vectors-2025-07-15/LoggingEnabled)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3vectors-2025-07-15/LoggingEnabled)
