---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_GetStorageLensConfiguration.html
---

# GetStorageLensConfiguration

Gets an Amazon S3 Storage Lens for Tables configuration. Send the request to the configuration's home Region. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the *Amazon Simple Storage Service User Guide*. For a complete list of S3 Storage Lens for Tables metrics, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html) in the *Amazon Simple Storage Service User Guide*.

Permissions
You must have the `s3tables:GetStorageLensConfiguration` permission to use this operation. For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the *Amazon Simple Storage Service User Guide*.

## Request Syntax
<a name="API_s3Buckets_GetStorageLensConfiguration_RequestSyntax"></a>

```
GET /storagelens/{{storageLensId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_s3Buckets_GetStorageLensConfiguration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [storageLensId](#API_s3Buckets_GetStorageLensConfiguration_RequestSyntax) **   <a name="AmazonS3-s3Buckets_GetStorageLensConfiguration-request-uri-storageLensId"></a>
The ID of the S3 Storage Lens configuration.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9-_.]+`
Required: Yes

## Request Body
<a name="API_s3Buckets_GetStorageLensConfiguration_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_s3Buckets_GetStorageLensConfiguration_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "storageLensConfiguration": {
      "advancedMetricsCategories": [ "string" ],
      "awsOrg": {
         "arn": "string"
      },
      "dataExport": {
         "cloudWatchMetrics": {
            "isEnabled": boolean
         },
         "s3BucketDestination": {
            "accountId": "string",
            "arn": "string",
            "encryption": {
               "kmsKeyArn": "string",
               "sseAlgorithm": "string"
            },
            "format": "string",
            "outputSchemaVersion": "string",
            "prefix": "string"
         },
         "storageLensTableDestination": {
            "encryption": {
               "kmsKeyArn": "string",
               "sseAlgorithm": "string"
            },
            "isEnabled": boolean
         }
      },
      "exclude": {
         "regions": [ "string" ],
         "tableBuckets": [ "string" ]
      },
      "id": "string",
      "include": {
         "regions": [ "string" ],
         "tableBuckets": [ "string" ]
      },
      "isEnabled": boolean,
      "storageLensArn": "string"
   }
}
```

## Response Elements
<a name="API_s3Buckets_GetStorageLensConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [storageLensConfiguration](#API_s3Buckets_GetStorageLensConfiguration_ResponseSyntax) **   <a name="AmazonS3-s3Buckets_GetStorageLensConfiguration-response-storageLensConfiguration"></a>
The S3 Storage Lens configuration.
Type: [StorageLensConfiguration](API_s3Buckets_StorageLensConfiguration.md) object

## Errors
<a name="API_s3Buckets_GetStorageLensConfiguration_Errors"></a>

 ** AccessDeniedException **
The action cannot be performed because you do not have the required permission.
HTTP Status Code: 403

 ** BadRequestException **
The request is invalid or malformed.
HTTP Status Code: 400

 ** ForbiddenException **
The caller isn't authorized to make the request.
HTTP Status Code: 403

 ** InternalServerErrorException **
The request failed due to an internal server error.
HTTP Status Code: 500

 ** NotFoundException **
The request was rejected because the specified resource could not be found.
HTTP Status Code: 404

 ** TooManyRequestsException **
The limit on the number of requests per second was exceeded.
HTTP Status Code: 429

## See Also
<a name="API_s3Buckets_GetStorageLensConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/s3tables-2018-05-10/GetStorageLensConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/GetStorageLensConfiguration)
