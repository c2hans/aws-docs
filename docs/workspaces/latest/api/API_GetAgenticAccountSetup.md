---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_GetAgenticAccountSetup.html
---

# GetAgenticAccountSetup

Describes the agentic setup of your account in the current Region. If you haven't set up your account, the status is `NOT_SET_UP`.

## Response Syntax
<a name="API_GetAgenticAccountSetup_ResponseSyntax"></a>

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
<a name="API_GetAgenticAccountSetup_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticAccountSetup](#API_GetAgenticAccountSetup_ResponseSyntax) **   <a name="WorkSpaces-GetAgenticAccountSetup-response-AgenticAccountSetup"></a>
The agentic account setup.
Type: [AgenticAccountSetup](API_AgenticAccountSetup.md) object

## Errors
<a name="API_GetAgenticAccountSetup_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
HTTP Status Code: 400

 ** ThrottlingException **
The request was throttled. Retry the request with exponential backoff.
 ** message **
The exception error message.
HTTP Status Code: 400

## See Also
<a name="API_GetAgenticAccountSetup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/GetAgenticAccountSetup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/GetAgenticAccountSetup)
