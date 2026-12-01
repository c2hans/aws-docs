---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetExperiment.html
---

# GetExperiment

Retrieves the details of an experiment by ID.

The response includes the experiment's target, type, configuration, run count, latest run, and baseline run. To read the experiment's tags, call ListTagsForResource with its ARN. Use ListExperiments to enumerate experiments.

## Request Parameters
<a name="API_GetExperiment_RequestParameters"></a>

 ** experimentId **
The ID of the experiment.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

## Response Elements
<a name="API_GetExperiment_ResponseElements"></a>

The following element is returned by the service.

 ** experiment **
The details of the experiment, including its run count and latest run.
Type: [ExperimentDetails](API_ExperimentDetails.md) object

## Errors
<a name="API_GetExperiment_Errors"></a>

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
<a name="API_GetExperiment_Examples"></a>

### Get an experiment
<a name="API_GetExperiment_Example_1"></a>

The following example retrieves an experiment that has three runs. The latest run was reported from a CI build and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_GetExperiment_Example_1_Request"></a>

```
{
  "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC"
}
```

#### Sample Response
<a name="API_GetExperiment_Example_1_Response"></a>

```
{
  "experiment": {
    "baselineRunId": "ci-build-4790",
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
    "latestRun": {
      "casesTotal": 50,
      "completedAt": "2026-11-11T09:18:40Z",
      "createdAt": "2026-11-11T09:05:12Z",
      "datasetId": "travel-bookings-v2",
      "datasetSource": "AGENTCORE",
      "passed": 47,
      "producerKind": "SDK",
      "role": "TARGET",
      "ruleName": "release-gate",
      "runId": "ci-build-4821",
      "source": "REPORTED",
      "status": "COMPLETED",
      "targetVersion": "7",
      "verdict": "PASSED",
      "verdictReasonCode": "PASSED"
    },
    "name": "Travel agent regression suite",
    "runCount": 3,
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
    "targetRunCount": 3,
    "updatedAt": "2026-11-10T16:03:08Z"
  }
}
```

## See Also
<a name="API_GetExperiment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/GetExperiment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GetExperiment)
