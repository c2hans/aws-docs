---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetIdentityProviderConfig.html
---

# GetIdentityProviderConfig

Retrieves the identity provider configuration for an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetIdentityProviderConfig_RequestSyntax"></a>

```
GET /apps/{{AppName}}/identity-provider-config HTTP/1.1
```

## URI Request Parameters
<a name="API_GetIdentityProviderConfig_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetIdentityProviderConfig_RequestSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetIdentityProviderConfig_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetIdentityProviderConfig_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppName": "string",
   "CreatedAt": number,
   "IdentityProviderConfig": { ... },
   "IdentityProviderName": "string",
   "Status": "string",
   "StatusReason": "string",
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetIdentityProviderConfig_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppName](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [CreatedAt](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-CreatedAt"></a>
The time at which the identity provider configuration was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [IdentityProviderConfig](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-IdentityProviderConfig"></a>
The identity provider configuration.
Type: [IdentityProviderConfig](API_IdentityProviderConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [IdentityProviderName](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-IdentityProviderName"></a>
The name of the identity provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z][a-zA-Z0-9_-]*`

 ** [Status](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-Status"></a>
The status of the identity provider configuration.
Type: String
Valid Values: `ACTIVE | UPDATING | ROLLED_BACK`

 ** [StatusReason](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-StatusReason"></a>
The reason for the status.
Type: String

 ** [UpdatedAt](#API_GetIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-GetIdentityProviderConfig-response-UpdatedAt"></a>
The time at which the identity provider configuration was last updated. The value is in ISO-8601 format.
Type: Timestamp

## Errors
<a name="API_GetIdentityProviderConfig_Errors"></a>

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
<a name="API_GetIdentityProviderConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetIdentityProviderConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetIdentityProviderConfig)
