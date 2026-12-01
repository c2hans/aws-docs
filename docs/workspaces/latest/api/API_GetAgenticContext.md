---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_GetAgenticContext.html
---

# GetAgenticContext

Describes an agentic context, including its body.

## Request Syntax
<a name="API_GetAgenticContext_RequestSyntax"></a>

```
{
   "AgenticContextId": "{{string}}"
}
```

## Request Parameters
<a name="API_GetAgenticContext_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgenticContextId](#API_GetAgenticContext_RequestSyntax) **   <a name="WorkSpaces-GetAgenticContext-request-AgenticContextId"></a>
The identifier of the context.
Type: String
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

## Response Syntax
<a name="API_GetAgenticContext_ResponseSyntax"></a>

```
{
   "AgenticContext": {
      "ContextBody": "string",
      "ContextBodySizeBytes": number,
      "ContextType": "string",
      "CreatedAt": number,
      "Description": "string",
      "Id": "string",
      "Name": "string",
      "TargetFilePath": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_GetAgenticContext_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticContext](#API_GetAgenticContext_ResponseSyntax) **   <a name="WorkSpaces-GetAgenticContext-response-AgenticContext"></a>
The agentic context.
Type: [AgenticContext](API_AgenticContext.md) object

## Errors
<a name="API_GetAgenticContext_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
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

 ** ThrottlingException **
The request was throttled. Retry the request with exponential backoff.
 ** message **
The exception error message.
HTTP Status Code: 400

 ** ValidationException **
Your request failed validation. Check the error message for the parameter that isn't valid.
HTTP Status Code: 400

## See Also
<a name="API_GetAgenticContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/GetAgenticContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/GetAgenticContext)
