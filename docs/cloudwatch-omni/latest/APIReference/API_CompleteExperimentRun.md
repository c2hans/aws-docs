---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CompleteExperimentRun.html
---

# CompleteExperimentRun

Completes a run that is reported from the caller's code.

Call this after reporting the run's cases with PutExperimentRunResults. The run's status becomes COMPLETED, and the service computes its summary and, when it has a rule, its verdict. Cases that were never reported count as not run. The run record is written to the run's log stream in the experiment's results log group.

After the run ends, PutExperimentRunResults calls for it fail with a ConflictException (RUN\_TERMINAL).

## Request Parameters
<a name="API_CompleteExperimentRun_RequestParameters"></a>

 ** experimentId **
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** runId **
The ID of the run to complete.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Response Elements
<a name="API_CompleteExperimentRun_ResponseElements"></a>

The following element is returned by the service.

 ** run **
The details of the completed run, with its summary, evaluator metrics, and its verdict when it has a rule.
Type: [ExperimentRunDetails](API_ExperimentRunDetails.md) object

## Errors
<a name="API_CompleteExperimentRun_Errors"></a>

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
<a name="API_CompleteExperimentRun_Examples"></a>

### Complete a reported run
<a name="API_CompleteExperimentRun_Example_1"></a>

The following example completes a run reported from the caller's code whose 50 cases were all reported. The run has a rule, so it gets a verdict. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CompleteExperimentRun_Example_1_Request"></a>

```
{
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "runId": "ci-build-4821"
}
```

#### Sample Response
<a name="API_CompleteExperimentRun_Example_1_Response"></a>

```
{
  "run": {
    "caseRecordsWritten": 50,
    "checks": [
      {
        "bound": {
          "min": 0.9
        },
        "decisive": false,
        "metric": {
          "passRate": {}
        },
        "observed": 0.94,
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
    "completedAt": "2026-11-10T15:18:37Z",
    "createdAt": "2026-11-10T15:02:10Z",
    "dataset": {
      "caseCount": 50,
      "name": "support-faq.jsonl",
      "source": "FILE"
    },
    "evaluators": [
      {
        "evaluatorId": "Builtin.Helpfulness",
        "ratingScale": "NUMERIC"
      }
    ],
    "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
    "metrics": [
      {
        "average": 0.86,
        "evaluatorId": "Builtin.Helpfulness",
        "max": 1.0,
        "min": 0.52,
        "passedCount": 47,
        "scoredCount": 50
      }
    ],
    "producer": {
      "externalId": "4821",
      "kind": "CUSTOM",
      "name": "release-eval-harness",
      "version": "1.4.0"
    },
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
      "source": "FILE"
    },
    "runId": "ci-build-4821",
    "source": "REPORTED",
    "startedAt": "2026-11-10T15:02:10Z",
    "status": "COMPLETED",
    "summary": {
      "casesDone": 50,
      "casesReported": 50,
      "casesTotal": 50,
      "completed": 0,
      "failed": 3,
      "notRun": 0,
      "notScored": 0,
      "notScoredRate": 0.0,
      "passRate": 0.94,
      "passed": 47,
      "targetError": 0,
      "timedOut": 0
    },
    "target": {
      "agentCoreRuntime": {
        "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
        "version": "7"
      }
    },
    "updatedAt": "2026-11-10T15:18:37Z",
    "verdict": "PASSED",
    "verdictReason": "pass rate 94% (required 90%)",
    "verdictReasonCode": "PASSED"
  }
}
```

## See Also
<a name="API_CompleteExperimentRun_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/CompleteExperimentRun)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CompleteExperimentRun)
