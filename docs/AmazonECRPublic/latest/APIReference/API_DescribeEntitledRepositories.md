---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_DescribeEntitledRepositories.html
---

# DescribeEntitledRepositories

Returns the premium repositories that you're entitled to through your active AWS Marketplace purchases. Amazon ECR looks up your purchases by calling the AWS Marketplace `SearchAgreements` operation on your behalf, so you need permission for the `aws-marketplace:SearchAgreements` action in addition to `ecr-public:DescribeEntitledRepositories`.

## Request Syntax
<a name="API_DescribeEntitledRepositories_RequestSyntax"></a>

```
{
   "maxResults": {{number}},
   "nextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_DescribeEntitledRepositories_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [maxResults](#API_DescribeEntitledRepositories_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledRepositories-request-maxResults"></a>
The maximum number of results that `DescribeEntitledRepositories` returns in paginated output. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledRepositories` returns up to 100 results. A page can contain fewer than `maxResults` results, or none, and still return a `nextToken`. Keep sending requests until `nextToken` is `null`.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** [nextToken](#API_DescribeEntitledRepositories_RequestSyntax) **   <a name="ecrpublic-DescribeEntitledRepositories-request-nextToken"></a>
The `nextToken` value that's returned from a previous paginated `DescribeEntitledRepositories` request. Pagination continues from the end of the previous results. A `nextToken` is valid only for the account that received it. If the request fails with `InvalidParameterException` because the token no longer matches, start again without a `nextToken`.
This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.
Type: String
Required: No

## Response Syntax
<a name="API_DescribeEntitledRepositories_ResponseSyntax"></a>

```
{
   "nextToken": "string",
   "repositories": [
      {
         "entitledViaProductId": "string",
         "registryAlias": "string",
         "registryDisplayName": "string",
         "repositoryArn": "string",
         "repositoryName": "string",
         "repositoryUri": "string",
         "state": "string"
      }
   ]
}
```

## Response Elements
<a name="API_DescribeEntitledRepositories_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_DescribeEntitledRepositories_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledRepositories-response-nextToken"></a>
The `nextToken` value to include in a future `DescribeEntitledRepositories` request. When the results of a `DescribeEntitledRepositories` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`.
Type: String

 ** [repositories](#API_DescribeEntitledRepositories_ResponseSyntax) **   <a name="ecrpublic-DescribeEntitledRepositories-response-repositories"></a>
A list of premium repositories that you're entitled to. Each entry is a repository and product pair. A repository that you can access through more than one product appears once for each product, and the same pair can appear on more than one page. Group entries by `repositoryArn`.
Type: Array of [EntitledRepository](API_EntitledRepository.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

## Errors
<a name="API_DescribeEntitledRepositories_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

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
<a name="API_DescribeEntitledRepositories_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/DescribeEntitledRepositories)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/DescribeEntitledRepositories)
