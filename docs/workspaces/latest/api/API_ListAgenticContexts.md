---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_ListAgenticContexts.html
---

# ListAgenticContexts

Lists the agentic contexts in your account. This operation is paginated. To get the next page, pass the `NextToken` from the previous response.

## Request Syntax
<a name="API_ListAgenticContexts_RequestSyntax"></a>

```
{
   "ContextType": "{{string}}",
   "MaxResults": {{number}},
   "NextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_ListAgenticContexts_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ContextType](#API_ListAgenticContexts_RequestSyntax) **   <a name="WorkSpaces-ListAgenticContexts-request-ContextType"></a>
If you specify this field, the operation returns only contexts of this type. Omit it to return contexts of every type. When you filter by type, a page can contain fewer than `MaxResults` items, or none, even when more results are available. Continue to call the operation until the response doesn't include a `NextToken`.
Type: String
Valid Values: `STEERING | SKILL | WORKFLOW`
Required: No

 ** [MaxResults](#API_ListAgenticContexts_RequestSyntax) **   <a name="WorkSpaces-ListAgenticContexts-request-MaxResults"></a>
The maximum number of items to return. Valid range: 1–100.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_ListAgenticContexts_RequestSyntax) **   <a name="WorkSpaces-ListAgenticContexts-request-NextToken"></a>
If you received a `NextToken` from a previous call that was paginated, provide this token to receive the next set of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## Response Syntax
<a name="API_ListAgenticContexts_ResponseSyntax"></a>

```
{
   "AgenticContextSummaries": [
      {
         "ContextType": "string",
         "Description": "string",
         "Id": "string",
         "Name": "string"
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListAgenticContexts_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticContextSummaries](#API_ListAgenticContexts_ResponseSyntax) **   <a name="WorkSpaces-ListAgenticContexts-response-AgenticContextSummaries"></a>
The agentic context summaries.
Type: Array of [AgenticContextSummary](API_AgenticContextSummary.md) objects
Array Members: Maximum number of 100 items.

 ** [NextToken](#API_ListAgenticContexts_ResponseSyntax) **   <a name="WorkSpaces-ListAgenticContexts-response-NextToken"></a>
The token to use to retrieve the next page of results, or null if there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListAgenticContexts_Errors"></a>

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
<a name="API_ListAgenticContexts_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/ListAgenticContexts)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/ListAgenticContexts)
