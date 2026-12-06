---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsPerformanceMonitor.html
---

# GetQueryResultsPerformanceMonitor

Returns the results of a query for the Network Flow Monitor query interface, for a specified query ID and performance monitor. This call returns the top paths for a performance monitor.

Create a query with [ StartQueryPerformanceMonitor](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_StartQueryPerformanceMonitor.html), and then use the query ID with this call to return the results.

## Request Syntax
<a name="API_GetQueryResultsPerformanceMonitor_RequestSyntax"></a>

```
GET /performance-monitors/{{monitorName}}/queries/{{queryId}}/results?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetQueryResultsPerformanceMonitor_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_GetQueryResultsPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-request-uri-maxResults"></a>
The number of query results that you want to return with this call.
Valid Range: Minimum value of 1. Maximum value of 500.

 ** [monitorName](#API_GetQueryResultsPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-request-uri-monitorName"></a>
The name of the performance monitor.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

 ** [nextToken](#API_GetQueryResultsPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-request-uri-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.

 ** [queryId](#API_GetQueryResultsPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-request-uri-queryId"></a>
The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query.
Required: Yes

## Request Body
<a name="API_GetQueryResultsPerformanceMonitor_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetQueryResultsPerformanceMonitor_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "data": [
      [ "string" ]
   ],
   "fields": [
      {
         "name": "string",
         "type": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_GetQueryResultsPerformanceMonitor_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [data](#API_GetQueryResultsPerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-response-data"></a>
The results of the query. Each row contains the values for the columns that `fields` describes, in the same order.
Type: Array of arrays of strings

 ** [fields](#API_GetQueryResultsPerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-response-fields"></a>
The columns that the query returns, in the order that the values for each row appear in `data`.
Type: Array of [QueryField](API_QueryField.md) objects

 ** [nextToken](#API_GetQueryResultsPerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-GetQueryResultsPerformanceMonitor-response-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.
Type: String

## Errors
<a name="API_GetQueryResultsPerformanceMonitor_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient permission to perform this action.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The request specifies a resource that doesn't exist.
HTTP Status Code: 404

 ** ServiceQuotaExceededException **
The request exceeded a service quota.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 429

 ** ValidationException **
Invalid request.
HTTP Status Code: 400

## See Also
<a name="API_GetQueryResultsPerformanceMonitor_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/GetQueryResultsPerformanceMonitor)
