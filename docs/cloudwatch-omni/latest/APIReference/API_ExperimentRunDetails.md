---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentRunDetails.html
---

# ExperimentRunDetails

Detailed information about a run of an experiment.

## Contents
<a name="API_ExperimentRunDetails_Contents"></a>

 ** createdAt **   <a name="cloudwatchomni-Type-ExperimentRunDetails-createdAt"></a>
The time when the run was created.
Type: Timestamp
Required: Yes

 ** experimentId **   <a name="cloudwatchomni-Type-ExperimentRunDetails-experimentId"></a>
The ID of the experiment the run belongs to.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `exp-[0-9A-Z]{26}`
Required: Yes

 ** producerPrincipal **   <a name="cloudwatchomni-Type-ExperimentRunDetails-producerPrincipal"></a>
The IAM principal that started the run, without the session name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** role **   <a name="cloudwatchomni-Type-ExperimentRunDetails-role"></a>
The role of the run: TARGET, or CONTROL for a live control run.
Type: String
Valid Values: `TARGET | CONTROL`
Required: Yes

 ** runId **   <a name="cloudwatchomni-Type-ExperimentRunDetails-runId"></a>
The ID of the run.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

 ** source **   <a name="cloudwatchomni-Type-ExperimentRunDetails-source"></a>
Whether the run is reported by the caller's code or hosted by the service.
Type: String
Valid Values: `REPORTED | HOSTED`
Required: Yes

 ** status **   <a name="cloudwatchomni-Type-ExperimentRunDetails-status"></a>
The status of the run.
Type: String
Valid Values: `RUNNING | STOPPING | COMPLETED | DID_NOT_FINISH`
Required: Yes

 ** target **   <a name="cloudwatchomni-Type-ExperimentRunDetails-target"></a>
