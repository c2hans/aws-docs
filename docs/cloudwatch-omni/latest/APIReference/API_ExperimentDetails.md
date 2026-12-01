---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentDetails.html
---

# ExperimentDetails

Detailed information about an experiment.

## Contents
<a name="API_ExperimentDetails_Contents"></a>

 ** createdAt **   <a name="cloudwatchomni-Type-ExperimentDetails-createdAt"></a>
The time when the experiment was created.
Type: Timestamp
Required: Yes

 ** experimentArn **   <a name="cloudwatchomni-Type-ExperimentDetails-experimentArn"></a>
The ARN of the experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:.*`
Required: Yes

 ** experimentConfig **   <a name="cloudwatchomni-Type-ExperimentDetails-experimentConfig"></a>
The configuration for the experiment's type.
Type: [ExperimentConfig](API_ExperimentConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** experimentId **   <a name="cloudwatchomni-Type-ExperimentDetails-experimentId"></a>
The ID of the experiment.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** experimentType **   <a name="cloudwatchomni-Type-ExperimentDetails-experimentType"></a>
The type of the experiment.
Type: String
Valid Values: `DATASET`
Required: Yes

 ** runCount **   <a name="cloudwatchomni-Type-ExperimentDetails-runCount"></a>
The number of runs of the experiment, including live control runs.
Type: Integer
Required: Yes

 ** target **   <a name="cloudwatchomni-Type-ExperimentDetails-target"></a>
What the experiment tests.
Type: [ExperimentTarget](API_ExperimentTarget.md) object
Required: Yes

 ** targetRunCount **   <a name="cloudwatchomni-Type-ExperimentDetails-targetRunCount"></a>
The number of runs of the experiment, excluding live control runs, which share the number of their target run.
Type: Integer
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-ExperimentDetails-updatedAt"></a>
The time when the experiment was last updated.
Type: Timestamp
Required: Yes

 ** baselineRunId **   <a name="cloudwatchomni-Type-ExperimentDetails-baselineRunId"></a>
The ID of the run chosen as the experiment's baseline with UpdateExperiment. Always a COMPLETED target run, never a live control run. Absent when no baseline is set; deleting that run clears it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** description **   <a name="cloudwatchomni-Type-ExperimentDetails-description"></a>
The description of the experiment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** latestRun **   <a name="cloudwatchomni-Type-ExperimentDetails-latestRun"></a>
The most recently started run, including its verdict when it has a rule.
Type: [ExperimentRunSummary](API_ExperimentRunSummary.md) object
Required: No

 ** name **   <a name="cloudwatchomni-Type-ExperimentDetails-name"></a>
The name of the experiment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]*`
Required: No

## See Also
<a name="API_ExperimentDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentDetails)
