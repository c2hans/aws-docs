---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucketLogging.html
---

# GetVectorBucketLogging

Gets the server access logging configuration for a vector bucket. To specify the bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the *Amazon Simple Storage Service User Guide*.

Permissions
You must have the `s3vectors:GetVectorBucketLogging` permission to use this operation.

## Request Syntax
<a name="API_S3VectorBuckets_GetVectorBucketLogging_RequestSyntax"></a>

```
POST /GetVectorBucketLogging HTTP/1.1
Content-type: application/json

{
   "vectorBucketArn": "{{string}}",
   "vectorBucketName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_S3VectorBuckets_GetVectorBucketLogging_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_S3VectorBuckets_GetVectorBucketLogging_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [vectorBucketArn](#API_S3VectorBuckets_GetVectorBucketLogging_RequestSyntax) **   <a name="AmazonS3-S3VectorBuckets_GetVectorBucketLogging-request-vectorBucketArn"></a>
The Amazon Resource Name (ARN) of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`.
Type: String
Pattern: `arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]`
Required: No

 ** [vectorBucketName](#API_S3VectorBuckets_GetVectorBucketLogging_RequestSyntax) **   <a name="AmazonS3-S3VectorBuckets_GetVectorBucketLogging-request-vectorBucketName"></a>
The name of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Required: No

## Response Syntax
<a name="API_S3VectorBuckets_GetVectorBucketLogging_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "vectorBucketLoggingStatus": {
      "loggingEnabled": {
         "targetBucket": "string",
         "targetObjectKeyFormat": {
            "partitionedPrefix": {
               "partitionDateSource": "string"
            }
         },
         "targetPrefix": "string"
      }
   }
}
```

## Response Elements
<a name="API_S3VectorBuckets_GetVectorBucketLogging_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [vectorBucketLoggingStatus](#API_S3VectorBuckets_GetVectorBucketLogging_ResponseSyntax) **   <a name="AmazonS3-S3VectorBuckets_GetVectorBucketLogging-response-vectorBucketLoggingStatus"></a>
The logging status of the vector bucket. If logging is disabled, `loggingEnabled` is absent.
Type: [VectorBucketLoggingStatus](API_S3VectorBuckets_VectorBucketLoggingStatus.md) object

## Errors
<a name="API_S3VectorBuckets_GetVectorBucketLogging_Errors"></a>

 ** AccessDeniedException **
Access denied.
HTTP Status Code: 403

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
<a name="API_S3VectorBuckets_GetVectorBucketLogging_Examples"></a>

### Sample Request
<a name="API_S3VectorBuckets_GetVectorBucketLogging_Example_1"></a>

This request gets the server access logging configuration of the vector bucket `arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket`.

```
POST /GetVectorBucketLogging HTTP/1.1
Host: s3vectors.us-east-1.amazonaws.com
Date: Wed, 04 Nov 2026 12:00:00 GMT
Authorization: authorization string
Content-Type: application/json

{
  "vectorBucketArn": "arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket"
}
```

### Sample Response: Logging enabled
<a name="API_S3VectorBuckets_GetVectorBucketLogging_Example_2"></a>

This example illustrates one usage of GetVectorBucketLogging.

```
HTTP/1.1 200 OK
Content-Type: application/json

{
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

### Sample Response: Logging disabled
<a name="API_S3VectorBuckets_GetVectorBucketLogging_Example_3"></a>

This example illustrates one usage of GetVectorBucketLogging.

```
HTTP/1.1 200 OK
Content-Type: application/json

{
  "vectorBucketLoggingStatus": {}
}
```

## See Also
<a name="API_S3VectorBuckets_GetVectorBucketLogging_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/s3vectors-2025-07-15/GetVectorBucketLogging)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3vectors-2025-07-15/GetVectorBucketLogging)
