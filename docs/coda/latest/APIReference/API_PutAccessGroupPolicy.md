---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_PutAccessGroupPolicy.html
---

# PutAccessGroupPolicy

Sets the resource policy of the specified access group. The change can take a short time to apply to calls to the IssueGrantContext operation of IAM CODA Access.

An empty policy document resets the access group to its default policy, which allows principals in the owning account to call that operation if their identity-based policies also allow it.

## Request Syntax
<a name="API_PutAccessGroupPolicy_RequestSyntax"></a>

```
{
   "AccessGroupArn": "{{string}}",
   "ClientToken": "{{string}}",
   "PolicyDocument": "{{string}}"
}
```

## Request Parameters
<a name="API_PutAccessGroupPolicy_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [AccessGroupArn](#API_PutAccessGroupPolicy_RequestSyntax) **   <a name="CODA-PutAccessGroupPolicy-request-AccessGroupArn"></a>
The ARN of the access group whose resource policy to set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: Yes

 ** [ClientToken](#API_PutAccessGroupPolicy_RequestSyntax) **   <a name="CODA-PutAccessGroupPolicy-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [PolicyDocument](#API_PutAccessGroupPolicy_RequestSyntax) **   <a name="CODA-PutAccessGroupPolicy-request-PolicyDocument"></a>
The resource policy to set, in JSON format. Every principal that the policy names must exist. Specify an empty string to reset the access group to its default policy.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 20480.
Pattern: `[\u0009\u000A\u000D\u0020-\u00FF]*`
Required: Yes

## Response Elements
<a name="API_PutAccessGroupPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_PutAccessGroupPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ConflictException **
The request was rejected because it conflicts with the current state of the resource.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that is in conflict. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that is in conflict. This member is present only when the error identifies a resource.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The request was rejected because it referenced a resource that does not exist.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that was not found. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that was not found.
HTTP Status Code: 400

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
<a name="API_PutAccessGroupPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/PutAccessGroupPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/PutAccessGroupPolicy)
