---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_CreateAgenticPersonaConfiguration.html
---

# CreateAgenticPersonaConfiguration

Creates an Amazon WorkSpaces agentic persona configuration with the specified models, connectors, contexts, and enforced policies. The name must be unique among the persona configurations in your account.

If the name is in use, the operation returns `ConflictException`, and its `ResourceId` identifies the existing persona configuration. If you exceed the persona or tag limit, it returns `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_CreateAgenticPersonaConfiguration_RequestSyntax"></a>

```
{
   "AgentEnforcedPolicyId": "{{string}}",
   "AgenticConnectorIds": [ "{{string}}" ],
   "AgenticContextIds": [ "{{string}}" ],
   "ClientToken": "{{string}}",
   "Description": "{{string}}",
   "ModelIds": [ "{{string}}" ],
   "Name": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "WorkspaceEnforcedPolicyId": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateAgenticPersonaConfiguration_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgentEnforcedPolicyId](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-AgentEnforcedPolicyId"></a>
The identifier of the agent-enforced policy to apply to WorkSpaces created with this configuration.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsae-[0-9a-z]{8,59}$`
Required: No

 ** [AgenticConnectorIds](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-AgenticConnectorIds"></a>
The identifiers of the connectors to add to WorkSpaces created with this configuration. The connectors must be activated for your account.
Type: Array of strings
Array Members: Maximum number of 25 items.
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: No

 ** [AgenticContextIds](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-AgenticContextIds"></a>
The identifiers of the contexts to add to WorkSpaces created with this configuration.
Type: Array of strings
Array Members: Maximum number of 50 items.
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: No

 ** [ClientToken](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another persona configuration.
If you reuse the token with different parameters, the operation returns `ValidationException`. If you deleted the persona configuration created with this token, the operation returns `ResourceNotFoundException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[\x21-\x7E]+$`
Required: No

 ** [Description](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-Description"></a>
The description of the persona configuration.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

 ** [ModelIds](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-ModelIds"></a>
The identifiers of the models that WorkSpaces created with this configuration can use. Specify 1–25 models. The models must be on your account's model list.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[a-z0-9][a-z0-9._:-]*$`
Required: Yes

 ** [Name](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-Name"></a>
The name of the persona configuration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** [Tags](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-Tags"></a>
The tags to add to the persona configuration.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** [WorkspaceEnforcedPolicyId](#API_CreateAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-request-WorkspaceEnforcedPolicyId"></a>
The identifier of the WorkSpace-enforced policy to apply to WorkSpaces created with this configuration.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsep-[0-9a-z]{8,59}$`
Required: No

## Response Syntax
<a name="API_CreateAgenticPersonaConfiguration_ResponseSyntax"></a>

```
{
   "AgenticPersonaConfigurationId": "string"
}
```

## Response Elements
<a name="API_CreateAgenticPersonaConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticPersonaConfigurationId](#API_CreateAgenticPersonaConfiguration_ResponseSyntax) **   <a name="WorkSpaces-CreateAgenticPersonaConfiguration-response-AgenticPersonaConfigurationId"></a>
The identifier of the persona configuration.
Type: String
Length Constraints: Minimum length of 14. Maximum length of 64.
Pattern: `^wsapc-[0-9a-z]{8,58}$`

## Errors
<a name="API_CreateAgenticPersonaConfiguration_Errors"></a>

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
<a name="API_CreateAgenticPersonaConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/CreateAgenticPersonaConfiguration)
