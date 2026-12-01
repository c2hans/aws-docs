---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_UpdateAgenticConnectorActivationStatus.html
---

# UpdateAgenticConnectorActivationStatus

Activates or deactivates an agentic connector for your account. Your account setup must be `READY` first. The change is asynchronous. To track it, check the connector's `ActivationStatus`. You can repeat the same change safely. An account can have up to 25 activated connectors. If activating a connector would exceed this limit, the operation returns `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_UpdateAgenticConnectorActivationStatus_RequestSyntax"></a>

```
{
   "ActivationStatus": "{{string}}",
   "AgenticConnectorId": "{{string}}"
}
```

## Request Parameters
<a name="API_UpdateAgenticConnectorActivationStatus_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ActivationStatus](#API_UpdateAgenticConnectorActivationStatus_RequestSyntax) **   <a name="WorkSpaces-UpdateAgenticConnectorActivationStatus-request-ActivationStatus"></a>
The activation status to set:
+  `ACTIVATED` – You activated the connector.
+  `DEACTIVATED` – You deactivated the connector.
Type: String
Valid Values: `ACTIVATED | DEACTIVATED`
Required: Yes

 ** [AgenticConnectorId](#API_UpdateAgenticConnectorActivationStatus_RequestSyntax) **   <a name="WorkSpaces-UpdateAgenticConnectorActivationStatus-request-AgenticConnectorId"></a>
The identifier of the connector.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: Yes

## Response Syntax
<a name="API_UpdateAgenticConnectorActivationStatus_ResponseSyntax"></a>

```
{
   "AgenticConnector": {
      "ActivationStatus": "string",
      "AllowedTools": [ "string" ],
      "ApiKeySecretArn": "string",
      "Args": [ "string" ],
      "AuthType": "string",
      "BlockedTools": [ "string" ],
      "Command": "string",
      "CreatedAt": number,
      "Description": "string",
      "Id": "string",
      "Name": "string",
      "OAuthConfig": {
         "AuthorizationUrl": "string",
         "ClientId": "string",
         "ClientSecretArn": "string",
         "Scopes": [ "string" ],
         "TokenUrl": "string"
      },
      "ServerType": "string",
      "UpdatedAt": number,
      "Url": "string"
   }
}
```

## Response Elements
<a name="API_UpdateAgenticConnectorActivationStatus_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticConnector](#API_UpdateAgenticConnectorActivationStatus_ResponseSyntax) **   <a name="WorkSpaces-UpdateAgenticConnectorActivationStatus-response-AgenticConnector"></a>
The agentic connector.
Type: [AgenticConnector](API_AgenticConnector.md) object

## Errors
<a name="API_UpdateAgenticConnectorActivationStatus_Errors"></a>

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
<a name="API_UpdateAgenticConnectorActivationStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/UpdateAgenticConnectorActivationStatus)
