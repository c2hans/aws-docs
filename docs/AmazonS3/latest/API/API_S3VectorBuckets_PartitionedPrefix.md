---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PartitionedPrefix.html
---

# PartitionedPrefix

Amazon S3 keys for log objects are partitioned in the following format: `[DestinationPrefix][SourceAccountId]/[SourceRegion]/[SourceBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]`

 `DestinationPrefix` is the value of `targetPrefix`, and `SourceBucket` is the name of the source vector bucket.

## Contents
<a name="API_S3VectorBuckets_PartitionedPrefix_Contents"></a>

 ** partitionDateSource **   <a name="AmazonS3-Type-S3VectorBuckets_PartitionedPrefix-partitionDateSource"></a>
The date to use for the log object key partitions. Valid values are `EventTime`, the time that the requests in the log were made, and `DeliveryTime`, the time that the log was delivered.
Type: String
Valid Values: `EventTime | DeliveryTime`
Required: Yes

## See Also
<a name="API_S3VectorBuckets_PartitionedPrefix_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3vectors-2025-07-15/PartitionedPrefix)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3vectors-2025-07-15/PartitionedPrefix)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3vectors-2025-07-15/PartitionedPrefix)
