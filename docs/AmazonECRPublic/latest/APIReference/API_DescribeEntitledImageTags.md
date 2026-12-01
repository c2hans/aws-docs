---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_DescribeEntitledImageTags.html
---

# DescribeEntitledImageTags

Returns the image tag details for a premium repository that you're entitled to through an AWS Marketplace purchase.

## Request Syntax
<a name="API_DescribeEntitledImageTags_RequestSyntax"></a>

```
{
   "maxResults": {{number}},
   "nextToken": "{{string}}",
   "registryAlias": "{{string}}",
   "repositoryName": "{{string}}"
}
```

## Request Parameters
<a name="API_DescribeEntitledImageTags_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [maxResults](#API_DescribeEntitledImageTags_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-request-maxResults"></a>
The maximum number of results that `DescribeEntitledImageTags` returns in paginated output. When you use this parameter, `DescribeEntitledImageTags` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribeEntitledImageTags` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledImageTags` returns up to 100 results and a `nextToken` value, if applicable.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** [nextToken](#API_DescribeEntitledImageTags_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-request-nextToken"></a>
The `nextToken` value that's returned from a previous paginated `DescribeEntitledImageTags` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.
This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.
Type: String
Required: No

 ** [registryAlias](#API_DescribeEntitledImageTags_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-request-registryAlias"></a>
The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 50.
Pattern: `[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*`
Required: Yes

 ** [repositoryName](#API_DescribeEntitledImageTags_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-request-repositoryName"></a>
The name of the premium repository that contains the image tags to describe.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

## Response Syntax
<a name="API_DescribeEntitledImageTags_ResponseSyntax"></a>

```
{
   "imageTagDetails": [
      {
         "createdAt": number,
         "imageDetail": {
            "artifactMediaType": "string",
            "imageDigest": "string",
            "imageManifestMediaType": "string",
            "imagePushedAt": number,
            "imageSizeInBytes": number,
            "imageStatus": "string",
            "scheduledDeletionAt": number
         },
         "imageTag": "string"
      }
   ],
   "nextToken": "string",
   "registryAlias": "string",
   "repositoryName": "string"
}
```

## Response Elements
<a name="API_DescribeEntitledImageTags_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [imageTagDetails](#API_DescribeEntitledImageTags_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-response-imageTagDetails"></a>
The image tag details for the images in the premium repository.
Type: Array of [EntitledImageTagDetail](API_EntitledImageTagDetail.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** [nextToken](#API_DescribeEntitledImageTags_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-response-nextToken"></a>
The `nextToken` value to include in a future `DescribeEntitledImageTags` request. When the results of a `DescribeEntitledImageTags` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`.
Type: String

 ** [registryAlias](#API_DescribeEntitledImageTags_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-response-registryAlias"></a>
The registry alias that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 50.
Pattern: `[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*`

 ** [repositoryName](#API_DescribeEntitledImageTags_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledImageTags-response-repositoryName"></a>
The name of the premium repository that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

## Errors
<a name="API_DescribeEntitledImageTags_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** EntitlementNotFoundException **
You don't have an active AWS Marketplace entitlement for the specified premium repository, the repository doesn't exist, or the repository isn't available yet. Check the registry alias and repository name, and use `DescribeEntitledRepositories` to list the premium repositories that you're entitled to.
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
<a name="API_DescribeEntitledImageTags_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/DescribeEntitledImageTags)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/DescribeEntitledImageTags)
