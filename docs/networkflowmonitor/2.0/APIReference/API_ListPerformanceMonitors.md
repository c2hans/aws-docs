---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_ListPerformanceMonitors.html
---

# ListPerformanceMonitors

Returns a list of the performance monitors in an account. You can optionally return only the monitors that have a specific status or type.

Results are paginated. Use the `nextToken` parameter to return additional results.

## Request Syntax
<a name="API_ListPerformanceMonitors_RequestSyntax"></a>

```
GET /performance-monitors?maxResults={{maxResults}}&monitorStatus={{monitorStatus}}&monitorType={{monitorType}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListPerformanceMonitors_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListPerformanceMonitors_RequestSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-request-uri-maxResults"></a>
The number of performance monitors that you want to return with this call. If you don't specify a value, the default is 25.
Valid Range: Minimum value of 1. Maximum value of 25.

 ** [monitorStatus](#API_ListPerformanceMonitors_RequestSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-request-uri-monitorStatus"></a>
The status of the performance monitors that you want to return. If you don't specify a status, Network Flow Monitor returns performance monitors with any status.
Valid Values: `PENDING | ACTIVE | INACTIVE | ERROR | DELETING`

 ** [monitorType](#API_ListPerformanceMonitors_RequestSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-request-uri-monitorType"></a>
The type of the performance monitors that you want to return. If you don't specify a type, Network Flow Monitor returns performance monitors of any type.
Valid Values: `VPC`

 ** [nextToken](#API_ListPerformanceMonitors_RequestSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-request-uri-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.

## Request Body
<a name="API_ListPerformanceMonitors_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListPerformanceMonitors_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "monitors": [
      {
         "monitorArn": "string",
         "monitorName": "string",
         "monitorStatus": "string",
         "monitorType": "string",
         "targets": [
            {
               "identifier": "string",
               "type": "string"
            }
         ]
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListPerformanceMonitors_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [monitors](#API_ListPerformanceMonitors_ResponseSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-response-monitors"></a>
The performance monitors in the account.
Type: Array of [PerformanceMonitorSummary](API_PerformanceMonitorSummary.md) objects

 ** [nextToken](#API_ListPerformanceMonitors_ResponseSyntax) **   <a name="networkflowmonitor-ListPerformanceMonitors-response-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.
Type: String

## Errors
<a name="API_ListPerformanceMonitors_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient permission to perform this action.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 429

 ** ValidationException **
Invalid request.
HTTP Status Code: 400

## See Also
<a name="API_ListPerformanceMonitors_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/ListPerformanceMonitors)
