---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListAnomalies.html
---

# ListAnomalies

This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Retrieves the anomalies matching the given filters.

## Request Parameters
<a name="API_ListAnomalies_RequestParameters"></a>

 ** anomalyIds **
Optional batch-get filter. When set, anomalies are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned anomalies per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them.
anomalyIds is mutually exclusive with the other filters (timeRange, services, signalTypes, severity, sourceAccountId) — passing any of them alongside anomalyIds returns a ValidationException. Use a follow-up ListAnomalies call without anomalyIds for filtered queries.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Fixed length of 64.
Pattern: `[0-9a-f]{64}`
Required: No

 ** maxResults **
Maximum number of anomalies to return per page.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
Pagination token from a previous response.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** services **
Filter by service names.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** severity **
Filter by severity level. Anomaly severities are lowercase, so send "high", not "HIGH". One level only; there is no severity list and no minimum-severity filter.
Type: String
Valid Values: `info | low | medium | high | critical`
Required: No

 ** signalTypes **
Filter by signal types (e.g. logs, metrics, traces).
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 3 items.
Valid Values: `logs | metrics | traces`
Required: No

 ** sourceAccountId **
Filter by the accounts that produced the signal.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: No

 ** timeRange **
Time window to scope the anomaly search.
Type: [IntelligenceTimeRange](API_IntelligenceTimeRange.md) object
Required: No