The version of the experiment's target that the run tested, as given when the run was started or created.
Type: [TargetConfig](API_TargetConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-ExperimentRunDetails-updatedAt"></a>
The time when the run was last updated.
Type: Timestamp
Required: Yes

 ** batchEvaluation **   <a name="cloudwatchomni-Type-ExperimentRunDetails-batchEvaluation"></a>
The progress of the hosted run's batch evaluation. Hosted runs only.
Type: [BatchEvaluationProgress](API_BatchEvaluationProgress.md) object
Required: No

 ** caseRecordsWritten **   <a name="cloudwatchomni-Type-ExperimentRunDetails-caseRecordsWritten"></a>
The number of case records written, across every attempt and revision.
Type: Integer
Required: No

 ** checks **   <a name="cloudwatchomni-Type-ExperimentRunDetails-checks"></a>
The result of checking each of the rule's gates.
Type: Array of [VerdictCheck](API_VerdictCheck.md) objects
Array Members: Minimum number of 0 items. Maximum number of 22 items.
Required: No

 ** completedAt **   <a name="cloudwatchomni-Type-ExperimentRunDetails-completedAt"></a>
The time when the run ended.
Type: Timestamp
Required: No

 ** control **   <a name="cloudwatchomni-Type-ExperimentRunDetails-control"></a>
What the run is compared against, as given.
Type: [ControlSource](API_ControlSource.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** controlRunId **   <a name="cloudwatchomni-Type-ExperimentRunDetails-controlRunId"></a>
The ID of the run this run is compared with, resolved when the run starts: either the live control run or the earlier run.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** dataset **   <a name="cloudwatchomni-Type-ExperimentRunDetails-dataset"></a>
The dataset the run tested.
Type: [ExperimentRunDataset](API_ExperimentRunDataset.md) object
Required: No

 ** description **   <a name="cloudwatchomni-Type-ExperimentRunDetails-description"></a>
The description of the run, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when none was given.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** evaluators **   <a name="cloudwatchomni-Type-ExperimentRunDetails-evaluators"></a>
The evaluators the run is scored with, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs.
Type: Array of [ExperimentEvaluator](API_ExperimentEvaluator.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: No

 ** metadata **   <a name="cloudwatchomni-Type-ExperimentRunDetails-metadata"></a>
Key-value facts about what the run tested, as given when the run was created.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9_.:/-]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[^\p{C}]*`
Required: No

 ** metrics **   <a name="cloudwatchomni-Type-ExperimentRunDetails-metrics"></a>
Statistics for each of the run's evaluators.
Type: Array of [EvaluatorMetric](API_EvaluatorMetric.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** producer **   <a name="cloudwatchomni-Type-ExperimentRunDetails-producer"></a>
The producer that reports the run. Reported runs only.
Type: [ExperimentProducer](API_ExperimentProducer.md) object
Required: No

 ** rule **   <a name="cloudwatchomni-Type-ExperimentRunDetails-rule"></a>
The rule the run is checked against, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when the run has no rule, in which case the run has no verdict.
Type: [ExperimentRule](API_ExperimentRule.md) object
Required: No

 ** startedAt **   <a name="cloudwatchomni-Type-ExperimentRunDetails-startedAt"></a>
The time when the run started. For reported runs, the declared run.startedAt, or createdAt if none was declared. For hosted runs, the time when the batch evaluation was created.
Type: Timestamp
Required: No

 ** statusDetail **   <a name="cloudwatchomni-Type-ExperimentRunDetails-statusDetail"></a>
Additional detail about the status: the StopExperimentRun detail, or for RUNNER\_FAILED, the AgentCore error details as one string of up to 1,000 characters.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** statusReason **   <a name="cloudwatchomni-Type-ExperimentRunDetails-statusReason"></a>
Why the run did not finish. Present when status is DID\_NOT\_FINISH.
Type: String
Valid Values: `STOPPED | RUNNER_FAILED | RESULTS_WRITE_DENIED | INTERNAL_ERROR | RESULTS_WRITE_FAILED`
Required: No

 ** summary **   <a name="cloudwatchomni-Type-ExperimentRunDetails-summary"></a>
Case counts and rates for the run. Updated live for reported runs; for hosted runs, filled in when the AgentCore batch evaluation finishes.
Type: [ExperimentCaseSummary](API_ExperimentCaseSummary.md) object
Required: No

 ** targetRunId **   <a name="cloudwatchomni-Type-ExperimentRunDetails-targetRunId"></a>
For a CONTROL run, the ID of the run it is the control for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** traceStats **   <a name="cloudwatchomni-Type-ExperimentRunDetails-traceStats"></a>
Statistics from the agent's spans for the run, read after the run ended. Present once collection has started, which happens for a run that ends while its experiment has collectTraceStats enabled. Absent otherwise, including while the run is open.
Type: [RunTraceStats](API_RunTraceStats.md) object
Required: No

 ** verdict **   <a name="cloudwatchomni-Type-ExperimentRunDetails-verdict"></a>
The verdict of the run. Present only for runs with a rule, once the run has ended.
Type: String
Valid Values: `PASSED | FAILED | DID_NOT_FINISH`
Required: No

 ** verdictReason **   <a name="cloudwatchomni-Type-ExperimentRunDetails-verdictReason"></a>
A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)".
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** verdictReasonCode **   <a name="cloudwatchomni-Type-ExperimentRunDetails-verdictReasonCode"></a>
The reason for the run's verdict.
Type: String
Valid Values: `PASSED | NOT_SCORED_RATE_ABOVE_MAX | PASS_RATE_BELOW_MIN | AVERAGE_BELOW_MIN | AVERAGE_ABOVE_MAX | STOPPED | RUNNER_FAILED | RESULTS_WRITE_DENIED | INTERNAL_ERROR | BELOW_CONTROL | REGRESSED_CASES_ABOVE_MAX | FIXED_CASES_BELOW_MIN | UNPAIRED_CASE_RATE_ABOVE_MAX | SCORE_REGRESSED | CONTROL_DID_NOT_FINISH | RESULTS_WRITE_FAILED`
Required: No

## See Also
<a name="API_ExperimentRunDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentRunDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentRunDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentRunDetails)
