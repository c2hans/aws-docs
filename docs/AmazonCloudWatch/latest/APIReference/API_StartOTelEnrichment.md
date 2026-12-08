---
source_url: https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_StartOTelEnrichment.html
---

# StartOTelEnrichment

Enables enrichment and PromQL access for CloudWatch vended metrics for [supported AWS resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingResourceTagsForTelemetry.html) in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2 `CPUUtilization` with an `InstanceId` dimension) are enriched with resource ARN labels and, optionally, resource tag labels, and become queryable using PromQL.

To include resource tag labels, you must also enable resource tags on telemetry for the account. For more information, see [Enable resource tags on telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/EnableResourceTagsOnTelemetry.html). If `EnableTagEnrichment` is `false`, enrichment reads no resource tags, so it does not require resource tags on telemetry.

Optionally, `IncludeFilters` and `ExcludeFilters` limit enrichment to a subset of the account's metrics, and `EnableTagEnrichment` controls whether enriched metrics include resource tag labels. These settings are stored only when this operation starts enrichment. Calling `StartOTelEnrichment` for an account where enrichment is already running has no effect and does not modify the filters or the tag enrichment setting that are applied. To change them, use [UpdateOTelEnrichment](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateOTelEnrichment.html).

## Request Syntax
<a name="API_StartOTelEnrichment_RequestSyntax"></a>

```
{
   "EnableTagEnrichment": {{boolean}},
   "ExcludeFilters": [
      {
         "MetricNames": [ "{{string}}" ],
         "Namespace": "{{string}}"
      }
   ],
   "IncludeFilters": [
      {
         "MetricNames": [ "{{string}}" ],
         "Namespace": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_StartOTelEnrichment_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [EnableTagEnrichment](#API_StartOTelEnrichment_RequestSyntax) **   <a name="ACW-StartOTelEnrichment-request-EnableTagEnrichment"></a>
Specifies whether enriched metrics include resource tag labels. If `true`, enriched metrics include resource tag labels. If `false`, they include resource ARN labels but no resource tag labels. If you omit this parameter, the default is `true`.
When `EnableTagEnrichment` is `true`, enriched metrics that carry resource tag labels are charged at the OTel enrichment rate. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).
Type: Boolean
Required: No

 ** [ExcludeFilters](#API_StartOTelEnrichment_RequestSyntax) **   <a name="ACW-StartOTelEnrichment-request-ExcludeFilters"></a>
The metric namespaces, and the metric names, to leave unenriched. If this parameter is omitted, nothing is excluded.
Amazon CloudWatch applies `ExcludeFilters` after `IncludeFilters`, so a metric that both parameters match is not enriched.
A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined.
Type: Array of [OTelEnrichmentMetricSelector](API_OTelEnrichmentMetricSelector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** [IncludeFilters](#API_StartOTelEnrichment_RequestSyntax) **   <a name="ACW-StartOTelEnrichment-request-IncludeFilters"></a>
The metric namespaces, and the metric names, to enrich. If this parameter is omitted, every namespace that Amazon CloudWatch supports for enrichment is in scope.
A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined.
Type: Array of [OTelEnrichmentMetricSelector](API_OTelEnrichmentMetricSelector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

## Response Syntax
<a name="API_StartOTelEnrichment_ResponseSyntax"></a>

```
{
   "CreatedAt": number,
   "EnableTagEnrichment": boolean,
   "ExcludeFilters": [
      {
         "MetricNames": [ "string" ],
         "Namespace": "string"
      }
   ],
   "IncludeFilters": [
      {
         "MetricNames": [ "string" ],
         "Namespace": "string"
      }
   ],
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_StartOTelEnrichment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CreatedAt](#API_StartOTelEnrichment_ResponseSyntax) **   <a name="ACW-StartOTelEnrichment-response-CreatedAt"></a>
The date and time that enrichment started for the account.
Type: Timestamp

 ** [EnableTagEnrichment](#API_StartOTelEnrichment_ResponseSyntax) **   <a name="ACW-StartOTelEnrichment-response-EnableTagEnrichment"></a>
Specifies whether enriched metrics include resource tag labels for the account.
Type: Boolean

 ** [ExcludeFilters](#API_StartOTelEnrichment_ResponseSyntax) **   <a name="ACW-StartOTelEnrichment-response-ExcludeFilters"></a>
The exclude filters that are stored for the account.
Type: Array of [OTelEnrichmentMetricSelector](API_OTelEnrichmentMetricSelector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [IncludeFilters](#API_StartOTelEnrichment_ResponseSyntax) **   <a name="ACW-StartOTelEnrichment-response-IncludeFilters"></a>
The include filters that are stored for the account.
Type: Array of [OTelEnrichmentMetricSelector](API_OTelEnrichmentMetricSelector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [UpdatedAt](#API_StartOTelEnrichment_ResponseSyntax) **   <a name="ACW-StartOTelEnrichment-response-UpdatedAt"></a>
The date and time that the enrichment configuration for the account was last stored.
Type: Timestamp

## Errors
<a name="API_StartOTelEnrichment_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** ValidationError **
The request failed validation. One or more input parameters do not satisfy the constraints that the operation requires.
HTTP Status Code: 400

## See Also
<a name="API_StartOTelEnrichment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/monitoring-2010-08-01/StartOTelEnrichment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/monitoring-2010-08-01/StartOTelEnrichment)
