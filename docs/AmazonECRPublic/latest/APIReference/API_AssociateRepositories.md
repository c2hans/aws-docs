---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_AssociateRepositories.html
---

# AssociateRepositories

Associates a repository with another repository of a different type in the same public registry, so that the Amazon ECR Public Gallery shows them side by side. One repository must be `FREE` and the other must be `PREMIUM`. Both repositories must already exist, and each repository can have at most one associated repository.

## Request Syntax
<a name="API_AssociateRepositories_RequestSyntax"></a>

```
{
   "associatedRepositoryName": "{{string}}",
   "associatedRepositoryType": "{{string}}",
   "registryId": "{{string}}",
   "repositoryName": "{{string}}",
   "repositoryType": "{{string}}"
}
```

## Request Parameters
<a name="API_AssociateRepositories_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [associatedRepositoryName](#API_AssociateRepositories_RequestSyntax) **   <a name="ecrpublic-AssociateRepositories-request-associatedRepositoryName"></a>
The name of the repository to associate with the source repository.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

 ** [associatedRepositoryType](#API_AssociateRepositories_RequestSyntax) **   <a name="ecrpublic-AssociateRepositories-request-associatedRepositoryType"></a>
The type of the repository to associate with the source repository. This must be different from the type of the source repository. Valid values:
+  `FREE`: A free repository.
+  `PREMIUM`: A premium repository that holds paid content.
Type: String
Valid Values: `FREE | PREMIUM`
Required: Yes

 ** [registryId](#API_AssociateRepositories_RequestSyntax) **   <a name="ecrpublic-AssociateRepositories-request-registryId"></a>
The AWS account ID that's associated with the public registry that contains the repositories to associate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** [repositoryName](#API_AssociateRepositories_RequestSyntax) **   <a name="ecrpublic-AssociateRepositories-request-repositoryName"></a>
The name of the source repository.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: Yes

 ** [repositoryType](#API_AssociateRepositories_RequestSyntax) **   <a name="ecrpublic-AssociateRepositories-request-repositoryType"></a>
The type of the source repository. Valid values:
+  `FREE`: A free repository.
+  `PREMIUM`: A premium repository that holds paid content.
Type: String
Valid Values: `FREE | PREMIUM`
Required: Yes

## Response Syntax
<a name="API_AssociateRepositories_ResponseSyntax"></a>

```
{
   "associatedRepositoryName": "string",
   "associatedRepositoryType": "string",
   "registryId": "string",
   "repositoryName": "string",
   "repositoryType": "string"
}
```

## Response Elements
<a name="API_AssociateRepositories_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [associatedRepositoryName](#API_AssociateRepositories_ResponseSyntax) **   <a name="ecrpublic-AssociateRepositories-response-associatedRepositoryName"></a>
The name of the repository that's associated with the source repository.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

 ** [associatedRepositoryType](#API_AssociateRepositories_ResponseSyntax) **   <a name="ecrpublic-AssociateRepositories-response-associatedRepositoryType"></a>
The type of the repository that's associated with the source repository.
Type: String
Valid Values: `FREE | PREMIUM`

 ** [registryId](#API_AssociateRepositories_ResponseSyntax) **   <a name="ecrpublic-AssociateRepositories-response-registryId"></a>
The registry ID that's associated with the request.
Type: String
Pattern: `[0-9]{12}`

 ** [repositoryName](#API_AssociateRepositories_ResponseSyntax) **   <a name="ecrpublic-AssociateRepositories-response-repositoryName"></a>
The name of the source repository.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

 ** [repositoryType](#API_AssociateRepositories_ResponseSyntax) **   <a name="ecrpublic-AssociateRepositories-response-repositoryType"></a>
The type of the source repository.
Type: String
Valid Values: `FREE | PREMIUM`

## Errors
<a name="API_AssociateRepositories_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AssociationAlreadyExistsException **
One of the specified repositories is already associated with another repository. A repository can have only one associated repository. Use `DisassociateRepositories` to remove the existing association, then try again.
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
<a name="API_AssociateRepositories_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/AssociateRepositories)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/AssociateRepositories)
