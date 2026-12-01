---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_PutIdentityProviderConfig.html
---

# PutIdentityProviderConfig

Updates the identity provider configuration for an Amplify Gen 3 app.

## Request Syntax
<a name="API_PutIdentityProviderConfig_RequestSyntax"></a>

```
PUT /apps/{{AppName}}/identity-provider-config HTTP/1.1
Content-type: application/json

{
   "ClientToken": "{{string}}",
   "IdentityProviderConfig": { ... },
   "IdentityProviderName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_PutIdentityProviderConfig_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_PutIdentityProviderConfig_RequestSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_PutIdentityProviderConfig_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_PutIdentityProviderConfig_RequestSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** [IdentityProviderConfig](#API_PutIdentityProviderConfig_RequestSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-request-IdentityProviderConfig"></a>
The identity provider configuration.
Type: [IdentityProviderConfigRequest](API_IdentityProviderConfigRequest.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** [IdentityProviderName](#API_PutIdentityProviderConfig_RequestSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-request-IdentityProviderName"></a>
The name of the identity provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z][a-zA-Z0-9_-]*`
Required: Yes

## Response Syntax
<a name="API_PutIdentityProviderConfig_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Status": "string",
   "StatusReason": "string"
}
```

## Response Elements
<a name="API_PutIdentityProviderConfig_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Status](#API_PutIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-response-Status"></a>
The status of the identity provider configuration.
Type: String
Valid Values: `ACTIVE | UPDATING | ROLLED_BACK`

 ** [StatusReason](#API_PutIdentityProviderConfig_ResponseSyntax) **   <a name="amplifygen3-PutIdentityProviderConfig-response-StatusReason"></a>
The reason for the status.
Type: String

## Errors
<a name="API_PutIdentityProviderConfig_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 409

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
<a name="API_PutIdentityProviderConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/PutIdentityProviderConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/PutIdentityProviderConfig)
