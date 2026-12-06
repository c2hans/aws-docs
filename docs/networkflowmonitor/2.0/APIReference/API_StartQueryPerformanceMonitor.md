---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_StartQueryPerformanceMonitor.html
---

# StartQueryPerformanceMonitor

Create a query that you can use with the Network Flow Monitor query interface to return the top paths for a performance monitor. Specify the performance monitor that you want to create the query for.

The call returns a query ID that you can use with [ GetQueryResultsPerformanceMonitor](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsPerformanceMonitor.html) to return the results of the query.

Top paths in Network Flow Monitor are the network paths used by the traffic for the resources that a performance monitor tracks, ranked by impact score and then by traffic volume. Each path includes the traffic and round-trip time for the path, together with a breakdown of the subnet pairs that the path includes.

## Request Syntax
<a name="API_StartQueryPerformanceMonitor_RequestSyntax"></a>

```
POST /performance-monitors/{{monitorName}}/queries HTTP/1.1
Content-type: application/json

{
   "endTime": "{{string}}",
   "filterParameters": [
      {
         "field": "{{string}}",
         "operator": "{{string}}",
         "values": [ "{{string}}" ]
      }
   ],
   "limit": {{number}},
   "queryType": "{{string}}",
   "startTime": "{{string}}"
}
```

## URI Request Parameters
<a name="API_StartQueryPerformanceMonitor_RequestParameters"></a>

The request uses the following URI parameters.

 ** [monitorName](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-uri-monitorName"></a>
The name of the performance monitor.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Request Body
<a name="API_StartQueryPerformanceMonitor_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [endTime](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-endTime"></a>
The timestamp that is the date and time end of the period that you want to retrieve results for with your query.
Type: Timestamp
Required: Yes

 ** [filterParameters](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-filterParameters"></a>
The filters for the query, to return a subset of the top paths. For a `TOP_PATHS` query, you can filter on the following fields:
+  `local_az_id`: The Availability Zone ID of the local end of a path
+  `remote_az_id`: The Availability Zone ID of the remote end of a path
+  `impact_level`: The impact level of a path
When you filter on `impact_level`, Network Flow Monitor compares the filter with the most severe impact level for the path over the time period of the query, and the traffic and round-trip time that Network Flow Monitor returns for each path still cover the full time period. Paths that have no impact data don't match an `impact_level` filter, including a `NOT_EQUALS` filter. Network Flow Monitor doesn't filter the subnet pairs within a path by impact level.
Type: Array of [FilterParameter](API_FilterParameter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** [limit](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-limit"></a>
The maximum number of top paths that you want the query to return.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 500.
Required: No

 ** [queryType](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-queryType"></a>
The type of query that you want to create. Specify `TOP_PATHS` to return the top paths for the performance monitor.
Type: String
Valid Values: `TOP_PATHS`
Required: Yes

 ** [startTime](#API_StartQueryPerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-request-startTime"></a>
The timestamp that is the date and time that is the beginning of the period that you want to retrieve results for with your query.
Type: Timestamp
Required: Yes

## Response Syntax
<a name="API_StartQueryPerformanceMonitor_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "queryId": "string"
}
```

## Response Elements
<a name="API_StartQueryPerformanceMonitor_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [queryId](#API_StartQueryPerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-StartQueryPerformanceMonitor-response-queryId"></a>
The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query.
Type: String

## Errors
<a name="API_StartQueryPerformanceMonitor_Errors"></a>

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
<a name="API_StartQueryPerformanceMonitor_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/StartQueryPerformanceMonitor)
