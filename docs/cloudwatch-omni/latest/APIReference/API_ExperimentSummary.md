---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentSummary.html
---

# ExperimentSummary

Summary of an experiment, as returned by ListExperiments. Call GetExperiment for the full experiment.

## Contents
<a name="API_ExperimentSummary_Contents"></a>

 ** createdAt **   <a name="cloudwatchomni-Type-ExperimentSummary-createdAt"></a>
The time when the experiment was created.
Type: Timestamp
Required: Yes

 ** experimentArn **   <a name="cloudwatchomni-Type-ExperimentSummary-experimentArn"></a>
The ARN of the experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:.*`
Required: Yes

 ** experimentConfig **   <a name="cloudwatchomni-Type-ExperimentSummary-experimentConfig"></a>
The configuration for the experiment's type.
Type: [ExperimentConfig](API_ExperimentConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** experimentId **   <a name="cloudwatchomni-Type-ExperimentSummary-experimentId"></a>
The ID of the experiment.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** experimentType **   <a name="cloudwatchomni-Type-ExperimentSummary-experimentType"></a>
The type of the experiment.
Type: String
Valid Values: `DATASET`
Required: Yes

 ** runCount **   <a name="cloudwatchomni-Type-ExperimentSummary-runCount"></a>
The number of runs of the experiment, including live control runs.
Type: Integer
Required: Yes

 ** target **   <a name="cloudwatchomni-Type-ExperimentSummary-target"></a>
What the experiment tests.
Type: [ExperimentTarget](API_ExperimentTarget.md) object
Required: Yes

 ** targetRunCount **   <a name="cloudwatchomni-Type-ExperimentSummary-targetRunCount"></a>
The number of runs of the experiment, excluding live control runs, which share the number of their target run.
Type: Integer
Required: Yes

 ** baselineRunId **   <a name="cloudwatchomni-Type-ExperimentSummary-baselineRunId"></a>
The ID of the run chosen as the experiment's baseline with UpdateExperiment. Always a COMPLETED target run, never a live control run. Absent when no baseline is set; deleting that run clears it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** latestRun **   <a name="cloudwatchomni-Type-ExperimentSummary-latestRun"></a>
The most recently started run, including its verdict when it has a rule.
Type: [ExperimentRunSummary](API_ExperimentRunSummary.md) object
Required: No

 ** name **   <a name="cloudwatchomni-Type-ExperimentSummary-name"></a>
The name of the experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]*`
Required: No

## See Also
<a name="API_ExperimentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentSummary)
