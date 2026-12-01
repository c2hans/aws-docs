---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_StartAgenticAccountSetup.html
---

# StartAgenticAccountSetup

Starts setting up Agentic WorkSpaces for your account in the current Region. Setup is asynchronous. To track its progress, call `GetAgenticAccountSetup`. If setup fails, this operation doesn't return an error. Instead, `GetAgenticAccountSetup` returns the `SETUP_FAILED` status.

## Request Syntax
<a name="API_StartAgenticAccountSetup_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}"
}
```

## Request Parameters
<a name="API_StartAgenticAccountSetup_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_StartAgenticAccountSetup_RequestSyntax) **   <a name="WorkSpaces-StartAgenticAccountSetup-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to make the request idempotent. A new token starts setup only when the status is `NOT_SET_UP` or `SETUP_FAILED`; otherwise the current setup is returned.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[\x21-\x7E]+$`
Required: No

## Response Syntax
<a name="API_StartAgenticAccountSetup_ResponseSyntax"></a>

```
{
   "AgenticAccountSetup": {
      "ErrorCode": "string",
      "ErrorMessage": "string",
      "Status": "string"
   }
}
```

## Response Elements
<a name="API_StartAgenticAccountSetup_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticAccountSetup](#API_StartAgenticAccountSetup_ResponseSyntax) **   <a name="WorkSpaces-StartAgenticAccountSetup-response-AgenticAccountSetup"></a>
The agentic account setup.
Type: [AgenticAccountSetup](API_AgenticAccountSetup.md) object

## Errors
<a name="API_StartAgenticAccountSetup_Errors"></a>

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
<a name="API_StartAgenticAccountSetup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/StartAgenticAccountSetup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/StartAgenticAccountSetup)
