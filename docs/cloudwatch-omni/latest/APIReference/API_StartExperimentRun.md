---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StartExperimentRun.html
---

# StartExperimentRun

Starts a hosted run of an experiment.

The service runs the dataset's cases against the given version of the experiment's target with an Amazon Bedrock AgentCore batch evaluation and scores them with the given evaluators. The run starts as RUNNING and ends as COMPLETED, or as DID\_NOT\_FINISH when it is stopped or fails. Use GetExperimentRun to check the run's progress.

When the run has a rule, it gets a verdict when it ends. A target control starts a second, live control run alongside this one.

## Request Parameters
<a name="API_StartExperimentRun_RequestParameters"></a>

 ** clientToken **
Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** control **
An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE\_CONTROL\_REQUIRED).
Type: [ControlSource](API_ControlSource.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** dataset **
The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD\_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash.
Type: [ExperimentRunDataset](API_ExperimentRunDataset.md) object
Required: Yes

 ** description **
An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** evaluators **
The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators.
Type: Array of [ExperimentEvaluator](API_ExperimentEvaluator.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

 ** experimentId **
The ID of the experiment to start the run in.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** metadata **
Additional details about what the run tested, beyond the target and dataset versions.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9_.:/-]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[^\p{C}]*`
Required: No

 ** rule **
An optional rule. When present, the run gets a verdict when it ends.
Type: [ExperimentRule](API_ExperimentRule.md) object
Required: No

 ** target **
The version of the experiment's target to run. Hosted runs support only agentCoreRuntime.
Type: [TargetConfig](API_TargetConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## Response Elements
<a name="API_StartExperimentRun_ResponseElements"></a>

The following element is returned by the service.

 ** run **
The details of the started run, including its service-generated runId.
Type: [ExperimentRunDetails](API_ExperimentRunDetails.md) object

## Errors
<a name="API_StartExperimentRun_Errors"></a>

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
<a name="API_StartExperimentRun_Examples"></a>

### Start a hosted run
<a name="API_StartExperimentRun_Example_1"></a>

The following example starts a hosted run of an experiment against version 3 of an AgentCore dataset, scored with one evaluator and gated on a 90% pass rate. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_StartExperimentRun_Example_1_Request"></a>

```
{
  "clientToken": "release-2026-11-10-hosted",
  "dataset": {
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
    "source": "INLINE"
  },
  "target": {
    "agentCoreRuntime": {
      "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production"
    }
  }
}
```

#### Sample Response
<a name="API_StartExperimentRun_Example_1_Response"></a>

```
{
  "run": {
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
    "status": "RUNNING",
    "target": {
      "agentCoreRuntime": {
        "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
        "version": "7"
      }
    },
    "updatedAt": "2026-11-10T14:22:31Z"
  }
}
```

## See Also
<a name="API_StartExperimentRun_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/StartExperimentRun)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/StartExperimentRun)
