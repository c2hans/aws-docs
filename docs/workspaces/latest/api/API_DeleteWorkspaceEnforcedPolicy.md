---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_DeleteWorkspaceEnforcedPolicy.html
---

# DeleteWorkspaceEnforcedPolicy

Deletes a WorkSpace-enforced policy that you created. You can't undo this action. You can't delete a policy that Amazon owns. If you try, the operation returns `ValidationException`. You can't delete a policy that a persona configuration or a WorkSpace uses. If you try, the operation returns `ConflictException`, and its `ResourceId` identifies a persona configuration or WorkSpace that uses the policy.

## Request Syntax
<a name="API_DeleteWorkspaceEnforcedPolicy_RequestSyntax"></a>

```
{
   "PolicyId": "{{string}}"
}
```

## Request Parameters
<a name="API_DeleteWorkspaceEnforcedPolicy_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [PolicyId](#API_DeleteWorkspaceEnforcedPolicy_RequestSyntax) **   <a name="WorkSpaces-DeleteWorkspaceEnforcedPolicy-request-PolicyId"></a>
The identifier of the policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsep-[0-9a-z]{8,59}$`
Required: Yes

## Response Elements
<a name="API_DeleteWorkspaceEnforcedPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_DeleteWorkspaceEnforcedPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
HTTP Status Code: 400

 ** ConflictException **
The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.
 ** ResourceId **
The identifier of the existing resource that the request conflicts with. This field is present only when known.
HTTP Status Code: 400

 ** ResourceNotFoundException **
The resource could not be found.
 ** message **
The resource could not be found.
 ** ResourceId **
The ID of the resource that could not be found.
 ** ResourceType **
The type of the resource that wasn't found. This field is present only when known.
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
<a name="API_DeleteWorkspaceEnforcedPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/DeleteWorkspaceEnforcedPolicy)
