---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_DescribeEntitledImages.html
---

# DescribeEntitledImages

Returns metadata about the images in a premium repository that you're entitled to through an AWS Marketplace purchase.

## Request Syntax
<a name="API_DescribeEntitledImages_RequestSyntax"></a>

```
{
   "imageIds": [
      {
         "imageDigest": "{{string}}",
         "imageTag": "{{string}}"
      }
   ],
   "maxResults": {{number}},
   "nextToken": "{{string}}",
   "registryAlias": "{{string}}",
   "repositoryName": "{{string}}"
}
```

## Request Parameters
<a name="API_DescribeEntitledImages_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [imageIds](#API_DescribeEntitledImages_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImages-request-imageIds"></a>
The list of image IDs for the requested premium repository. If you specify images with `imageIds`, you can't use `maxResults` or `nextToken`.
Type: Array of [ImageIdentifier](API_ImageIdentifier.md) objects
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: No

 ** [maxResults](#API_DescribeEntitledImages_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImages-request-maxResults"></a>
The maximum number of results that `DescribeEntitledImages` returns in paginated output. When you use this parameter, `DescribeEntitledImages` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribeEntitledImages` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledImages` returns up to 100 results and a `nextToken` value, if applicable.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** [nextToken](#API_DescribeEntitledImages_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImages-request-nextToken"></a>
The `nextToken` value that's returned from a previous paginated `DescribeEntitledImages` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.
This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.
Type: String
Required: No

 ** [registryAlias](#API_DescribeEntitledImages_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImages-request-registryAlias"></a>
The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 50.
Pattern: `[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*`
Required: Yes

 ** [repositoryName](#API_DescribeEntitledImages_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImages-request-repositoryName"></a>
The name of the premium repository that contains the images to describe.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

## Response Syntax
<a name="API_DescribeEntitledImages_ResponseSyntax"></a>

```
{
   "imageDetails": [
      {
         "artifactMediaType": "string",
         "imageDigest": "string",
         "imageManifestMediaType": "string",
         "imagePushedAt": number,
         "imageSizeInBytes": number,
         "imageStatus": "string",
         "imageTags": [ "string" ],
         "repositoryName": "string",
         "scheduledDeletionAt": number
      }
   ],
   "nextToken": "string",
   "registryAlias": "string",
   "repositoryName": "string"
}
```

## Response Elements
<a name="API_DescribeEntitledImages_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [imageDetails](#API_DescribeEntitledImages_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImages-response-imageDetails"></a>
A list of `EntitledImageDetail` objects that contain data about the images.
Type: Array of [EntitledImageDetail](API_EntitledImageDetail.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** [nextToken](#API_DescribeEntitledImages_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImages-response-nextToken"></a>
The `nextToken` value to include in a future `DescribeEntitledImages` request. When the results of a `DescribeEntitledImages` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`.
Type: String

 ** [registryAlias](#API_DescribeEntitledImages_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImages-response-registryAlias"></a>
The registry alias that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 50.
Pattern: `[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*`

 ** [repositoryName](#API_DescribeEntitledImages_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImages-response-repositoryName"></a>
The name of the premium repository that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

## Errors
<a name="API_DescribeEntitledImages_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** EntitlementNotFoundException **
You don't have an active AWS Marketplace entitlement for the specified premium repository, the repository doesn't exist, or the repository isn't available yet. Check the registry alias and repository name, and use `DescribeEntitledRepositories` to list the premium repositories that you're entitled to.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** ImageNotFoundException **
The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use `DescribeImages` or `DescribeImageTags`, or for a premium repository that you're entitled to, `DescribeEntitledImages` or `DescribeEntitledImageTags`.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** InvalidParameterException **
The specified parameter is invalid. Review the available parameters for the API request.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** LimitExceededException **
The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see [Amazon ECR Public service quotas](https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html) in the Amazon Elastic Container Registry Public User Guide.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** ServerException **
These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact AWS Support.
 ** message **
The error message associated with the exception.
HTTP Status Code: 500

 ** UnsupportedCommandException **
The action isn't supported in this Region. Check that the action is available in the AWS Region that you're using, and try again in a supported Region.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

## See Also
<a name="API_DescribeEntitledImages_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/DescribeEntitledImages)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/DescribeEntitledImages)
