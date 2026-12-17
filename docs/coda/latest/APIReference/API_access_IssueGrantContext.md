---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_access_IssueGrantContext.html
---

# IssueGrantContext

Returns a grant context for a capability grant. To assume the grant's role, call the AWS STS AssumeRole operation with the grant context's `RoleArn` as the role to assume and its `ProvidedContext` as an entry in `ProvidedContexts`. You must have permission for `sts:AssumeRole` and `sts:SetContext` on the role.

The access group's resource policy must allow you, and the grant must be associated with the access group. The grant must be `ACTIVE` and of type `DELEGATION_AND_ACCESS`, and its delegation must be `ACCEPTED` and not about to expire. Otherwise, or if the access group or the grant does not exist or is not in your account, the operation fails with `AccessDeniedException`. The session context mapping of your account must set `Operator` and `OperatorEntity`, and both must resolve for the calling principal; otherwise, the operation fails with `ValidationException`.

The grant context is valid only for the calling principal and only for the role in its `RoleArn`. The session that you obtain lasts up to 1 hour and ends no later than the delegation's `ExpiresAt`. IAM CODA does not issue credentials, and a grant context does not guarantee that the role's trust policy allows you to assume the role. Each call returns a new grant context, and an unused grant context expires.

## Request Syntax
<a name="API_access_IssueGrantContext_RequestSyntax"></a>

```
{
   "AccessGroupArn": "{{string}}",
   "CapabilityGrantArn": "{{string}}"
}
```

## Request Parameters
<a name="API_access_IssueGrantContext_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [AccessGroupArn](#API_access_IssueGrantContext_RequestSyntax) **   <a name="CODA-access_IssueGrantContext-request-AccessGroupArn"></a>
The ARN of the access group to issue the grant context for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: Yes

 ** [CapabilityGrantArn](#API_access_IssueGrantContext_RequestSyntax) **   <a name="CODA-access_IssueGrantContext-request-CapabilityGrantArn"></a>
The ARN of the capability grant to issue the grant context for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}`
Required: Yes

## Response Syntax
<a name="API_access_IssueGrantContext_ResponseSyntax"></a>

```
{
   "GrantContext": {
      "ExpiresAt": number,
      "ProvidedContext": {
         "ContextAssertion": "string",
         "ProviderArn": "string"
      },
      "RequestId": "string",
      "RoleArn": "string"
   }
}
```

## Response Elements
<a name="API_access_IssueGrantContext_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [GrantContext](#API_access_IssueGrantContext_ResponseSyntax) **   <a name="CODA-access_IssueGrantContext-response-GrantContext"></a>
The issued grant context.
Type: [GrantContext](API_access_GrantContext.md) object

## Errors
<a name="API_access_IssueGrantContext_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ThrottlingException **
The request was rejected because of throttling.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ValidationException **
The request was rejected because the input is not valid.
 ** Message **
The error description.
HTTP Status Code: 400

## See Also
<a name="API_access_IssueGrantContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-access-2026-10-07/IssueGrantContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-access-2026-10-07/IssueGrantContext)
