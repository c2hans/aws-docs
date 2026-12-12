---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_VectorBucketLoggingStatus.html
---

# VectorBucketLoggingStatus

The server access logging status of a vector bucket. To enable logging, specify `loggingEnabled`. To disable logging, specify an empty `vectorBucketLoggingStatus`.

## Contents
<a name="API_S3VectorBuckets_VectorBucketLoggingStatus_Contents"></a>

 ** loggingEnabled **   <a name="AmazonS3-Type-S3VectorBuckets_VectorBucketLoggingStatus-loggingEnabled"></a>
Where logs for the vector bucket are delivered and how the log objects are named. Must be populated to enable logging.
Type: [LoggingEnabled](API_S3VectorBuckets_LoggingEnabled.md) object
Required: No

## See Also
<a name="API_S3VectorBuckets_VectorBucketLoggingStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3vectors-2025-07-15/VectorBucketLoggingStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3vectors-2025-07-15/VectorBucketLoggingStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3vectors-2025-07-15/VectorBucketLoggingStatus)
