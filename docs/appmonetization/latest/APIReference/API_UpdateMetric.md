---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_UpdateMetric.html
---

# UpdateMetric

Updates an existing metric. Only a draft metric, one that has never been published, can be modified. After a metric is published, every field is frozen and any update is rejected with a ConflictException. To change a published metric, archive it and create a new metric.

## Request Syntax
<a name="API_UpdateMetric_RequestSyntax"></a>

```
PUT /apps/{{appId}}/metrics/{{metricId}} HTTP/1.1
Content-type: application/json

{
   "definition": {
      "filters": [
         {
            "field": "{{string}}",
            "operator": "{{string}}",
            "values": [ "{{string}}" ]
         }
      ],
      "function": "{{string}}",
      "functionField": "{{string}}",
      "groupBy": [ "{{string}}" ],
      "period": "{{string}}"
   },
   "description": "{{string}}",
   "eventType": "{{string}}",
   "name": "{{string}}",
   "unitName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_UpdateMetric_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [metricId](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-uri-metricId"></a>
The ID of the metric to update.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

## Request Body
<a name="API_UpdateMetric_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [definition](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-definition"></a>
The aggregation definition: filters, aggregation function, grouping, and period.
Type: [MetricDefinition](API_MetricDefinition.md) object
Required: No

 ** [description](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-description"></a>
A description of what the metric measures.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Required: No

 ** [eventType](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-eventType"></a>
The event type this metric aggregates.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z][a-z0-9_.]{0,63}`
Required: No

 ** [name](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-name"></a>
A human-readable display name for the metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `\s*\S[\s\S]*`
Required: No

 ** [unitName](#API_UpdateMetric_RequestSyntax) **   <a name="appmonetization-UpdateMetric-request-unitName"></a>
The unit of measure for the metric (for example, "requests"), in lowercase snake\_case.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z][a-z0-9_]*`
Required: No

## Response Syntax
<a name="API_UpdateMetric_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "metric": {
      "appId": "string",
      "arn": "string",
      "definition": {
         "filters": [
            {
               "field": "string",
               "operator": "string",
               "values": [ "string" ]
            }
         ],
         "function": "string",
         "functionField": "string",
         "groupBy": [ "string" ],
         "period": "string"
      },
      "description": "string",
      "eventType": "string",
      "metricId": "string",
      "name": "string",
      "stage": "string",
      "unitName": "string"
   }
}
```

## Response Elements
<a name="API_UpdateMetric_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [metric](#API_UpdateMetric_ResponseSyntax) **   <a name="appmonetization-UpdateMetric-response-metric"></a>
The updated metric.
Type: [Metric](API_Metric.md) object

## Errors
<a name="API_UpdateMetric_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller does not have sufficient permission to perform this action.
 ** message **
Human-readable description of the access-denied condition.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
 ** message **
Human-readable description of the conflict.
 ** resourceId **
Identifier of the resource in a conflicting state.
 ** resourceType **
Type of the resource in a conflicting state.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** message **
Human-readable description of the server error.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
HTTP Status Code: 500

 ** InvalidConfigurationException **
The requested configuration is not valid.
 ** message **
Human-readable description of the invalid configuration.
HTTP Status Code: 422

 ** ResourceNotFoundException **
The referenced resource does not exist.
 ** message **
Human-readable description of the missing resource.
 ** resourceId **
Identifier of the resource that was not found.
 ** resourceType **
Type of the resource that was not found (for example, "App" or "Plan").
HTTP Status Code: 404

 ** RevisionConflictException **
The request's revision does not match the resource's current revision. Retry with the current revision.
 ** currentRevision **
Current revision, so the client can retry without a separate read.
 ** message **
Human-readable description of the revision conflict.
HTTP Status Code: 409

 ** ServiceQuotaExceededException **
The request would cause a service quota to be exceeded.
 ** message **
Human-readable description of the exceeded quota.
 ** quotaCode **
Service Quotas identifier for the exceeded quota.
 ** resourceId **
Identifier of the resource affected.
 ** resourceType **
Type of the resource affected.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Human-readable description of the throttling condition.
 ** quotaCode **
Service Quotas identifier for the throttled quota.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 429

 ** ValidationException **
The request failed input validation.
 ** fieldList **
The specific input fields that failed validation, when applicable.
 ** message **
Human-readable description of what failed validation.
 ** reason **
Machine-readable reason the request failed validation, so callers act without parsing the message.
HTTP Status Code: 400

## See Also
<a name="API_UpdateMetric_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/UpdateMetric)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/UpdateMetric)