## Response Elements
<a name="API_ListAnomalies_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The anomalies matching the request, up to maxResults.
Type: Array of [Anomaly](API_Anomaly.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** nextToken **
Opaque cursor for fetching the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListAnomalies_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

 ** ThrottlingException **
The request was throttled due to exceeding the allowed request rate.
 ** retryAfterSeconds **
The number of seconds to wait before retrying the request. Not always present.
HTTP Status Code: 429

 ** ValidationException **
A parameter is specified incorrectly.
 ** errorCode **
The error code associated with the validation failure.
HTTP Status Code: 400

## Examples
<a name="API_ListAnomalies_Examples"></a>

### List high-severity log anomalies for a service
<a name="API_ListAnomalies_Example_1"></a>

The following example lists the high-severity anomalies detected in the logs of one service over a one-hour window. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListAnomalies_Example_1_Request"></a>

```
{
  "maxResults": 25,
  "services": [
    "checkout-service"
  ],
  "severity": "high",
  "signalTypes": [
    "logs"
  ],
  "timeRange": {
    "end": "2026-09-16T01:00:00Z",
    "start": "2026-09-16T00:00:00Z"
  }
}
```

#### Sample Response
<a name="API_ListAnomalies_Example_1_Response"></a>

```
{
  "items": [
    {
      "anomalyId": "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
      "cloudProvider": "aws",
      "description": "The rate of payment authorization errors in the checkout-service logs rose well above its usual level.",
      "evidenceSamples": [
        {
          "endedAt": "2026-09-16T00:10:00Z",
          "measurement": {
            "currentValue": 142,
            "expectedValue": 4,
            "periodMinutes": 5,
            "quantity": "logEventCount",
            "statistic": "Sum",
            "unit": "Count"
          },
          "startedAt": "2026-09-16T00:05:00Z",
          "telemetrySamples": [
            {
              "message": "Payment authorization failed: upstream timeout"
            }
          ]
        }
      ],
      "firstSeenAt": "2026-09-16T00:05:00Z",
      "lastSeenAt": "2026-09-16T00:41:00Z",
      "occurrenceCount": 14,
      "service": "checkout-service",
      "severity": "high",
      "signalType": "logs",
      "sourceAccountId": "123456789012",
      "sourceRegion": "us-east-1",
      "title": "Payment authorization errors increased"
    }
  ],
  "nextToken": "eyJvZmZzZXQiOjI1fQ=="
}
```

### Retrieve anomalies by ID
<a name="API_ListAnomalies_Example_2"></a>

The following example retrieves two anomalies by their IDs, for example the anomalies an observation correlates. An ID that does not exist or that the caller cannot read is left out of the response. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListAnomalies_Example_2_Request"></a>

```
{
  "anomalyIds": [
    "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
    "7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b"
  ]
}
```

#### Sample Response
<a name="API_ListAnomalies_Example_2_Response"></a>

```
{
  "items": [
    {
      "anomalyId": "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
      "firstSeenAt": "2026-09-16T00:05:00Z",
      "lastSeenAt": "2026-09-16T00:41:00Z",
      "service": "checkout-service",
      "severity": "high",
      "signalType": "logs"
    },
    {
      "anomalyId": "7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b",
      "firstSeenAt": "2026-09-16T00:03:00Z",
      "lastSeenAt": "2026-09-16T00:39:00Z",
      "service": "payments-service",
      "severity": "medium",
      "signalType": "metrics"
    }
  ]
}
```

### Read what accounted for a trace anomaly
<a name="API_ListAnomalies_Example_3"></a>

The following example lists trace anomalies for a service. Each occurrence states what it measured and what accounted for the anomalous excess. The error rate carries no statistic because nothing aggregated it in CloudWatch's sense — it is a ratio the detector derived from counts. The shares have different bases and must not be summed across dimensions: a tool share is a share of the anomalous excess, while an error-class share is a share of the total failures. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListAnomalies_Example_3_Request"></a>

```
{
  "maxResults": 25,
  "services": [
    "payments-service"
  ],
  "signalTypes": [
    "traces"
  ],
  "timeRange": {
    "end": "2026-09-16T01:00:00Z",
    "start": "2026-09-16T00:00:00Z"
  }
}
```

#### Sample Response
<a name="API_ListAnomalies_Example_3_Response"></a>

```
{
  "items": [
    {
      "anomalyId": "9d4f2b6a8c0e1f3a5b7d9f1c3e5a7b9d0f2c4e6a8b0d2f4c6e8a0b2d4f6c8e0a",
      "description": "The error rate of the Authorize operation rose well above its usual level, concentrated in one tool.",
      "evidenceSamples": [
        {
          "detector": "sequential",
          "endedAt": "2026-09-16T00:47:00Z",
          "measurement": {
            "currentValue": 0.42,
            "expectedValue": 0.01,
            "periodMinutes": 5,
            "quantity": "errorRate",
            "sampleCount": 200,
            "threshold": 0.25,
            "unit": "Ratio"
          },
          "omittedContributors": 2,
          "sampledFraction": 0.05,
          "signalDetails": {
            "trace": {
              "alarmedTools": [
                "chargeCard",
                "lookupPolicy"
              ],
              "alarmedToolsOmitted": 1,
              "errorCount": 84
            }
          },
          "source": "span_metrics_xray",
          "startedAt": "2026-09-16T00:42:00Z",
          "topContributors": [
            {
              "dimension": "tool",
              "name": "chargeCard",
              "share": 0.68
            },
            {
              "dimension": "errorClass",
              "name": "PaymentTimeoutException",
              "share": 0.42
            }
          ]
        }
      ],
      "firstSeenAt": "2026-09-16T00:12:00Z",
      "lastSeenAt": "2026-09-16T00:47:00Z",
      "occurrenceCount": 8,
      "service": "payments-service",
      "severity": "high",
      "signalType": "traces",
      "title": "Authorize: error rate increased"
    }
  ]
}
```

### Read a metric anomaly, including one that measures no figure
<a name="API_ListAnomalies_Example_4"></a>

The following example lists metric anomalies. The first states the figure it compared, in the unit CloudWatch published the metric as; a metric occurrence carries no quantity, because the anomaly already names the metric. The second is a presence anomaly: it measures nothing, so it carries no measurement at all, and what it found is in signalDetails instead. Both still state the window their findings cover. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListAnomalies_Example_4_Request"></a>

```
{
  "maxResults": 25,
  "signalTypes": [
    "metrics"
  ],
  "timeRange": {
    "end": "2026-09-16T01:00:00Z",
    "start": "2026-09-16T00:00:00Z"
  }
}
```

#### Sample Response
<a name="API_ListAnomalies_Example_4_Response"></a>

```
{
  "items": [
    {
      "anomalyId": "2c8e0a4f6b8d1e3a5c7f9b1d3e5a7c9f0b2d4e6a8c0f2b4d6e8a0c2f4b6d8e0a",
      "evidenceSamples": [
        {
          "detector": "mas_conformal_ks",
          "endedAt": "2026-09-16T00:31:00Z",
          "measurement": {
            "baselineIsNew": true,
            "currentValue": 1.44,
            "expectedLower": 1.45,
            "expectedUpper": 1.46,
            "periodMinutes": 5,
            "statistic": "Average",
            "transform": "stddev_30m",
            "unit": "Percent"
          },
          "startedAt": "2026-09-16T00:26:00Z"
        }
      ],
      "firstSeenAt": "2026-09-16T00:09:00Z",
      "lastSeenAt": "2026-09-16T00:31:00Z",
      "occurrenceCount": 5,
      "service": "checkout-service",
      "severity": "medium",
      "signalType": "metrics",
      "title": "AllocatorFragmentationRatio moved outside its expected range"
    },
    {
      "anomalyId": "4a6c8e0b2d4f6a8c0e2b4d6f8a0c2e4b6d8f0a2c4e6b8d0f2a4c6e8b0d2f4a6c",
      "evidenceSamples": [
        {
          "detector": "presence",
          "endedAt": "2026-09-16T00:24:00Z",
          "signalDetails": {
            "metric": {
              "signalLoss": {
                "lastReportedAt": "2026-09-16T00:17:00Z",
                "lastValue": 5021,
                "missingMinutes": 7
              }
            }
          },
          "startedAt": "2026-09-16T00:23:00Z"
        }
      ],
      "firstSeenAt": "2026-09-16T00:24:00Z",
      "lastSeenAt": "2026-09-16T00:24:00Z",
      "occurrenceCount": 1,
      "service": "payments-service",
      "severity": "high",
      "signalType": "metrics",
      "title": "SystemErrors stopped reporting"
    }
  ]
}
```

## See Also
<a name="API_ListAnomalies_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListAnomalies)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListAnomalies)
