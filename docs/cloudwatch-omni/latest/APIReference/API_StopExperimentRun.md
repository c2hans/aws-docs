---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StopExperimentRun.html
---

# StopExperimentRun

Stops a run.

Applies to runs reported from the caller's code and to hosted runs. The run ends as DID\_NOT\_FINISH with statusReason STOPPED; a hosted run is STOPPING until its batch evaluation has stopped. Stopping a run that is STOPPING or has ended returns its current state.

Fails with a ConflictException (RUN\_TERMINAL) while a CompleteExperimentRun call is finishing the run; retry CompleteExperimentRun instead.

## Request Parameters
<a name="API_StopExperimentRun_RequestParameters"></a>

 ** detail **
An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors".
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** experimentId **
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** runId **
The ID of the run to stop.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

## Response Elements
<a name="API_StopExperimentRun_ResponseElements"></a>

The following element is returned by the service.

 ** run **
The details of the run after the stop request.
Type: [ExperimentRunDetails](API_ExperimentRunDetails.md) object

## Errors
<a name="API_StopExperimentRun_Errors"></a>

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
<a name="API_StopExperimentRun_Examples"></a>

### Stop a reported run
<a name="API_StopExperimentRun_Example_1"></a>

The following example stops a run reported from the caller's code after the agent under test became unreachable. The run ends as DID\_NOT\_FINISH, and cases that were never reported count as not run. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_StopExperimentRun_Example_1_Request"></a>

```
{
  "detail": "agent unreachable after 5 consecutive errors",
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "runId": "ci-build-4821"
}
```

#### Sample Response
<a name="API_StopExperimentRun_Example_1_Response"></a>

```
{
  "run": {
    "caseRecordsWritten": 20,
    "completedAt": "2026-11-10T15:09:44Z",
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
    "producer": {
      "externalId": "4821",
      "kind": "CUSTOM",
      "name": "release-eval-harness",
      "version": "1.4.0"
    },
    "producerPrincipal": "arn:aws:iam::123456789012:role/ReleaseAutomation",
    "role": "TARGET",
    "runId": "ci-build-4821",
    "source": "REPORTED",
    "startedAt": "2026-11-10T15:02:10Z",
    "status": "DID_NOT_FINISH",
    "statusDetail": "agent unreachable after 5 consecutive errors",
    "statusReason": "STOPPED",
    "summary": {
      "casesDone": 20,
      "casesReported": 20,
      "casesTotal": 50,
      "completed": 20,
      "failed": 0,
      "notRun": 30,
      "notScored": 0,
      "notScoredRate": 0.0,
      "passed": 0,
      "targetError": 0,
      "timedOut": 0
    },
    "target": {
      "agentCoreRuntime": {
        "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
        "version": "7"
      }
    },
    "updatedAt": "2026-11-10T15:09:44Z"
  }
}
```

## See Also
<a name="API_StopExperimentRun_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/StopExperimentRun)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/StopExperimentRun)
