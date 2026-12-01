---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_BatchGetAgenticContextMetadata.html
---

# BatchGetAgenticContextMetadata

Describes the specified agentic contexts, without their bodies. To get the body of a context, call `GetAgenticContext`. If you don't have permission to describe any one of the specified contexts, the operation returns `AccessDeniedException` and no results.

## Request Syntax
<a name="API_BatchGetAgenticContextMetadata_RequestSyntax"></a>

```
{
   "AgenticContextIds": [ "{{string}}" ]
}
```

## Request Parameters
<a name="API_BatchGetAgenticContextMetadata_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgenticContextIds](#API_BatchGetAgenticContextMetadata_RequestSyntax) **   <a name="WorkSpaces-BatchGetAgenticContextMetadata-request-AgenticContextIds"></a>
The identifiers of the contexts to describe. If you specify an identifier more than once, the response includes it only once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

## Response Syntax
<a name="API_BatchGetAgenticContextMetadata_ResponseSyntax"></a>

```
{
   "AgenticContextMetadata": [
      {
         "ContextBodySizeBytes": number,
         "ContextType": "string",
         "CreatedAt": number,
         "Description": "string",
         "Id": "string",
         "Name": "string",
         "TargetFilePath": "string",
         "UpdatedAt": number
      }
   ],
   "Errors": [
      {
         "AgenticContextId": "string",
         "ErrorCode": "string",
         "Message": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BatchGetAgenticContextMetadata_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticContextMetadata](#API_BatchGetAgenticContextMetadata_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticContextMetadata-response-AgenticContextMetadata"></a>
The agentic context metadata.
Type: Array of [AgenticContextMetadata](API_AgenticContextMetadata.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [Errors](#API_BatchGetAgenticContextMetadata_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticContextMetadata-response-Errors"></a>
The identifiers that the service couldn't return, with the reason for each.
Type: Array of [AgenticContextError](API_AgenticContextError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

## Errors
<a name="API_BatchGetAgenticContextMetadata_Errors"></a>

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
<a name="API_BatchGetAgenticContextMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/BatchGetAgenticContextMetadata)
