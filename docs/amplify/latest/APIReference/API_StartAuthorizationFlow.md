---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_StartAuthorizationFlow.html
---

# StartAuthorizationFlow

Starts connecting a GitHub or GitLab account to your AWS account. The returned URL opens the Git provider page where you sign in and grant access. The AWS Management Console uses this operation when you connect a Git provider account.

## Request Syntax
<a name="API_StartAuthorizationFlow_RequestSyntax"></a>

```
POST /git-connections/authorization/start HTTP/1.1
Content-type: application/json

{
   "Provider": "{{string}}",
   "RedirectUrl": "{{string}}"
}
```

## URI Request Parameters
<a name="API_StartAuthorizationFlow_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_StartAuthorizationFlow_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Provider](#API_StartAuthorizationFlow_RequestSyntax) **   <a name="amplifygen3-StartAuthorizationFlow-request-Provider"></a>
The Git provider.
Type: String
Valid Values: `GITHUB | GITLAB`
Required: Yes

 ** [RedirectUrl](#API_StartAuthorizationFlow_RequestSyntax) **   <a name="amplifygen3-StartAuthorizationFlow-request-RedirectUrl"></a>
The AWS Management Console page to return to after authorization completes.
Type: String
Required: Yes

## Response Syntax
<a name="API_StartAuthorizationFlow_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "GitProviderAuthorizationUrl": "string"
}
```

## Response Elements
<a name="API_StartAuthorizationFlow_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [GitProviderAuthorizationUrl](#API_StartAuthorizationFlow_ResponseSyntax) **   <a name="amplifygen3-StartAuthorizationFlow-response-GitProviderAuthorizationUrl"></a>
The Git provider page where you sign in and grant access.
Type: String

## Errors
<a name="API_StartAuthorizationFlow_Errors"></a>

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
<a name="API_StartAuthorizationFlow_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/StartAuthorizationFlow)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/StartAuthorizationFlow)
