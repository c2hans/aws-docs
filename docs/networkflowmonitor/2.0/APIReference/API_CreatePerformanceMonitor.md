---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_CreatePerformanceMonitor.html
---

# CreatePerformanceMonitor

Create a performance monitor to monitor the traffic of the Amazon Virtual Private Clouds (VPCs) that you specify as targets, to determine whether the AWS network is causing issues for your workloads. With a performance monitor, you can identify network degradation across paths between Availability Zones and across AWS Regions.

## Request Syntax
<a name="API_CreatePerformanceMonitor_RequestSyntax"></a>

```
POST /performance-monitors HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "monitorName": "{{string}}",
   "scopeArn": "{{string}}",
   "tags": {
      "{{string}}" : "{{string}}"
   },
   "targets": [
      {
         "identifier": "{{string}}",
         "type": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_CreatePerformanceMonitor_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreatePerformanceMonitor_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_CreatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-request-clientToken"></a>
A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. If the token matches a previous request, the service ignores the request without returning an error. Don't reuse the same client token for other API requests.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}`
Required: No

 ** [monitorName](#API_CreatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-request-monitorName"></a>
The name of the performance monitor.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

 ** [scopeArn](#API_CreatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-request-scopeArn"></a>
The Amazon Resource Name (ARN) of the scope for the performance monitor.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:.*`
Required: No

 ** [tags](#API_CreatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-request-tags"></a>
The tags for a performance monitor. You can add a maximum of 200 tags.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [targets](#API_CreatePerformanceMonitor_RequestSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-request-targets"></a>
The resources to monitor. Each target identifies a resource, currently a VPC, for which you can track network performance. For a VPC, specify the VPC ARN.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: Yes

## Response Syntax
<a name="API_CreatePerformanceMonitor_ResponseSyntax"></a>

```
HTTP/1.1 201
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
<a name="API_CreatePerformanceMonitor_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-createdAt"></a>
The date and time when the performance monitor was created.
Type: Timestamp

 ** [modifiedAt](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-modifiedAt"></a>
The date and time when the performance monitor was last modified.
Type: Timestamp

 ** [monitorArn](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-monitorArn"></a>
The Amazon Resource Name (ARN) of the performance monitor.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 512.
Pattern: `arn:.*`

 ** [monitorName](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-monitorName"></a>
The name of the performance monitor.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`

 ** [monitorStatus](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-monitorStatus"></a>
The status of a performance monitor. The status can be one of the following
+  `PENDING`: The performance monitor is in the process of being created.
+  `ACTIVE`: The performance monitor is active.
+  `INACTIVE`: The performance monitor is inactive.
+  `ERROR`: The performance monitor can't be created or updated.
+  `DELETING`: The performance monitor is in the process of being deleted.
Type: String
Valid Values: `PENDING | ACTIVE | INACTIVE | ERROR | DELETING`

 ** [monitorType](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-monitorType"></a>
The type of resource that you monitor determines the type of the performance monitor.
Type: String
Valid Values: `VPC`

 ** [tags](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-tags"></a>
The tags for a performance monitor.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [targets](#API_CreatePerformanceMonitor_ResponseSyntax) **   <a name="networkflowmonitor-CreatePerformanceMonitor-response-targets"></a>
The resources that the performance monitor tracks network performance for.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects

## Errors
<a name="API_CreatePerformanceMonitor_Errors"></a>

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
<a name="API_CreatePerformanceMonitor_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/CreatePerformanceMonitor)
