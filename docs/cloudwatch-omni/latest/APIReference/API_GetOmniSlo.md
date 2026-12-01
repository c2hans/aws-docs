---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetOmniSlo.html
---

# GetOmniSlo

Retrieves a single service level objective (SLO) by its identifier, including its definition and its current state.

The state reports the measurement taken when the state last changed, not a live figure. Use ListOmniSlos to enumerate the SLOs in a space.

## Request Parameters
<a name="API_GetOmniSlo_RequestParameters"></a>

 ** sloId **
The identifier of the SLO to retrieve.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

 ** spaceId **
The unique ID of the space that owns the SLO.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

## Response Elements
<a name="API_GetOmniSlo_ResponseElements"></a>

The following element is returned by the service.

 ** slo **
The full SLO entity, including its current state.
Type: [OmniSlo](API_OmniSlo.md) object

## Errors
<a name="API_GetOmniSlo_Errors"></a>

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

 ** ResourceNotFoundException **
The specified resource does not exist.
 ** errorCode **
The error code associated with the failure.
 ** resourceId **
The identifier of the resource that could not be found. Not always present.
 ** resourceType **
The type of the resource that could not be found. Not always present.
HTTP Status Code: 404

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
<a name="API_GetOmniSlo_Examples"></a>

### Retrieve an SLO
<a name="API_GetOmniSlo_Example_1"></a>

The following example retrieves a request-based SLO by its identifier. The state reports the measurement taken when the state last changed: 75.1 percent of the error budget, counted in events, had been consumed, which reached the warning ratio of 0.75, so the SLO entered the WARNING state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_GetOmniSlo_Example_1_Request"></a>

```
{
  "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
  "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
}
```

#### Sample Response
<a name="API_GetOmniSlo_Example_1_Response"></a>

```
{
  "slo": {
    "accountId": "123456789012",
    "description": "99.9 percent of checkout API requests succeed over a rolling 30 days.",
    "name": "checkout-api-availability",
    "objective": {
      "target": 99.9,
      "timeWindow": {
        "rolling": {
          "days": 30
        }
      },
      "warningBudgetConsumedRatio": 0.75
    },
    "revision": 1,
    "serviceAttributes": {
      "cloudAccountId": "123456789012",
      "cloudProvider": "aws",
      "cloudRegion": "us-east-1",
      "deploymentEnvironmentName": "prod",
      "serviceName": "checkout-api",
      "serviceNamespace": "retail"
    },
    "sli": {
      "events": {
        "good": {
          "expression": "sum(increase({"http.server.request.duration_count", "service.name"="checkout-api", "http.response.status_code"!~"5.."}[$__interval]))",
          "language": "PROMQL"
        },
        "total": {
          "expression": "sum(increase({"http.server.request.duration_count", "service.name"="checkout-api"}[$__interval]))",
          "language": "PROMQL"
        }
      }
    },
    "sloArn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-slo/9f8e7d6c5b4a49382716051a2b3c4d5e",
    "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
    "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
    "state": {
      "stateTransitionMeasurement": {
        "attainment": 99.925,
        "errorBudget": {
          "consumed": 931.0,
          "total": 1240.0,
          "unit": "EVENTS"
        },
        "errorBudgetConsumedRatio": 0.751
      },
      "transitionedAt": "2026-11-15T21:04:00Z",
      "value": "WARNING"
    },
    "updatedAt": "2026-11-02T09:15:42Z"
  }
}
```

## See Also
<a name="API_GetOmniSlo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/GetOmniSlo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GetOmniSlo)
