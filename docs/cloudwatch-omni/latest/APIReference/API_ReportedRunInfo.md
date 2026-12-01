---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ReportedRunInfo.html
---

# ReportedRunInfo

The definition of a reported run. Required on the PutExperimentRunResults call that creates the run; optional on later calls, where it must match (RUN\_DEFINITION\_MISMATCH).

## Contents
<a name="API_ReportedRunInfo_Contents"></a>

 ** dataset **   <a name="cloudwatchomni-Type-ReportedRunInfo-dataset"></a>
The dataset the run tested. Required on the creating call, with its identity and caseCount. Later calls must repeat it exactly or omit the run block (RUN\_DEFINITION\_MISMATCH).
Type: [ExperimentRunDataset](API_ExperimentRunDataset.md) object
Required: Yes

 ** producer **   <a name="cloudwatchomni-Type-ReportedRunInfo-producer"></a>
The tool or system that runs the cases and reports their results.
Type: [ExperimentProducer](API_ExperimentProducer.md) object
Required: Yes

 ** control **   <a name="cloudwatchomni-Type-ReportedRunInfo-control"></a>
An earlier run to compare this run with. Only runId or latestPassed is supported (CONTROL\_TARGET\_UNSUPPORTED for target). Required by rules that use vsControl bounds or paired metrics.
Type: [ControlSource](API_ControlSource.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** description **   <a name="cloudwatchomni-Type-ReportedRunInfo-description"></a>
A description of what the run is for, up to 1024 characters with no control characters. Later calls must repeat it exactly or omit the run block (RUN\_DEFINITION\_MISMATCH).
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\p{C}]*`
Required: No

 ** evaluators **   <a name="cloudwatchomni-Type-ReportedRunInfo-evaluators"></a>
The evaluators the run is scored with, from 1 to 20. Required on the creating call. The rule and every reported case can name only these evaluators. Later calls must repeat it exactly or omit the run block (RUN\_DEFINITION\_MISMATCH).
Type: Array of [ExperimentEvaluator](API_ExperimentEvaluator.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: No

 ** metadata **   <a name="cloudwatchomni-Type-ReportedRunInfo-metadata"></a>
Key-value facts about what the run tested, beyond the target and dataset versions.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9_.:/-]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[^\p{C}]*`
Required: No

 ** rule **   <a name="cloudwatchomni-Type-ReportedRunInfo-rule"></a>
The rule to check the run against. Optional; with a rule, the run gets a verdict when it completes.
Type: [ExperimentRule](API_ExperimentRule.md) object
Required: No

 ** startedAt **   <a name="cloudwatchomni-Type-ReportedRunInfo-startedAt"></a>
The time when the producer started the run, if it began before the first PutExperimentRunResults call.
Type: Timestamp
Required: No

 ** target **   <a name="cloudwatchomni-Type-ReportedRunInfo-target"></a>
The version of the experiment's target that the run tested. Must be the same kind as the experiment's target.
Type: [TargetConfig](API_TargetConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_ReportedRunInfo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ReportedRunInfo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ReportedRunInfo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ReportedRunInfo)
