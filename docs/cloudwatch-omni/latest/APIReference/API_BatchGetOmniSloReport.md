---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_BatchGetOmniSloReport.html
---

# BatchGetOmniSloReport

Returns the current measurements of up to 50 SLOs in one space: state, attainment, error budget consumed, burn rate over one recent window, and the estimated time the budget runs out.

GetOmniSlo and ListOmniSlos report the measurement taken when the state last changed; this operation reports it as of now. Each requested SLO appears exactly once, in reports or in errors. An SLO that does not exist in the space is a NOT\_FOUND entry in errors, not a failure of the call.

## Request Parameters
<a name="API_BatchGetOmniSloReport_RequestParameters"></a>

 ** burnRate **
The burn-rate window. Omitted means a 60-minute window.
Type: [SloReportBurnRateInput](API_SloReportBurnRateInput.md) object
Required: No

 ** sloIds **
The SLOs to report on: 1 to 50 identifiers, each at most once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

 ** spaceId **
The unique ID of the space that owns the SLOs.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

## Response Elements
<a name="API_BatchGetOmniSloReport_ResponseElements"></a>

The following elements are returned by the service.

 ** errors **
One entry for each requested SLO that could not be reported on.
Type: Array of [SloReportError](API_SloReportError.md) objects

 ** reports **
One report for each requested SLO that exists in the space.
Type: Array of [SloReport](API_SloReport.md) objects

## Errors
<a name="API_BatchGetOmniSloReport_Errors"></a>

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
<a name="API_BatchGetOmniSloReport_Examples"></a>

### Report on several SLOs
<a name="API_BatchGetOmniSloReport_Example_1"></a>

The following example reports on three SLOs with a 60-minute burn-rate window. Every report carries the same measuredAt. The first SLO is spending its error budget 2.4 times faster than the pace that would use it up over its 30-day window, and estimatedExhaustionTime is when the remaining budget runs out at that rate. The second is in the NODATA state, so its report has the state and measuredAt but no figures. The third does not exist in the space, so it appears in errors instead of failing the request. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_BatchGetOmniSloReport_Example_1_Request"></a>

```
{
  "burnRate": {
    "windowMinutes": 60
  },
  "sloIds": [
    "9f8e7d6c5b4a49382716051a2b3c4d5e",
    "5e4d3c2b1a0f49e8d7c6b5a4f3e2d1c0",
    "0123456789abcdef0123456789abcdef"
  ],
  "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
}
```

#### Sample Response
<a name="API_BatchGetOmniSloReport_Example_1_Response"></a>

```
{
  "errors": [
    {
      "errorCode": "NOT_FOUND",
      "message": "The SLO does not exist in this space.",
      "sloId": "0123456789abcdef0123456789abcdef"
    }
  ],
  "reports": [
    {
      "attainment": 99.922,
      "burnRate": {
        "estimatedExhaustionTime": "2026-11-19T04:00:00Z",
        "value": 2.4,
        "windowMinutes": 60
      },
      "errorBudgetConsumedRatio": 0.78,
      "measuredAt": "2026-11-16T10:00:00Z",
      "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
      "state": {
        "transitionedAt": "2026-11-15T21:04:00Z",
        "value": "WARNING"
      }
    },
    {
      "measuredAt": "2026-11-16T10:00:00Z",
      "sloId": "5e4d3c2b1a0f49e8d7c6b5a4f3e2d1c0",
      "state": {
        "noDataReason": "NO_SLI_DATA",
        "transitionedAt": "2026-11-16T00:12:00Z",
        "value": "NODATA"
      }
    }
  ]
}
```

## See Also
<a name="API_BatchGetOmniSloReport_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/BatchGetOmniSloReport)
