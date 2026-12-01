---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_PutExperimentRunResults.html
---

# PutExperimentRunResults

Reports a batch of scored cases for a run.

Applies to runs reported from the caller's code (REPORTED runs). Each call reports up to 25 cases. The first call with a new runId creates the run and must include the run block. Repeat the call to report more cases, then call CompleteExperimentRun to end the run. Fails with a ConflictException (RUN\_TERMINAL) for a run that has ended, and (RUN\_ID\_DELETED) for the runId of a deleted run.

The batch is atomic: an invalid item fails the whole request with a ValidationException that names the item and field (for example, results[3].caseId), and nothing is written. A request is at most 1 MB, and each results item at most 256 KB as canonical JSON. A larger item fails with a ValidationException, and a larger request is rejected before it reaches the API.

## Request Parameters
<a name="API_PutExperimentRunResults_RequestParameters"></a>

 ** clientToken **
Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** experimentId **
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** results **
The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON.
Type: Array of [ExperimentCaseResult](API_ExperimentCaseResult.md) objects
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Required: Yes

 ** run **
The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present.
Type: [ReportedRunInfo](API_ReportedRunInfo.md) object
Required: No

 ** runId **
The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Response Elements
<a name="API_PutExperimentRunResults_ResponseElements"></a>

The following elements are returned by the service.

 ** caseWrites **
One entry for each reported case, with the status the service derived from its scores and the run's rule.
Type: Array of [CaseWriteResult](API_CaseWriteResult.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

 ** experimentId **
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`

 ** runCreated **
Whether this call created the run.
Type: Boolean

 ** runId **
The ID of the run the cases were reported for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`

## Errors
<a name="API_PutExperimentRunResults_Errors"></a>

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
<a name="API_PutExperimentRunResults_Examples"></a>

### Create a reported run and report its first cases
<a name="API_PutExperimentRunResults_Example_1"></a>

The following example creates a run reported from the caller's code and reports two cases: one the agent answered, and one where the agent could not be invoked. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_PutExperimentRunResults_Example_1_Request"></a>

```
{
  "clientToken": "ci-build-4821-batch-1",
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "results": [
    {
      "caseId": "faq-001",
      "evaluators": [
        {
          "evaluatorId": "Builtin.Helpfulness",
          "score": 0.86
        }
      ],
      "executionStatus": "COMPLETED",
      "sessionId": "ci-build-4821-faq-001",
      "turns": [
        {
          "input": "How do I reset my password?",
          "output": "Choose Forgot password on the sign-in page and follow the link that we email you.",
          "traceId": "6f1c2a9e4b7d3f08a5c1e9b2d4f6a8c0"
        }
      ]
    },
    {
      "caseId": "faq-002",
      "executionStatus": "TARGET_ERROR",
      "statusReason": "TARGET_INVOKE_ERROR",
      "turns": [
        {
          "input": "Can I change the email on my account?"
        }
      ]
    }
  ],
  "run": {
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
    "metadata": {
      "gitCommit": "4f9c2e1"
    },
    "producer": {
      "externalId": "4821",
      "kind": "CUSTOM",
      "name": "release-eval-harness",
      "version": "1.4.0"
    },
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
    "startedAt": "2026-11-10T15:01:58Z",
    "target": {
      "agentCoreRuntime": {
        "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
        "version": "7"
      }
    }
  },
  "runId": "ci-build-4821"
}
```

#### Sample Response
<a name="API_PutExperimentRunResults_Example_1_Response"></a>

```
{
  "caseWrites": [
    {
      "caseId": "faq-001",
      "status": "PASSED"
    },
    {
      "caseId": "faq-002",
      "status": "TARGET_ERROR",
      "statusReason": "TARGET_INVOKE_ERROR"
    }
  ],
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "runCreated": true,
  "runId": "ci-build-4821"
}
```

## See Also
<a name="API_PutExperimentRunResults_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/PutExperimentRunResults)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/PutExperimentRunResults)
