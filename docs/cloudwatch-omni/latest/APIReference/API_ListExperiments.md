---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListExperiments.html
---

# ListExperiments

Lists the experiments in the caller's account.

Returns a summary for each experiment, newest first. Results can be filtered by experiment type, target service name, and creation time. An experiment is returned only when it matches every specified filter. Use GetExperiment to retrieve a single experiment's full detail. To find experiments by tag, use the Resource Groups Tagging API.

## Request Parameters
<a name="API_ListExperiments_RequestParameters"></a>

 ** createdAfter **
Returns only experiments created after this time.
Type: Timestamp
Required: No

 ** createdBefore **
Returns only experiments created before this time.
Type: Timestamp
Required: No

 ** experimentType **
Filter by experiment type.
Type: String
Valid Values: `DATASET`
Required: No

 ** maxResults **
The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
A token to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** targetServiceName **
Filter by target service name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## Response Elements
<a name="API_ListExperiments_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The list of experiment summaries on this page, newest first.
Type: Array of [ExperimentSummary](API_ExperimentSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** nextToken **
A token to retrieve the next page of results, or null if there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListExperiments_Errors"></a>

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
<a name="API_ListExperiments_Examples"></a>

### List DATASET experiments
<a name="API_ListExperiments_Example_1"></a>

The following example lists the DATASET experiments. One experiment matches, and there are no more pages. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListExperiments_Example_1_Request"></a>

```
{
  "experimentType": "DATASET",
  "maxResults": 10
}
```

#### Sample Response
<a name="API_ListExperiments_Example_1_Response"></a>

```
{
  "items": [
    {
      "baselineRunId": "ci-build-4790",
      "createdAt": "2026-11-10T14:22:31Z",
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
      "targetRunCount": 3
    }
  ]
}
```

## See Also
<a name="API_ListExperiments_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListExperiments)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListExperiments)
