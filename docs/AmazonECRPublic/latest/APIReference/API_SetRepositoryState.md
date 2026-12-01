---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_SetRepositoryState.html
---

# SetRepositoryState

Sets the state of a premium repository. Use the state to control whether the repository is shown in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's `AVAILABLE` and at least one of its AWS Marketplace products is public.

## Request Syntax
<a name="API_SetRepositoryState_RequestSyntax"></a>

```
{
   "registryId": "{{string}}",
   "repositoryName": "{{string}}",
   "repositoryType": "{{string}}",
   "state": "{{string}}"
}
```

## Request Parameters
<a name="API_SetRepositoryState_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [registryId](#API_SetRepositoryState_RequestSyntax) **   <a name="ecrpublic-SetRepositoryState-request-registryId"></a>
The AWS account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** [repositoryName](#API_SetRepositoryState_RequestSyntax) **   <a name="ecrpublic-SetRepositoryState-request-repositoryName"></a>
The name of the repository to set the state for.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

 ** [repositoryType](#API_SetRepositoryState_RequestSyntax) **   <a name="ecrpublic-SetRepositoryState-request-repositoryType"></a>
The type of the repository. Currently, you can set the state only for a `PREMIUM` repository. `FREE` isn't supported, and the request fails with `InvalidParameterException`.
Type: String
Valid Values: `FREE | PREMIUM`
Required: Yes

 ** [state](#API_SetRepositoryState_RequestSyntax) **   <a name="ecrpublic-SetRepositoryState-request-state"></a>
The state to set on the repository. Valid values:
+  `AVAILABLE`: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its AWS Marketplace products is public.
+  `HIDDEN`: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.
A repository can move from `DRAFT` to `AVAILABLE`, and between `AVAILABLE` and `HIDDEN`. It can't return to `DRAFT`. Other changes fail with `InvalidParameterException`. If you specify the current state, the request succeeds and nothing changes.
Type: String
Valid Values: `DRAFT | AVAILABLE | HIDDEN`
Required: Yes

## Response Syntax
<a name="API_SetRepositoryState_ResponseSyntax"></a>

```
{
   "registryId": "string",
   "repositoryName": "string",
   "repositoryType": "string",
   "state": "string"
}
```

## Response Elements
<a name="API_SetRepositoryState_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [registryId](#API_SetRepositoryState_ResponseSyntax) **   <a name="ecrpublic-SetRepositoryState-response-registryId"></a>
The registry ID that's associated with the request.
Type: String
Pattern: `[0-9]{12}`

 ** [repositoryName](#API_SetRepositoryState_ResponseSyntax) **   <a name="ecrpublic-SetRepositoryState-response-repositoryName"></a>
The repository name that's associated with the request.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

 ** [repositoryType](#API_SetRepositoryState_ResponseSyntax) **   <a name="ecrpublic-SetRepositoryState-response-repositoryType"></a>
The type of the repository.
Type: String
Valid Values: `FREE | PREMIUM`

 ** [state](#API_SetRepositoryState_ResponseSyntax) **   <a name="ecrpublic-SetRepositoryState-response-state"></a>
The state of the repository after the update. Valid values:
+  `AVAILABLE`: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its AWS Marketplace products is public.
+  `HIDDEN`: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.
Type: String
Valid Values: `DRAFT | AVAILABLE | HIDDEN`

## Errors
<a name="API_SetRepositoryState_Errors"></a>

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
<a name="API_SetRepositoryState_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/SetRepositoryState)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/SetRepositoryState)
