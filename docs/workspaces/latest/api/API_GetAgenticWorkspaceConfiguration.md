---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_GetAgenticWorkspaceConfiguration.html
---

# GetAgenticWorkspaceConfiguration

Describes the agentic configuration of the specified WorkSpace, including its models, agent runtime, connectors, contexts, enforced policies, and agent health.

## Request Syntax
<a name="API_GetAgenticWorkspaceConfiguration_RequestSyntax"></a>

```
{
   "WorkspaceId": "{{string}}"
}
```

## Request Parameters
<a name="API_GetAgenticWorkspaceConfiguration_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [WorkspaceId](#API_GetAgenticWorkspaceConfiguration_RequestSyntax) **   <a name="WorkSpaces-GetAgenticWorkspaceConfiguration-request-WorkspaceId"></a>
The identifier of the WorkSpace.
Type: String
Pattern: `^ws-[0-9a-z]{8,63}$`
Required: Yes

## Response Syntax
<a name="API_GetAgenticWorkspaceConfiguration_ResponseSyntax"></a>

```
{
   "AgenticWorkspaceConfiguration": {
      "AgentEnforcedPolicy": {
         "ErrorCode": "string",
         "ErrorMessage": "string",
         "PolicyId": "string",
         "SyncStatus": "string"
      },
      "AgenticRuntimeState": {
         "ErrorCode": "string",
         "ErrorMessage": "string",
         "Status": "string"
      },
      "AgentRuntime": {
         "Id": "string",
         "Name": "string"
      },
      "Connectors": [
         {
            "Id": "string",
            "Name": "string"
         }
      ],
      "Contexts": [
         {
            "ContextType": "string",
            "FileName": "string",
            "Id": "string",
            "Name": "string"
         }
      ],
      "Models": [
         {
            "Id": "string",
            "Name": "string"
         }
      ],
      "WorkspaceEnforcedPolicy": {
         "ErrorCode": "string",
         "ErrorMessage": "string",
         "PolicyId": "string",
         "SyncStatus": "string"
      }
   }
}
```

## Response Elements
<a name="API_GetAgenticWorkspaceConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticWorkspaceConfiguration](#API_GetAgenticWorkspaceConfiguration_ResponseSyntax) **   <a name="WorkSpaces-GetAgenticWorkspaceConfiguration-response-AgenticWorkspaceConfiguration"></a>
The agentic configuration of the WorkSpace.
Type: [AgenticWorkspaceConfiguration](API_AgenticWorkspaceConfiguration.md) object

## Errors
<a name="API_GetAgenticWorkspaceConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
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
<a name="API_GetAgenticWorkspaceConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/GetAgenticWorkspaceConfiguration)
