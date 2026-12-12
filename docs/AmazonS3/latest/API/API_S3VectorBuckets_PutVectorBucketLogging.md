---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketLogging.html
---

# PutVectorBucketLogging

Sets, updates, or removes the server access logging configuration for a vector bucket. When logging is enabled, Amazon S3 delivers a record of the requests made to the vector bucket and its vector indexes to the target general purpose bucket that you specify. To disable logging, call this operation with an empty `vectorBucketLoggingStatus`. For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the *Amazon Simple Storage Service User Guide*.

To specify the vector bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).

When you enable or update logging, `PutVectorBucketLogging` checks that the target bucket is in the same AWS Region and owned by the same AWS account as the vector bucket, doesn't use SSE-KMS or DSSE-KMS default encryption, and doesn't have S3 Object Lock enabled. If a check fails, the request returns a `ValidationException` that identifies the failed requirement.

Permissions
You must have the `s3vectors:PutVectorBucketLogging` permission to use this operation.
To enable or update logging, you also need the `s3:ListBucket`, `s3:GetBucketLocation`, `s3:GetEncryptionConfiguration`, and `s3:GetBucketObjectLockConfiguration` permissions on the target bucket. S3 Vectors uses your permissions to check the target bucket requirements.
To deliver logs, the target bucket must have a bucket policy that grants `s3:PutObject` to the logging service principal (`logging.s3.amazonaws.com`). If you enable logging with the AWS SDKs, the AWS CLI, or the S3 Vectors API, you must add this bucket policy. For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the *Amazon Simple Storage Service User Guide*.

## Request Syntax
<a name="API_S3VectorBuckets_PutVectorBucketLogging_RequestSyntax"></a>

```
POST /PutVectorBucketLogging HTTP/1.1
Content-type: application/json

{
   "vectorBucketArn": "{{string}}",
   "vectorBucketLoggingStatus": {
      "loggingEnabled": {
         "targetBucket": "{{string}}",
         "targetObjectKeyFormat": {
            "partitionedPrefix": {
               "partitionDateSource": "{{string}}"
            }
         },
         "targetPrefix": "{{string}}"
      }
   },
   "vectorBucketName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_S3VectorBuckets_PutVectorBucketLogging_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_S3VectorBuckets_PutVectorBucketLogging_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [vectorBucketArn](#API_S3VectorBuckets_PutVectorBucketLogging_RequestSyntax) **   <a name="AmazonS3-S3VectorBuckets_PutVectorBucketLogging-request-vectorBucketArn"></a>
The Amazon Resource Name (ARN) of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`.
Type: String
Pattern: `arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]`
Required: No

 ** [vectorBucketLoggingStatus](#API_S3VectorBuckets_PutVectorBucketLogging_RequestSyntax) **   <a name="AmazonS3-S3VectorBuckets_PutVectorBucketLogging-request-vectorBucketLoggingStatus"></a>
The logging status to apply to the vector bucket. To disable logging, specify an empty `vectorBucketLoggingStatus`.
Type: [VectorBucketLoggingStatus](API_S3VectorBuckets_VectorBucketLoggingStatus.md) object
Required: Yes

 ** [vectorBucketName](#API_S3VectorBuckets_PutVectorBucketLogging_RequestSyntax) **   <a name="AmazonS3-S3VectorBuckets_PutVectorBucketLogging-request-vectorBucketName"></a>
The name of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Required: No

## Response Syntax
<a name="API_S3VectorBuckets_PutVectorBucketLogging_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_S3VectorBuckets_PutVectorBucketLogging_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Errors"></a>

 ** AccessDeniedException **
Access denied.
HTTP Status Code: 403

 ** ConflictException **
The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your AWS account for each AWS Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.
HTTP Status Code: 409

 ** InternalServerException **
The request failed due to an internal server error.
HTTP Status Code: 500

 ** NotFoundException **
The request was rejected because the specified resource can't be found.
HTTP Status Code: 404

 ** RequestTimeoutException **
The request timed out. Retry your request.
HTTP Status Code: 408

 ** ServiceUnavailableException **
The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.
HTTP Status Code: 503

 ** TooManyRequestsException **
The request was denied due to request throttling.
HTTP Status Code: 429

 ** ValidationException **
The requested action isn't valid.
 ** fieldList **
A list of specific validation failures that are encountered during input processing. Each entry in the list contains a path to the field that failed validation and a detailed message that explains why the validation failed. To satisfy multiple constraints, a field can appear multiple times in this list if it failed. You can use the information to identify and fix the specific validation issues in your request.
HTTP Status Code: 400

## Examples
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Examples"></a>

### Sample Request: Enabling logging
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Example_1"></a>

This request enables server access logging for the vector bucket `arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket`. Logs are delivered to the general purpose bucket `amzn-s3-demo-destination-bucket` under the prefix `logs/`, with object keys partitioned by the time of the logged events.

```
POST /PutVectorBucketLogging HTTP/1.1
Host: s3vectors.us-east-1.amazonaws.com
Date: Wed, 04 Nov 2026 12:00:00 GMT
Authorization: authorization string
Content-Type: application/json

{
  "vectorBucketArn": "arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket",
  "vectorBucketLoggingStatus": {
    "loggingEnabled": {
      "targetBucket": "amzn-s3-demo-destination-bucket",
      "targetPrefix": "logs/",
      "targetObjectKeyFormat": {
        "partitionedPrefix": {
          "partitionDateSource": "EventTime"
        }
      }
    }
  }
}
```

### Sample Response
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Example_2"></a>

This example illustrates one usage of PutVectorBucketLogging.

```
HTTP/1.1 200 OK
```

### Sample Request: Disabling logging
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Example_3"></a>

This request disables server access logging for the vector bucket `arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket`.

```
POST /PutVectorBucketLogging HTTP/1.1
Host: s3vectors.us-east-1.amazonaws.com
Date: Wed, 04 Nov 2026 12:00:00 GMT
Authorization: authorization string
Content-Type: application/json

{
  "vectorBucketArn": "arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket",
  "vectorBucketLoggingStatus": {}
}
```

### Sample Response
<a name="API_S3VectorBuckets_PutVectorBucketLogging_Example_4"></a>

This example illustrates one usage of PutVectorBucketLogging.

```
HTTP/1.1 200 OK
```

## See Also
<a name="API_S3VectorBuckets_PutVectorBucketLogging_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/s3vectors-2025-07-15/PutVectorBucketLogging)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3vectors-2025-07-15/PutVectorBucketLogging)
