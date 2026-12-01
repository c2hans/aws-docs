---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_DatasetExperimentConfig.html
---

# DatasetExperimentConfig

Configuration for a DATASET experiment, whose runs test the target against a dataset's cases. Each run specifies the dataset it tests.

## Contents
<a name="API_DatasetExperimentConfig_Contents"></a>

 ** executionRoleArn **   <a name="cloudwatchomni-Type-DatasetExperimentConfig-executionRoleArn"></a>
The ARN of the IAM role that the service assumes to perform hosted runs and write run records.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:iam::[0-9]{12}:role/.+`
Required: Yes

 ** resultsLogGroup **   <a name="cloudwatchomni-Type-DatasetExperimentConfig-resultsLogGroup"></a>
The name of a Standard-class log group in the caller's account for run results. Each run writes to its own log stream in it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `[\.\-_/#A-Za-z0-9]+`
Required: Yes

 ** collectTraceStats **   <a name="cloudwatchomni-Type-DatasetExperimentConfig-collectTraceStats"></a>
Whether to collect statistics from the agent's spans after each run ends. When true, the service collects them for the run's cases (models, tools, calls, tokens, latency, and failures) and includes them on the run as traceStats. When absent or false, runs have no trace stats.
When true, the execution role needs telemetry query permissions, and the queries are billed to the caller's account. The service verifies the role's access when this is set: the call fails with TRACE\_STATS\_ACCESS\_DENIED if access is denied, with TRACE\_STATS\_CHECK\_FAILED if the check fails for another reason, and with TRACE\_STATS\_UNAVAILABLE where trace stats are not yet available.
Type: Boolean
Required: No

 ** traceLogGroups **   <a name="cloudwatchomni-Type-DatasetExperimentConfig-traceLogGroups"></a>
The log groups that contain the target's spans, if they are not in aws/spans. 1 to 10 log groups.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `[\.\-_/#A-Za-z0-9]+`
Required: No

## See Also
<a name="API_DatasetExperimentConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/DatasetExperimentConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/DatasetExperimentConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/DatasetExperimentConfig)
