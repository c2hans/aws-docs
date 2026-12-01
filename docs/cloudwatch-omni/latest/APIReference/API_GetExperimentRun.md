---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetExperimentRun.html
---

# GetExperimentRun

Retrieves the details of a run.

The response includes the run's status, progress, case summary, evaluator metrics and, when it has a rule, its verdict and the checks behind it. For a hosted run, it also includes the batch evaluation's progress.

## Request Parameters
<a name="API_GetExperimentRun_RequestParameters"></a>

 ** experimentId **
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** runId **
The ID of the run to retrieve.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Response Elements
<a name="API_GetExperimentRun_ResponseElements"></a>

The following element is returned by the service.

 ** run **
The details of the run in its current state.
Type: [ExperimentRunDetails](API_ExperimentRunDetails.md) object

## Errors
<a name="API_GetExperimentRun_Errors"></a>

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
<a name="API_GetExperimentRun_Examples"></a>

### Get a completed hosted run
<a name="API_GetExperimentRun_Example_1"></a>

The following example returns a hosted run that has completed and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_GetExperimentRun_Example_1_Request"></a>

```
{
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T"
}
```

#### Sample Response
<a name="API_GetExperimentRun_Example_1_Response"></a>

```
{
  "run": {
    "caseRecordsWritten": 120,
    "checks": [
      {
        "bound": {
          "min": 0.9
        },
        "decisive": false,
        "metric": {
          "passRate": {}
        },
        "observed": 0.95,
        "passed": true
      },
      {
        "bound": {
          "max": 0.05
        },
        "decisive": false,
        "metric": {
          "notScoredRate": {}
        },
        "observed": 0.0,
        "passed": true
      }
    ],
    "completedAt": "2026-11-10T14:41:05Z",
    "createdAt": "2026-11-10T14:22:31Z",
    "dataset": {
      "caseCount": 120,
      "contentHash": "sha256:3b7e9f2a1c4d6e8f0a2b4c6d8e0f1a3b5c7d9e1f3a5b7c9d1e3f5a7b9c1d3e5f",
      "id": "support-faq-dataset",
      "source": "AGENTCORE",
      "version": "3"
    },
    "description": "Release candidate with the v3 support prompt",
    "evaluators": [
      {
        "evaluatorId": "Builtin.Helpfulness",
        "ratingScale": "NUMERIC"
      }
    ],
    "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
    "metadata": {
      "modelId": "anthropic.claude-sonnet",
      "promptVersion": "v3"
    },
    "metrics": [
      {
        "average": 0.84,
        "evaluatorId": "Builtin.Helpfulness",
        "max": 1.0,
        "min": 0.41,
        "passedCount": 114,
        "scoredCount": 120
      }
    ],
    "producerPrincipal": "arn:aws:iam::123456789012:role/ReleaseAutomation",
    "role": "TARGET",
    "rule": {
      "caseCriteria": [
        {
          "evaluator": {
            "evaluatorId": "Builtin.Helpfulness",
            "threshold": {
              "minScore": 0.7
            }
          }
        }
      ],
      "contentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9",
      "gates": [
        {
          "bound": {
            "min": 0.9
          },
          "metric": {
            "passRate": {}
          }
        }
      ],
      "name": "release-gate",
      "source": "INLINE"
    },
    "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T",
    "source": "HOSTED",
    "startedAt": "2026-11-10T14:22:34Z",
    "status": "COMPLETED",
    "summary": {
      "casesDone": 120,
      "casesReported": 120,
      "casesTotal": 120,
      "completed": 0,
      "failed": 6,
      "notRun": 0,
      "notScored": 0,
      "notScoredRate": 0.0,
      "passRate": 0.95,
      "passed": 114,
      "targetError": 0,
      "timedOut": 0
    },
    "target": {
      "agentCoreRuntime": {
        "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
        "version": "7"
      }
    },
    "updatedAt": "2026-11-10T14:41:05Z",
    "verdict": "PASSED",
    "verdictReason": "pass rate 95% (required 90%)",
    "verdictReasonCode": "PASSED"
  }
}
```

## See Also
<a name="API_GetExperimentRun_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/GetExperimentRun)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GetExperimentRun)
