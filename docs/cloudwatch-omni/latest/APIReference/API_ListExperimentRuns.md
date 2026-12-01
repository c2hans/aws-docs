---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListExperimentRuns.html
---

# ListExperimentRuns

Lists the runs of an experiment.

Returns a summary for each run, newest first. Use GetExperimentRun to retrieve a single run's full details.

## Request Parameters
<a name="API_ListExperimentRuns_RequestParameters"></a>

 ** experimentId **
The ID of the experiment to list runs for.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** maxResults **
The maximum number of runs to return in one page, from 1 to 100. Defaults to 50.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
A token to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## Response Elements
<a name="API_ListExperimentRuns_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The summaries of the experiment's runs on this page, newest first.
Type: Array of [ExperimentRunSummary](API_ExperimentRunSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** nextToken **
A token to retrieve the next page of results, or null if there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListExperimentRuns_Errors"></a>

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
<a name="API_ListExperimentRuns_Examples"></a>

### List an experiment's runs
<a name="API_ListExperimentRuns_Example_1"></a>

The following example lists the runs of an experiment: a run reported from the caller's code and a hosted run, newest first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListExperimentRuns_Example_1_Request"></a>

```
{
  "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
  "maxResults": 10
}
```

#### Sample Response
<a name="API_ListExperimentRuns_Example_1_Response"></a>

```
{
  "items": [
    {
      "casesTotal": 50,
      "completedAt": "2026-11-10T15:18:37Z",
      "createdAt": "2026-11-10T15:02:10Z",
      "datasetName": "support-faq.jsonl",
      "datasetSource": "FILE",
      "passRate": 0.94,
      "passed": 47,
      "producerKind": "CUSTOM",
      "role": "TARGET",
      "ruleContentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9",
      "ruleName": "release-gate",
      "runId": "ci-build-4821",
      "source": "REPORTED",
      "status": "COMPLETED",
      "targetVersion": "7",
      "verdict": "PASSED",
      "verdictReason": "pass rate 94% (required 90%)",
      "verdictReasonCode": "PASSED"
    },
    {
      "casesTotal": 120,
      "completedAt": "2026-11-10T14:41:05Z",
      "createdAt": "2026-11-10T14:22:31Z",
      "datasetId": "support-faq-dataset",
      "datasetSource": "AGENTCORE",
      "datasetVersion": "3",
      "description": "Release candidate with the v3 support prompt",
      "metadata": {
        "modelId": "anthropic.claude-sonnet",
        "promptVersion": "v3"
      },
      "passRate": 0.95,
      "passed": 114,
      "role": "TARGET",
      "ruleContentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9",
      "ruleName": "release-gate",
      "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T",
      "source": "HOSTED",
      "status": "COMPLETED",
      "targetVersion": "7",
      "verdict": "PASSED",
      "verdictReason": "pass rate 95% (required 90%)",
      "verdictReasonCode": "PASSED"
    }
  ]
}
```

## See Also
<a name="API_ListExperimentRuns_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListExperimentRuns)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListExperimentRuns)
