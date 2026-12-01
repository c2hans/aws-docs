---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AssociateWorkspaceAgenticContexts.html
---

# AssociateWorkspaceAgenticContexts

Associates agentic contexts with the specified WorkSpace. The operation ignores contexts that are already associated with the WorkSpace. A WorkSpace can have up to 50 contexts. If the request would exceed this limit, the operation returns `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_AssociateWorkspaceAgenticContexts_RequestSyntax"></a>

```
{
   "AgenticContextIds": [ "{{string}}" ],
   "WorkspaceId": "{{string}}"
}
```

## Request Parameters
<a name="API_AssociateWorkspaceAgenticContexts_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgenticContextIds](#API_AssociateWorkspaceAgenticContexts_RequestSyntax) **   <a name="WorkSpaces-AssociateWorkspaceAgenticContexts-request-AgenticContextIds"></a>
The identifiers of the contexts to associate.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

 ** [WorkspaceId](#API_AssociateWorkspaceAgenticContexts_RequestSyntax) **   <a name="WorkSpaces-AssociateWorkspaceAgenticContexts-request-WorkspaceId"></a>
The identifier of the WorkSpace.
Type: String
Pattern: `^ws-[0-9a-z]{8,63}$`
Required: Yes

## Response Elements
<a name="API_AssociateWorkspaceAgenticContexts_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_AssociateWorkspaceAgenticContexts_Errors"></a>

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
<a name="API_AssociateWorkspaceAgenticContexts_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AssociateWorkspaceAgenticContexts)
