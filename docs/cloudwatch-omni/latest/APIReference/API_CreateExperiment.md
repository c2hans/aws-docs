---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateExperiment.html
---

# CreateExperiment

Creates an experiment.

An experiment defines the target its runs are tested against and the configuration for its type; each run specifies the dataset it tests and the evaluators it is scored with. The name, description, and configuration can be changed later, but the target and type cannot.

Use GetExperiment to retrieve the experiment, ListExperiments to enumerate experiments, UpdateExperiment to modify it, and DeleteExperiment to remove it.

## Request Parameters
<a name="API_CreateExperiment_RequestParameters"></a>

 ** clientToken **
Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** description **
An optional description of the experiment. Up to 1,024 characters, with no control characters.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** experimentConfig **
The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class.
Type: [ExperimentConfig](API_ExperimentConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** experimentType **
The type of the experiment. Cannot be changed after the experiment is created.
Type: String
Valid Values: `DATASET`
Required: Yes

 ** name **
The name of the experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]*`
Required: No

 ** tags **
The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** target **
The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created.
Type: [ExperimentTarget](API_ExperimentTarget.md) object
Required: Yes

## Response Elements
<a name="API_CreateExperiment_ResponseElements"></a>

The following element is returned by the service.

 ** experiment **
The details of the created experiment.
Type: [ExperimentDetails](API_ExperimentDetails.md) object

## Errors
<a name="API_CreateExperiment_Errors"></a>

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
<a name="API_CreateExperiment_Examples"></a>

### Create a DATASET experiment for an AgentCore Runtime agent
<a name="API_CreateExperiment_Example_1"></a>

The following example creates a DATASET experiment that tests an AgentCore Runtime agent. Its runs write their records to the results log group using the execution role. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CreateExperiment_Example_1_Request"></a>

```
{
  "clientToken": "3f1b2c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d",
  "description": "Checks booking accuracy before each release.",
  "experimentConfig": {
    "dataset": {
      "executionRoleArn": "arn:aws:iam::123456789012:role/ExperimentExecutionRole",
      "resultsLogGroup": "/experiments/travel-agent/results"
    }
  },
  "experimentType": "DATASET",
  "name": "Travel agent regression suite",
  "tags": {
    "team": "travel"
  },
  "target": {
    "definition": {
      "agentCoreRuntime": {
        "runtimeArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5"
      }
    },
    "environment": "staging",
    "name": "Travel agent",
    "serviceName": "travel-agent"
  }
}
```

#### Sample Response
<a name="API_CreateExperiment_Example_1_Response"></a>

```
{
  "experiment": {
    "createdAt": "2026-11-10T14:22:31Z",
    "description": "Checks booking accuracy before each release.",
    "experimentArn": "arn:aws:cloudwatch:us-east-1:123456789012:experiment/exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
    "experimentConfig": {
      "dataset": {
        "executionRoleArn": "arn:aws:iam::123456789012:role/ExperimentExecutionRole",
        "resultsLogGroup": "/experiments/travel-agent/results"
      }
    },
    "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
    "experimentType": "DATASET",
    "name": "Travel agent regression suite",
    "runCount": 0,
    "target": {
      "definition": {
        "agentCoreRuntime": {
          "runtimeArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5"
        }
      },
      "environment": "staging",
      "name": "Travel agent",
      "serviceName": "travel-agent"
    },
    "targetRunCount": 0,
    "updatedAt": "2026-11-10T14:22:31Z"
  }
}
```

## See Also
<a name="API_CreateExperiment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/CreateExperiment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CreateExperiment)
