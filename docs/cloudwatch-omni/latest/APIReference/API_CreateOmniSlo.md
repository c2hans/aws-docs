---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateOmniSlo.html
---

# CreateOmniSlo

Creates a service level objective (SLO) within a space.

The SLO measures a service against a reliability target over a time window.

## Request Parameters
<a name="API_CreateOmniSlo_RequestParameters"></a>

 ** clientToken **
Idempotency token for safe retries. Retrying with the same token returns the original SLO instead of creating a duplicate.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** description **
An optional description of the SLO.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\p{L}\p{N} _.,:/=+\-@%~()]*`
Required: No

 ** name **
The display name of the SLO. Not unique within a space; the sloId returned in the response identifies the SLO.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.@~()-]+`
Required: Yes

 ** objective **
The reliability target, the warning threshold and the window the target is measured over.
Type: [SloObjective](API_SloObjective.md) object
Required: Yes

 ** serviceAttributes **
The service the SLO is about. Descriptive only: it is not checked against the SLI and never used for authorization.
Type: [SloServiceAttributes](API_SloServiceAttributes.md) object
Required: Yes

 ** sli **
What the SLO measures.
Type: [Sli](API_Sli.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** spaceId **
The unique ID of the space to create the SLO in.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

 ** tags **
The tags to associate with the SLO.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

## Response Elements
<a name="API_CreateOmniSlo_ResponseElements"></a>

The following element is returned by the service.

 ** slo **
The SLO that was created, in the same shape GetOmniSlo returns. The state is absent, because a new SLO has not been evaluated yet.
Type: [OmniSlo](API_OmniSlo.md) object

## Errors
<a name="API_CreateOmniSlo_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** ConflictException **
The operation could not be completed because of a conflict with the current state of the resource.
 ** conflictType **
The type of conflict that caused the request to fail. Not always present.
 ** errorCode **
The error code associated with the conflict. Not always present.
 ** message **
A human-readable description of the conflict.
 ** resourceId **
The identifier of the resource that is in conflict. Not always present.
 ** resourceType **
The type of the resource that is in conflict. Not always present.
HTTP Status Code: 409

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

 ** ServiceQuotaExceededException **
A service quota was exceeded.
HTTP Status Code: 402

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
<a name="API_CreateOmniSlo_Examples"></a>

### Create a request-based SLO
<a name="API_CreateOmniSlo_Example_1"></a>

The following example creates an SLO that 99.9 percent of checkout API requests succeed over a rolling 30 days, and enters the WARNING state once 75 percent of the error budget is consumed. The good and total queries count events over the range the service substitutes for $\_\_interval. The client token makes a retry return this SLO instead of creating a second one. A new SLO has not been evaluated yet, so the response has no state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CreateOmniSlo_Example_1_Request"></a>

```
{
  "clientToken": "3f1c9a2e-7b4d-4e8a-9c6f-1d2e3f4a5b6c",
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
  "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
  "tags": {
    "team": "payments"
  }
}
```

#### Sample Response
<a name="API_CreateOmniSlo_Example_1_Response"></a>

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
    "updatedAt": "2026-11-02T09:15:42Z"
  }
}
```

### Create a time-slice SLO over a calendar week
<a name="API_CreateOmniSlo_Example_2"></a>

The following example creates an SLO that judges each 1-minute period good when its p99 latency is at most 300 milliseconds, with a target of 99.9 percent of periods in each calendar week, starting on Monday in the America/New\_York time zone. The error budget is counted in periods and restarts at each week boundary. No warning ratio is set, so the SLO is never in the WARNING state. A new SLO has not been evaluated yet, so the response has no state. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CreateOmniSlo_Example_2_Request"></a>

```
{
  "name": "checkout-api-latency-p99",
  "objective": {
    "target": 99.9,
    "timeWindow": {
      "calendar": {
        "timeZone": "America/New_York",
        "unit": "WEEK",
        "weekStartDay": "MONDAY"
      }
    }
  },
  "serviceAttributes": {
    "deploymentEnvironmentName": "prod",
    "serviceName": "checkout-api"
  },
  "sli": {
    "periods": {
      "good": {
        "comparator": "LTE",
        "threshold": 0.3
      },
      "periodMinutes": 1,
      "query": {
        "expression": "histogram_quantile(0.99, sum by (le) (rate({"http.server.request.duration_bucket", "service.name"="checkout-api"}[$__interval])))",
        "language": "PROMQL"
      }
    }
  },
  "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
}
```

#### Sample Response
<a name="API_CreateOmniSlo_Example_2_Response"></a>

```
{
  "slo": {
    "accountId": "123456789012",
    "name": "checkout-api-latency-p99",
    "objective": {
      "target": 99.9,
      "timeWindow": {
        "calendar": {
          "timeZone": "America/New_York",
          "unit": "WEEK",
          "weekStartDay": "MONDAY"
        }
      }
    },
    "revision": 1,
    "serviceAttributes": {
      "deploymentEnvironmentName": "prod",
      "serviceName": "checkout-api"
    },
    "sli": {
      "periods": {
        "good": {
          "comparator": "LTE",
          "threshold": 0.3
        },
        "periodMinutes": 1,
        "query": {
          "expression": "histogram_quantile(0.99, sum by (le) (rate({"http.server.request.duration_bucket", "service.name"="checkout-api"}[$__interval])))",
          "language": "PROMQL"
        }
      }
    },
    "sloArn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-slo/7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
    "sloId": "7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
    "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
    "updatedAt": "2026-11-02T09:20:05Z"
  }
}
```

## See Also
<a name="API_CreateOmniSlo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/CreateOmniSlo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CreateOmniSlo)
