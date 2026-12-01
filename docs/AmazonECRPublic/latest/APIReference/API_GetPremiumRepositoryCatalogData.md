---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_GetPremiumRepositoryCatalogData.html
---

# GetPremiumRepositoryCatalogData

Retrieves the catalog data that's associated with a premium repository.

## Request Syntax
<a name="API_GetPremiumRepositoryCatalogData_RequestSyntax"></a>

```
{
   "registryId": "{{string}}",
   "repositoryName": "{{string}}"
}
```

## Request Parameters
<a name="API_GetPremiumRepositoryCatalogData_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [registryId](#API_GetPremiumRepositoryCatalogData_RequestSyntax) **   <a name="ecrpublic-GetPremiumRepositoryCatalogData-request-registryId"></a>
The AWS account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** [repositoryName](#API_GetPremiumRepositoryCatalogData_RequestSyntax) **   <a name="ecrpublic-GetPremiumRepositoryCatalogData-request-repositoryName"></a>
The name of the premium repository to retrieve the catalog data for.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

## Response Syntax
<a name="API_GetPremiumRepositoryCatalogData_ResponseSyntax"></a>

```
{
   "catalogData": {
      "aboutText": "string",
      "architectures": [ "string" ],
      "artifactTypes": [ "string" ],
      "badges": [ "string" ],
      "categories": [ "string" ],
      "description": "string",
      "logoUrl": "string",
      "marketplaceCertified": boolean,
      "operatingSystems": [ "string" ],
      "usageText": "string"
   },
   "registryId": "string",
   "repositoryName": "string"
}
```

## Response Elements
<a name="API_GetPremiumRepositoryCatalogData_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [catalogData](#API_GetPremiumRepositoryCatalogData_ResponseSyntax) **   <a name="ecrpublic-GetPremiumRepositoryCatalogData-response-catalogData"></a>
The catalog data that's associated with the premium repository.
Type: [RepositoryCatalogData](API_RepositoryCatalogData.md) object

 ** [registryId](#API_GetPremiumRepositoryCatalogData_ResponseSyntax) **   <a name="ecrpublic-GetPremiumRepositoryCatalogData-response-registryId"></a>
The registry ID that's associated with the request.
Type: String
Pattern: `[0-9]{12}`

 ** [repositoryName](#API_GetPremiumRepositoryCatalogData_ResponseSyntax) **   <a name="ecrpublic-GetPremiumRepositoryCatalogData-response-repositoryName"></a>
The premium repository name that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

## Errors
<a name="API_GetPremiumRepositoryCatalogData_Errors"></a>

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

 ** RepositoryCatalogDataNotFoundException **
The repository catalog data doesn't exist. Use `PutRepositoryCatalogData` or `PutPremiumRepositoryCatalogData` to set the catalog data for the repository.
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
<a name="API_GetPremiumRepositoryCatalogData_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/GetPremiumRepositoryCatalogData)
