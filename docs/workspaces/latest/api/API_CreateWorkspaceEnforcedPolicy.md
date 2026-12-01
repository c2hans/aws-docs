---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_CreateWorkspaceEnforcedPolicy.html
---

# CreateWorkspaceEnforcedPolicy

Creates a WorkSpace-enforced policy, which the WorkSpace applies. The name must be unique among the WorkSpace-enforced policies in your account. If it isn't, the operation returns `ConflictException`, and its `ResourceId` identifies the existing policy. If your account would exceed its maximum number of WorkSpace-enforced policies, the operation returns `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_CreateWorkspaceEnforcedPolicy_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "Name": "{{string}}",
   "PolicyBody": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_CreateWorkspaceEnforcedPolicy_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateWorkspaceEnforcedPolicy_RequestSyntax) **   <a name="WorkSpaces-CreateWorkspaceEnforcedPolicy-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another WorkSpace-enforced policy.
If you reuse the token with different parameters, the operation returns `ValidationException`. If you deleted the policy created with this token, the operation returns `ConflictException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[\x21-\x7E]+$`
Required: No

 ** [Name](#API_CreateWorkspaceEnforcedPolicy_RequestSyntax) **   <a name="WorkSpaces-CreateWorkspaceEnforcedPolicy-request-Name"></a>
The name of the WorkSpace-enforced policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** [PolicyBody](#API_CreateWorkspaceEnforcedPolicy_RequestSyntax) **   <a name="WorkSpaces-CreateWorkspaceEnforcedPolicy-request-PolicyBody"></a>
Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long and can't contain control characters other than tab, line feed, and carriage return.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 65536.
Pattern: `^[^\x00-\x08\x0B\x0C\x0E-\x1F]+$`
Required: Yes

 ** [Tags](#API_CreateWorkspaceEnforcedPolicy_RequestSyntax) **   <a name="WorkSpaces-CreateWorkspaceEnforcedPolicy-request-Tags"></a>
The tags to add to the WorkSpace-enforced policy. Each tag key can appear only once.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## Response Syntax
<a name="API_CreateWorkspaceEnforcedPolicy_ResponseSyntax"></a>

```
{
   "PolicySummary": {
      "CreatedAt": number,
      "Id": "string",
      "Name": "string",
      "Owner": "string"
   }
}
```

## Response Elements
<a name="API_CreateWorkspaceEnforcedPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [PolicySummary](#API_CreateWorkspaceEnforcedPolicy_ResponseSyntax) **   <a name="WorkSpaces-CreateWorkspaceEnforcedPolicy-response-PolicySummary"></a>
Summary information about the new policy. The response doesn't include the policy document.
Type: [WorkspaceEnforcedPolicySummary](API_WorkspaceEnforcedPolicySummary.md) object

## Errors
<a name="API_CreateWorkspaceEnforcedPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
HTTP Status Code: 400

 ** ConflictException **
The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.
 ** ResourceId **
The identifier of the existing resource that the request conflicts with. This field is present only when known.
HTTP Status Code: 400

 ** ServiceQuotaExceededException **
The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.
 ** message **
The exception error message.
 ** QuotaCode **
The code of the quota that would be exceeded. This field is present only when known.
 ** ResourceId **
The identifier of the resource whose quota would be exceeded. This field is present only when known.
 ** ResourceType **
The type of the resource whose quota would be exceeded. This field is present only when known.
 ** ServiceCode **
The code of the service that owns the quota. This field is present only when known.
HTTP Status Code: 400

 ** ThrottlingException **
The request was throttled. Retry the request with exponential backoff.
 ** message **
The exception error message.
HTTP Status Code: 400

 ** ValidationException **
Your request failed validation. Check the error message for the parameter that isn't valid.
HTTP Status Code: 400

## See Also
<a name="API_CreateWorkspaceEnforcedPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/CreateWorkspaceEnforcedPolicy)
