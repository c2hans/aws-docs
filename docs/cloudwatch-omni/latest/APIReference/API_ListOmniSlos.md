---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListOmniSlos.html
---

# ListOmniSlos

Lists the SLOs in a space, with their current state, optionally filtered and sorted, with pagination.

Each item reports the measurement taken when its state last changed.

## Request Parameters
<a name="API_ListOmniSlos_RequestParameters"></a>

 ** filterCriteria **
Filters that narrow which SLOs are returned. All members are optional; the names, namePrefix and ids filters are mutually exclusive.
Type: [SloFilterCriteria](API_SloFilterCriteria.md) object
Required: No

 ** maxResults **
The maximum number of SLOs to return per page. Defaults to 50.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
A token to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** sortBy **
The field to sort results by. Defaults to NAME.
Type: String
Valid Values: `NAME | STATE`
Required: No

 ** sortOrder **
The order in which to sort results.
Type: String
Valid Values: `ASC | DESC`
Required: No

 ** spaceId **
The unique ID of the space.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

## Response Elements
<a name="API_ListOmniSlos_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The SLO summaries on this page.
Type: Array of [OmniSloSummary](API_OmniSloSummary.md) objects

 ** nextToken **
A token to retrieve the next page of results, or absent if there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListOmniSlos_Errors"></a>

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
<a name="API_ListOmniSlos_Examples"></a>

### List the SLOs that need attention
<a name="API_ListOmniSlos_Example_1"></a>

The following example lists the SLOs in a space whose state is WARNING or CRITICAL, sorted by state with CRITICAL first, two to a page. The response holds a nextToken, so more SLOs match. Each item reports the measurement taken when its state last changed. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListOmniSlos_Example_1_Request"></a>

```
{
  "filterCriteria": {
    "stateValue": [
      "WARNING",
      "CRITICAL"
    ]
  },
  "maxResults": 2,
  "sortBy": "STATE",
  "sortOrder": "DESC",
  "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
}
```

#### Sample Response
<a name="API_ListOmniSlos_Example_1_Response"></a>

```
{
  "items": [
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
      "sloArn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-slo/7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
      "sloId": "7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
      "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
      "state": {
        "stateTransitionMeasurement": {
          "attainment": 99.89,
          "errorBudget": {
            "consumed": 11.0,
            "total": 10.001,
            "unit": "PERIODS"
          },
          "errorBudgetConsumedRatio": 1.1
        },
        "transitionedAt": "2026-11-16T03:41:00Z",
        "value": "CRITICAL"
      },
      "updatedAt": "2026-11-02T09:20:05Z"
    },
    {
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
  ],
  "nextToken": "eyJwYWdlIjoyLCJzb3J0IjoiU1RBVEUifQ=="
}
```

## See Also
<a name="API_ListOmniSlos_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListOmniSlos)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListOmniSlos)
