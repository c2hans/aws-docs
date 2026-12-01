---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentRunSummary.html
---

# ExperimentRunSummary

Summary of a run, as returned by ListExperimentRuns. Call GetExperimentRun for the full run.

## Contents
<a name="API_ExperimentRunSummary_Contents"></a>

 ** createdAt **   <a name="cloudwatchomni-Type-ExperimentRunSummary-createdAt"></a>
The time when the run was created.
Type: Timestamp
Required: Yes

 ** role **   <a name="cloudwatchomni-Type-ExperimentRunSummary-role"></a>
The role of the run: TARGET, or CONTROL for a live control run.
Type: String
Valid Values: `TARGET | CONTROL`
Required: Yes

 ** runId **   <a name="cloudwatchomni-Type-ExperimentRunSummary-runId"></a>
The ID of the run.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

 ** source **   <a name="cloudwatchomni-Type-ExperimentRunSummary-source"></a>
Whether the run is reported by the caller's code or hosted by the service.
Type: String
Valid Values: `REPORTED | HOSTED`
Required: Yes

 ** status **   <a name="cloudwatchomni-Type-ExperimentRunSummary-status"></a>
The status of the run.
Type: String
Valid Values: `RUNNING | STOPPING | COMPLETED | DID_NOT_FINISH`
Required: Yes

 ** casesTotal **   <a name="cloudwatchomni-Type-ExperimentRunSummary-casesTotal"></a>
The total number of cases in the run.
Type: Integer
Required: No

 ** completedAt **   <a name="cloudwatchomni-Type-ExperimentRunSummary-completedAt"></a>
The time when the run ended.
Type: Timestamp
Required: No

 ** controlPassRate **   <a name="cloudwatchomni-Type-ExperimentRunSummary-controlPassRate"></a>
The control's pass rate under this run's caseCriteria, set when the run ends.
Type: Double
Required: No

 ** controlRunId **   <a name="cloudwatchomni-Type-ExperimentRunSummary-controlRunId"></a>
The ID of the run this run is compared with.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** datasetId **   <a name="cloudwatchomni-Type-ExperimentRunSummary-datasetId"></a>
The ID of the run's dataset.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** datasetName **   <a name="cloudwatchomni-Type-ExperimentRunSummary-datasetName"></a>
The name of the run's dataset.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** datasetSource **   <a name="cloudwatchomni-Type-ExperimentRunSummary-datasetSource"></a>
The source of the run's dataset. FILE and OTHER datasets might have only a name, without an ID.
Type: String
Valid Values: `AGENTCORE | FILE | OTHER`
Required: No

 ** datasetVersion **   <a name="cloudwatchomni-Type-ExperimentRunSummary-datasetVersion"></a>
The version of the run's dataset.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** description **   <a name="cloudwatchomni-Type-ExperimentRunSummary-description"></a>
The description of the run.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** metadata **   <a name="cloudwatchomni-Type-ExperimentRunSummary-metadata"></a>
Key-value facts about what the run tested.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9_.:/-]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[^\p{C}]*`
Required: No

 ** passed **   <a name="cloudwatchomni-Type-ExperimentRunSummary-passed"></a>
The number of cases that passed.
Type: Integer
Required: No

 ** passRate **   <a name="cloudwatchomni-Type-ExperimentRunSummary-passRate"></a>
The share of the run's cases that passed, from 0 to 1. Runs with a rule only.
Type: Double
Required: No

 ** producerKind **   <a name="cloudwatchomni-Type-ExperimentRunSummary-producerKind"></a>
The kind of producer that reports the run. Reported runs only.
Type: String
Valid Values: `SDK | CUSTOM`
Required: No

 ** ruleContentHash **   <a name="cloudwatchomni-Type-ExperimentRunSummary-ruleContentHash"></a>
The contentHash of the run's rule. Runs with equal hashes have the same case criteria and gates.
Type: String
Pattern: `sha256:[0-9a-f]{64}`
Required: No

 ** ruleName **   <a name="cloudwatchomni-Type-ExperimentRunSummary-ruleName"></a>
The name of the run's rule.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** statusReason **   <a name="cloudwatchomni-Type-ExperimentRunSummary-statusReason"></a>
Why the run did not finish. Present when status is DID\_NOT\_FINISH.
Type: String
Valid Values: `STOPPED | RUNNER_FAILED | RESULTS_WRITE_DENIED | INTERNAL_ERROR | RESULTS_WRITE_FAILED`
Required: No

 ** targetVersion **   <a name="cloudwatchomni-Type-ExperimentRunSummary-targetVersion"></a>
The version of the run's target.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** traceStats **   <a name="cloudwatchomni-Type-ExperimentRunSummary-traceStats"></a>
The trace stats of the run. Absent on an experiment's latestRun.
Type: [RunTraceStats](API_RunTraceStats.md) object
Required: No

 ** verdict **   <a name="cloudwatchomni-Type-ExperimentRunSummary-verdict"></a>
The verdict of the run. Present only for runs with a rule, once the run has ended.
Type: String
Valid Values: `PASSED | FAILED | DID_NOT_FINISH`
Required: No

 ** verdictReason **   <a name="cloudwatchomni-Type-ExperimentRunSummary-verdictReason"></a>
A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)".
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** verdictReasonCode **   <a name="cloudwatchomni-Type-ExperimentRunSummary-verdictReasonCode"></a>
The reason for the run's verdict.
Type: String
Valid Values: `PASSED | NOT_SCORED_RATE_ABOVE_MAX | PASS_RATE_BELOW_MIN | AVERAGE_BELOW_MIN | AVERAGE_ABOVE_MAX | STOPPED | RUNNER_FAILED | RESULTS_WRITE_DENIED | INTERNAL_ERROR | BELOW_CONTROL | REGRESSED_CASES_ABOVE_MAX | FIXED_CASES_BELOW_MIN | UNPAIRED_CASE_RATE_ABOVE_MAX | SCORE_REGRESSED | CONTROL_DID_NOT_FINISH | RESULTS_WRITE_FAILED`
Required: No

## See Also
<a name="API_ExperimentRunSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentRunSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentRunSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentRunSummary)
