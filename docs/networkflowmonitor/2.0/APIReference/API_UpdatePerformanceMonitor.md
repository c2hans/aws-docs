---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_UpdatePerformanceMonitor.html
---

# UpdatePerformanceMonitor

Update a performance monitor, to add or remove the resources that the monitor tracks network performance for.

## Request Syntax
<a name="API_UpdatePerformanceMonitor_RequestSyntax"></a>

```
PATCH /performance-monitors/{{monitorName}} HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "targetsToAdd": [
      {
         "identifier": "{{string}}",
         "type": "{{string}}"
      }
   ],
   "targetsToRemove": [
      {
         "identifier": "{{string}}",
         "type": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_UpdatePerformanceMonitor_RequestParameters"></a>

The request uses the following URI parameters.

 ** [monitorName](#API_UpdatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-request-uri-monitorName"></a>
The name of the performance monitor.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Request Body
<a name="API_UpdatePerformanceMonitor_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_UpdatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-request-clientToken"></a>
A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. If the token matches a previous request, the service ignores the request without returning an error. Don't reuse the same client token for other API requests.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}`
Required: No

 ** [targetsToAdd](#API_UpdatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-request-targetsToAdd"></a>
The resources to add to the performance monitor.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** [targetsToRemove](#API_UpdatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-request-targetsToRemove"></a>
The resources to remove from the performance monitor.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

## Response Syntax
<a name="API_UpdatePerformanceMonitor_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "createdAt": number,
   "modifiedAt": number,
   "monitorArn": "string",
   "monitorName": "string",
   "monitorStatus": "string",
   "monitorType": "string",
   "tags": {
      "string" : "string"
   },
   "targets": [
      {
         "identifier": "string",
         "type": "string"
      }
   ]
}
```

## Response Elements
<a name="API_UpdatePerformanceMonitor_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-createdAt"></a>
The date and time when the performance monitor was created.
Type: Timestamp

 ** [modifiedAt](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-modifiedAt"></a>
The date and time when the performance monitor was last modified.
Type: Timestamp

 ** [monitorArn](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-monitorArn"></a>
The Amazon Resource Name (ARN) of the performance monitor.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 512.
Pattern: `arn:.*`

 ** [monitorName](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-monitorName"></a>
The name of the performance monitor.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`

 ** [monitorStatus](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-monitorStatus"></a>
The status of a performance monitor. The status can be one of the following
+  `PENDING`: The performance monitor is in the process of being created.
+  `ACTIVE`: The performance monitor is active.
+  `INACTIVE`: The performance monitor is inactive.
+  `ERROR`: The performance monitor can't be created or updated.
+  `DELETING`: The performance monitor is in the process of being deleted.
Type: String
Valid Values: `PENDING | ACTIVE | INACTIVE | ERROR | DELETING`

 ** [monitorType](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-monitorType"></a>
The type of resource that you monitor determines the type of the performance monitor.
Type: String
Valid Values: `VPC`

 ** [tags](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-tags"></a>
The tags for a performance monitor.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [targets](#API_UpdatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-UpdatePerformanceMonitor-response-targets"></a>
The resources that the performance monitor tracks network performance for.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects

## Errors
<a name="API_UpdatePerformanceMonitor_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient permission to perform this action.
HTTP Status Code: 403

 ** ConflictException **
The requested resource is in use.
HTTP Status Code: 409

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
<a name="API_UpdatePerformanceMonitor_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/UpdatePerformanceMonitor)
