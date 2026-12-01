---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_ListStorageLensConfigurations.html
---

# ListStorageLensConfigurations

Lists the Amazon S3 Storage Lens for Tables configurations in your account whose home Region is the Region that you send the request to. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the *Amazon Simple Storage Service User Guide*.

Results are paginated. To get the next page of results, pass the `nextToken` from a response in your next request. Continue until a response has no `nextToken`.

Permissions
You must have the `s3tables:ListStorageLensConfigurations` permission to use this operation. For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the *Amazon Simple Storage Service User Guide*.

## Request Syntax
<a name="API_s3Buckets_ListStorageLensConfigurations_RequestSyntax"></a>

```
GET /storagelens?nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_s3Buckets_ListStorageLensConfigurations_RequestParameters"></a>

The request uses the following URI parameters.

 ** [nextToken](#API_s3Buckets_ListStorageLensConfigurations_RequestSyntax) **   <a name="AmazonS3-s3Buckets_ListStorageLensConfigurations-request-uri-nextToken"></a>
The `nextToken` from a previous response, to get the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Request Body
<a name="API_s3Buckets_ListStorageLensConfigurations_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_s3Buckets_ListStorageLensConfigurations_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "storageLensConfigurations": [
      {
         "homeRegion": "string",
         "id": "string",
         "isEnabled": boolean,
         "storageLensArn": "string"
      }
   ]
}
```

## Response Elements
<a name="API_s3Buckets_ListStorageLensConfigurations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_s3Buckets_ListStorageLensConfigurations_ResponseSyntax) **   <a name="AmazonS3-s3Buckets_ListStorageLensConfigurations-response-nextToken"></a>
A token to pass as `nextToken` to get the next page of results. If there are no more results, this value isn't returned.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

 ** [storageLensConfigurations](#API_s3Buckets_ListStorageLensConfigurations_ResponseSyntax) **   <a name="AmazonS3-s3Buckets_ListStorageLensConfigurations-response-storageLensConfigurations"></a>
The S3 Storage Lens configurations.
Type: Array of [StorageLensConfigurationSummary](API_s3Buckets_StorageLensConfigurationSummary.md) objects

## Errors
<a name="API_s3Buckets_ListStorageLensConfigurations_Errors"></a>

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
<a name="API_s3Buckets_ListStorageLensConfigurations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/s3tables-2018-05-10/ListStorageLensConfigurations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/ListStorageLensConfigurations)
