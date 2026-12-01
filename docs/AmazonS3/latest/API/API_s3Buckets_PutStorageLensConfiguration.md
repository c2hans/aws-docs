---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutStorageLensConfiguration.html
---

# PutStorageLensConfiguration

Creates a new Amazon S3 Storage Lens for Tables configuration, or replaces an existing configuration that has the same ID. A configuration reports daily metrics about how the data in your table buckets is stored, accessed, and maintained. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the *Amazon Simple Storage Service User Guide*. For a complete list of S3 Storage Lens for Tables metrics, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html) in the *Amazon Simple Storage Service User Guide*.

The AWS Region that you send the request to becomes the configuration's home Region, and you can't change it later. You can create a configuration only in a supported home Region.

Permissions
To use this operation, you must have the following permissions:
+  `s3tables:PutStorageLensConfiguration`
+  `s3tables:TagResource` – Required if you specify `tags`.
+  `s3tables:UntagResource` – Required if the request removes tags from an existing configuration.
+  `s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` – Required if you enable `storageLensTableDestination`. S3 Storage Lens uses them to create the AWS managed table bucket `aws-s3` in your account.
+  `organizations:DescribeOrganization` and `organizations:ListAWSServiceAccessForOrganization` – Required if you specify `awsOrg`.
+  `organizations:ListDelegatedAdministrators` – Required if you specify `awsOrg` in a delegated administrator account.
+  `iam:CreateServiceLinkedRole` – Required if you specify `awsOrg` and the service-linked role `AWSServiceRoleForS3StorageLens` doesn't exist in your account.
For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the *Amazon Simple Storage Service User Guide*.

## Request Syntax
<a name="API_s3Buckets_PutStorageLensConfiguration_RequestSyntax"></a>

```
PUT /storagelens/{{storageLensId}} HTTP/1.1
Content-type: application/json

{
   "storageLensConfiguration": {
      "advancedMetricsCategories": [ "{{string}}" ],
      "awsOrg": {
         "arn": "{{string}}"
      },
      "dataExport": {
         "cloudWatchMetrics": {
            "isEnabled": {{boolean}}
         },
         "s3BucketDestination": {
            "accountId": "{{string}}",
            "arn": "{{string}}",
            "encryption": {
               "kmsKeyArn": "{{string}}",
               "sseAlgorithm": "{{string}}"
            },
            "format": "{{string}}",
            "outputSchemaVersion": "{{string}}",
            "prefix": "{{string}}"
         },
         "storageLensTableDestination": {
            "encryption": {
               "kmsKeyArn": "{{string}}",
               "sseAlgorithm": "{{string}}"
            },
            "isEnabled": {{boolean}}
         }
      },
      "exclude": {
         "regions": [ "{{string}}" ],
         "tableBuckets": [ "{{string}}" ]
      },
      "id": "{{string}}",
      "include": {
         "regions": [ "{{string}}" ],
         "tableBuckets": [ "{{string}}" ]
      },
      "isEnabled": {{boolean}},
      "storageLensArn": "{{string}}"
   },
   "tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_s3Buckets_PutStorageLensConfiguration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [storageLensId](#API_s3Buckets_PutStorageLensConfiguration_RequestSyntax) **   <a name="AmazonS3-s3Buckets_PutStorageLensConfiguration-request-uri-storageLensId"></a>
The ID of the S3 Storage Lens configuration. It must match the `id` in `storageLensConfiguration`.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9-_.]+`
Required: Yes

## Request Body
<a name="API_s3Buckets_PutStorageLensConfiguration_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [storageLensConfiguration](#API_s3Buckets_PutStorageLensConfiguration_RequestSyntax) **   <a name="AmazonS3-s3Buckets_PutStorageLensConfiguration-request-storageLensConfiguration"></a>
The S3 Storage Lens configuration.
Type: [StorageLensConfiguration](API_s3Buckets_StorageLensConfiguration.md) object
Required: Yes

 ** [tags](#API_s3Buckets_PutStorageLensConfiguration_RequestSyntax) **   <a name="AmazonS3-s3Buckets_PutStorageLensConfiguration-request-tags"></a>
A map of user-defined tags that you would like to apply to the S3 Storage Lens configuration. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).
If you specify `tags` for an existing configuration, they replace all of its tags. To remove all of its tags, specify an empty map. If you don't specify `tags`, the existing tags don't change. A configuration can have up to 50 tags.
You must have the `s3tables:TagResource` permission in addition to the `s3tables:PutStorageLensConfiguration` permission to apply tags. To remove tags from an existing configuration, you must also have the `s3tables:UntagResource` permission.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

## Response Syntax
<a name="API_s3Buckets_PutStorageLensConfiguration_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string"
}
```

## Response Elements
<a name="API_s3Buckets_PutStorageLensConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_s3Buckets_PutStorageLensConfiguration_ResponseSyntax) **   <a name="AmazonS3-s3Buckets_PutStorageLensConfiguration-response-arn"></a>
The Amazon Resource Name (ARN) of the S3 Storage Lens configuration.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 1024.
Pattern: `arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+`

## Errors
<a name="API_s3Buckets_PutStorageLensConfiguration_Errors"></a>

 ** AccessDeniedException **
The action cannot be performed because you do not have the required permission.
HTTP Status Code: 403

 ** BadRequestException **
The request is invalid or malformed.
HTTP Status Code: 400

 ** ConflictException **
The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.
HTTP Status Code: 409

 ** ForbiddenException **
The caller isn't authorized to make the request.
HTTP Status Code: 403

 ** InternalServerErrorException **
The request failed due to an internal server error.
HTTP Status Code: 500

 ** TooManyRequestsException **
The limit on the number of requests per second was exceeded.
HTTP Status Code: 429

## See Also
<a name="API_s3Buckets_PutStorageLensConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/s3tables-2018-05-10/PutStorageLensConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/PutStorageLensConfiguration)
