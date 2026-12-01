---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_BatchGetAgenticPersonaConfiguration.html
---

# BatchGetAgenticPersonaConfiguration

Describes the specified agentic persona configurations. If you don't have permission to describe any one of the specified persona configurations, the operation returns `AccessDeniedException` and no results.

## Request Syntax
<a name="API_BatchGetAgenticPersonaConfiguration_RequestSyntax"></a>

```
{
   "AgenticPersonaConfigurationIds": [ "{{string}}" ]
}
```

## Request Parameters
<a name="API_BatchGetAgenticPersonaConfiguration_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgenticPersonaConfigurationIds](#API_BatchGetAgenticPersonaConfiguration_RequestSyntax) **   <a name="WorkSpaces-BatchGetAgenticPersonaConfiguration-request-AgenticPersonaConfigurationIds"></a>
The identifiers of the persona configurations to describe. If you specify an identifier more than once, the response includes it only once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 14. Maximum length of 64.
Pattern: `^wsapc-[0-9a-z]{8,58}$`
Required: Yes

## Response Syntax
<a name="API_BatchGetAgenticPersonaConfiguration_ResponseSyntax"></a>

```
{
   "AgenticPersonaConfigurations": [
      {
         "AgentEnforcedPolicyId": "string",
         "AgenticConnectorIds": [ "string" ],
         "AgenticContextIds": [ "string" ],
         "AgentRuntimeId": "string",
         "CreatedAt": number,
         "Description": "string",
         "Id": "string",
         "ModelIds": [ "string" ],
         "Name": "string",
         "WorkspaceEnforcedPolicyId": "string"
      }
   ],
   "Errors": [
      {
         "AgenticPersonaConfigurationId": "string",
         "ErrorCode": "string",
         "Message": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BatchGetAgenticPersonaConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticPersonaConfigurations](#API_BatchGetAgenticPersonaConfiguration_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticPersonaConfiguration-response-AgenticPersonaConfigurations"></a>
The agentic persona configurations.
Type: Array of [AgenticPersonaConfiguration](API_AgenticPersonaConfiguration.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [Errors](#API_BatchGetAgenticPersonaConfiguration_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticPersonaConfiguration-response-Errors"></a>
The identifiers that the service couldn't return, with the reason for each.
Type: Array of [AgenticPersonaConfigurationError](API_AgenticPersonaConfigurationError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

## Errors
<a name="API_BatchGetAgenticPersonaConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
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
<a name="API_BatchGetAgenticPersonaConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/BatchGetAgenticPersonaConfiguration)
