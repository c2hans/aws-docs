---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetDomainConnectUrl.html
---

# GetDomainConnectUrl

Retrieves a signed URL you can use to configure DNS for a custom domain through a supported registrar.

## Request Syntax
<a name="API_GetDomainConnectUrl_RequestSyntax"></a>

```
GET /apps/{{AppName}}/domains/{{DomainName}}/domain-connect?callbackUrl={{CallbackUrl}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetDomainConnectUrl_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetDomainConnectUrl_RequestSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [CallbackUrl](#API_GetDomainConnectUrl_RequestSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-request-uri-CallbackUrl"></a>
The URL to return to after the registrar setup completes.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[^\s\p{C}]+`

 ** [DomainName](#API_GetDomainConnectUrl_RequestSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-request-uri-DomainName"></a>
The domain name.
Length Constraints: Minimum length of 4. Maximum length of 64.
Pattern: `([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}`
Required: Yes

## Request Body
<a name="API_GetDomainConnectUrl_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetDomainConnectUrl_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ProviderDisplayName": "string",
   "ProviderId": "string",
   "SignedRedirectUrl": "string",
   "Status": "string"
}
```

## Response Elements
<a name="API_GetDomainConnectUrl_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ProviderDisplayName](#API_GetDomainConnectUrl_ResponseSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-response-ProviderDisplayName"></a>
The display name of the domain's registrar.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [ProviderId](#API_GetDomainConnectUrl_ResponseSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-response-ProviderId"></a>
The identifier of the domain's registrar.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [SignedRedirectUrl](#API_GetDomainConnectUrl_ResponseSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-response-SignedRedirectUrl"></a>
The signed URL that starts the registrar setup. Present only when one-click setup is available.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

 ** [Status](#API_GetDomainConnectUrl_ResponseSyntax) **   <a name="amplifygen3-GetDomainConnectUrl-response-Status"></a>
Whether one-click setup is available for the domain's registrar.
Type: String
Valid Values: `SUPPORTED | UNSUPPORTED`

## Errors
<a name="API_GetDomainConnectUrl_Errors"></a>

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
<a name="API_GetDomainConnectUrl_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetDomainConnectUrl)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetDomainConnectUrl)
