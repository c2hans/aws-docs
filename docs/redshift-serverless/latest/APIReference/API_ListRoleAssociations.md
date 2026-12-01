---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_ListRoleAssociations.html
---

# ListRoleAssociations

Returns the role associations on Amazon Redshift Serverless with express configuration, grouped by role type. The response isn't paginated: it contains at most five role types with up to 10 principals each.

## Request Syntax
<a name="API_ListRoleAssociations_RequestSyntax"></a>

```
{
   "roleType": "{{string}}",
   "targetArn": "{{string}}"
}
```

## Request Parameters
<a name="API_ListRoleAssociations_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [roleType](#API_ListRoleAssociations_RequestSyntax) **   <a name="redshiftserverless-ListRoleAssociations-request-roleType"></a>
The case-sensitive system-defined role to list principals for. Valid values are `sys:superuser`, `sys:operator`, `sys:dba`, `sys:secadmin`, and `sys:monitor`. When omitted, returns all existing role associations for the target, grouped by role type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** [targetArn](#API_ListRoleAssociations_RequestSyntax) **   <a name="redshiftserverless-ListRoleAssociations-request-targetArn"></a>
The Amazon Resource Name (ARN) of the default endpoint. Only `express-default` is supported, and it must be in the same AWS account as the caller. The ARN format is `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`, for example `arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Required: Yes

## Response Syntax
<a name="API_ListRoleAssociations_ResponseSyntax"></a>

```
{
   "roleAssociations": [
      {
         "principals": [
            { ... }
         ],
         "roleType": "string"
      }
   ],
   "targetArn": "string"
}
```

## Response Elements
<a name="API_ListRoleAssociations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [roleAssociations](#API_ListRoleAssociations_ResponseSyntax) **   <a name="redshiftserverless-ListRoleAssociations-response-roleAssociations"></a>
The existing role associations, grouped by role type. The list is empty when no associations match the request.
Type: Array of [RoleAssociationEntry](API_RoleAssociationEntry.md) objects

 ** [targetArn](#API_ListRoleAssociations_ResponseSyntax) **   <a name="redshiftserverless-ListRoleAssociations-response-targetArn"></a>
The Amazon Resource Name (ARN) of the default endpoint.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.

## Errors
<a name="API_ListRoleAssociations_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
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
<a name="API_ListRoleAssociations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-serverless-2021-04-21/ListRoleAssociations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/ListRoleAssociations)
