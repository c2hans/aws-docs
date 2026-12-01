---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_PutPremiumRepositoryProducts.html
---

# PutPremiumRepositoryProducts

Replaces the list of AWS Marketplace products for a premium repository. You must specify the full list of products, from one to five. To add a product, include it with the existing products.

You can remove a product only while the repository is in the `DRAFT` state. After the repository leaves the `DRAFT` state, you can only add products. A request that leaves out an existing product fails with `InvalidParameterException`.

## Request Syntax
<a name="API_PutPremiumRepositoryProducts_RequestSyntax"></a>

```
{
   "marketplaceProducts": [ "{{string}}" ],
   "registryId": "{{string}}",
   "repositoryName": "{{string}}"
}
```

## Request Parameters
<a name="API_PutPremiumRepositoryProducts_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [marketplaceProducts](#API_PutPremiumRepositoryProducts_RequestSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-request-marketplaceProducts"></a>
The full list of AWS Marketplace product IDs for the premium repository. This list replaces the existing list. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [registryId](#API_PutPremiumRepositoryProducts_RequestSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-request-registryId"></a>
The AWS account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** [repositoryName](#API_PutPremiumRepositoryProducts_RequestSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-request-repositoryName"></a>
The name of the premium repository to set the products for.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

## Response Syntax
<a name="API_PutPremiumRepositoryProducts_ResponseSyntax"></a>

```
{
   "marketplaceProducts": [ "string" ],
   "registryId": "string",
   "repositoryName": "string"
}
```

## Response Elements
<a name="API_PutPremiumRepositoryProducts_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [marketplaceProducts](#API_PutPremiumRepositoryProducts_ResponseSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-response-marketplaceProducts"></a>
The list of AWS Marketplace product IDs that's now set on the premium repository.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z0-9_-]+`

 ** [registryId](#API_PutPremiumRepositoryProducts_ResponseSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-response-registryId"></a>
The registry ID that's associated with the request.
Type: String
Pattern: `[0-9]{12}`

 ** [repositoryName](#API_PutPremiumRepositoryProducts_ResponseSyntax) **   <a name="ecrpublic-PutPremiumRepositoryProducts-response-repositoryName"></a>
The premium repository name that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

## Errors
<a name="API_PutPremiumRepositoryProducts_Errors"></a>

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

 ** RepositoryNotFoundException **
The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.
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
<a name="API_PutPremiumRepositoryProducts_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/PutPremiumRepositoryProducts)
