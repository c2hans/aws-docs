---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_CreateRoleAssociation.html
---

# CreateRoleAssociation

Associates an IAM principal with an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration. When the principal connects to the regional endpoint, its database user gets the associated system-defined role for monitoring, operational, or administrative tasks. A role association doesn't give access to your data. You must also have separate permissions to obtain credentials and connect to the regional endpoint. To associate multiple principals or role types, submit a separate request for each association. You can associate up to 10 principals with each role type.

## Request Syntax
<a name="API_CreateRoleAssociation_RequestSyntax"></a>

```
{
   "principal": { ... },
   "roleType": "{{string}}",
   "targetArn": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateRoleAssociation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [principal](#API_CreateRoleAssociation_RequestSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-request-principal"></a>
The IAM role or IAM user to associate with the role type, specified by its ARN. The principal must exist and must be in the same AWS account as the caller.
Type: [PrincipalInput](API_PrincipalInput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** [roleType](#API_CreateRoleAssociation_RequestSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-request-roleType"></a>
The case-sensitive system-defined role to associate the principal with. Valid values are `sys:superuser`, `sys:operator`, `sys:dba`, `sys:secadmin`, and `sys:monitor`. On the express configuration, `sys:operator`, `sys:dba`, and `sys:superuser` give the same permissions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

 ** [targetArn](#API_CreateRoleAssociation_RequestSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-request-targetArn"></a>
The Amazon Resource Name (ARN) of the default endpoint. Only `express-default` is supported, and it must be in the same AWS account as the caller. The ARN format is `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`, for example `arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Required: Yes

## Response Syntax
<a name="API_CreateRoleAssociation_ResponseSyntax"></a>

```
{
   "principal": { ... },
   "roleType": "string",
   "targetArn": "string"
}
```

## Response Elements
<a name="API_CreateRoleAssociation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [principal](#API_CreateRoleAssociation_ResponseSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-response-principal"></a>
The associated principal, including its resolved unique ID.
Type: [PrincipalOutput](API_PrincipalOutput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [roleType](#API_CreateRoleAssociation_ResponseSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-response-roleType"></a>
The system-defined role the principal is associated with.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.

 ** [targetArn](#API_CreateRoleAssociation_ResponseSyntax) **   <a name="redshiftserverless-CreateRoleAssociation-response-targetArn"></a>
The Amazon Resource Name (ARN) of the default endpoint.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.

## Errors
<a name="API_CreateRoleAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 400

 ** ConflictException **
The submitted action has conflicts.
HTTP Status Code: 400

 ** InternalServerException **
The request processing has failed because of an unknown error, exception or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource could not be found.
 ** resourceName **
The name of the resource that could not be found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 400

 ** ValidationException **
The input failed to satisfy the constraints specified by an AWS service.
HTTP Status Code: 400

## See Also
<a name="API_CreateRoleAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-serverless-2021-04-21/CreateRoleAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/CreateRoleAssociation)
