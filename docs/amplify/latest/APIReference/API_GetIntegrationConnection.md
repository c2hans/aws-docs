---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetIntegrationConnection.html
---

# GetIntegrationConnection

Retrieves an integration connection.

## Request Syntax
<a name="API_GetIntegrationConnection_RequestSyntax"></a>

```
GET /integration-connections/{{ConnectionId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetIntegrationConnection_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ConnectionId](#API_GetIntegrationConnection_RequestSyntax) **   <a name="amplifygen3-GetIntegrationConnection-request-uri-ConnectionId"></a>
The ID of the integration connection.
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

## Request Body
<a name="API_GetIntegrationConnection_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetIntegrationConnection_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ConnectionId": "string",
   "CreatedAt": number,
   "EnvironmentArn": "string",
   "IntegrationArn": "string",
   "IntegrationName": "string",
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetIntegrationConnection_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ConnectionId](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-ConnectionId"></a>
The ID of the integration connection.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.

 ** [CreatedAt](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-CreatedAt"></a>
The time at which the integration connection was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [EnvironmentArn](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-EnvironmentArn"></a>
The Amazon Resource Name (ARN) of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [IntegrationArn](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-IntegrationArn"></a>
The Amazon Resource Name (ARN) of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

 ** [IntegrationName](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-IntegrationName"></a>
The name of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 140.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`

 ** [UpdatedAt](#API_GetIntegrationConnection_ResponseSyntax) **   <a name="amplifygen3-GetIntegrationConnection-response-UpdatedAt"></a>
The time at which the integration connection was last updated. The value is in ISO-8601 format.
Type: Timestamp

## Errors
<a name="API_GetIntegrationConnection_Errors"></a>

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
<a name="API_GetIntegrationConnection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetIntegrationConnection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetIntegrationConnection)
