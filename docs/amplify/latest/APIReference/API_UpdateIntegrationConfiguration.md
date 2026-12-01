---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_UpdateIntegrationConfiguration.html
---

# UpdateIntegrationConfiguration

Updates an integration configuration.

## Request Syntax
<a name="API_UpdateIntegrationConfiguration_RequestSyntax"></a>

```
PATCH /integration-configurations/{{IntegrationName}} HTTP/1.1
Content-type: application/json

{
   "EnvironmentVariables": [
      {
         "Key": "{{string}}",
         "KeyOverride": "{{string}}",
         "Type": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "IntegrationTypeId": "{{string}}",
   "RemoveEnvironmentVariableKeys": [ "{{string}}" ],
   "ResourceConfiguration": { ... }
}
```

## URI Request Parameters
<a name="API_UpdateIntegrationConfiguration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [IntegrationName](#API_UpdateIntegrationConfiguration_RequestSyntax) **   <a name="amplifygen3-UpdateIntegrationConfiguration-request-uri-IntegrationName"></a>
The name of the integration.
Length Constraints: Minimum length of 1. Maximum length of 140.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

## Request Body
<a name="API_UpdateIntegrationConfiguration_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [EnvironmentVariables](#API_UpdateIntegrationConfiguration_RequestSyntax) **   <a name="amplifygen3-UpdateIntegrationConfiguration-request-EnvironmentVariables"></a>
The environment variables that the integration provides to the environments that it is connected to.
Type: Array of [IntegrationEnvironmentVariableInput](API_IntegrationEnvironmentVariableInput.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [IntegrationTypeId](#API_UpdateIntegrationConfiguration_RequestSyntax) **   <a name="amplifygen3-UpdateIntegrationConfiguration-request-IntegrationTypeId"></a>
The ID of the integration type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** [RemoveEnvironmentVariableKeys](#API_UpdateIntegrationConfiguration_RequestSyntax) **   <a name="amplifygen3-UpdateIntegrationConfiguration-request-RemoveEnvironmentVariableKeys"></a>
The keys of the environment variables to remove.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: No

 ** [ResourceConfiguration](#API_UpdateIntegrationConfiguration_RequestSyntax) **   <a name="amplifygen3-UpdateIntegrationConfiguration-request-ResourceConfiguration"></a>
The resource configuration for the integration.
Type: [ResourceConfiguration](API_ResourceConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## Response Syntax
<a name="API_UpdateIntegrationConfiguration_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_UpdateIntegrationConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateIntegrationConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate exceeds the allowed limit.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that caused the throttling.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters or is otherwise malformed.
 ** message **
A message that describes the error.
HTTP Status Code: 400

## See Also
<a name="API_UpdateIntegrationConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/UpdateIntegrationConfiguration)
