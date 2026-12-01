---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ControlSource.html
---

# ControlSource

What a run is compared against. Specify exactly one.

## Contents
<a name="API_ControlSource_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** latestPassed **   <a name="cloudwatchomni-Type-ControlSource-latestPassed"></a>
Uses the newest earlier run of this experiment with verdict PASSED that matches this run: the same dataset at the same dataset version (a run with no version matches only a run with no version), and the same set of evaluator IDs, in any order. Resolved when the run starts, with the endpointArn filter when given. Fails with CONTROL\_RUN\_NOT\_FOUND if there is none.
Type: [LatestPassedFilter](API_LatestPassedFilter.md) object
Required: No

 ** runId **   <a name="cloudwatchomni-Type-ControlSource-runId"></a>
The ID of an earlier run of this experiment. The run must be COMPLETED, must not be a CONTROL run, and must match this run: the same dataset at the same dataset version (a run with no version matches only a run with no version), and the same set of evaluator IDs, in any order. Fails with CONTROL\_RUN\_INVALID otherwise, naming what differs: the dataset version expected and found, or the evaluators the control is missing or has in extra.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]+`
Required: No

 ** target **   <a name="cloudwatchomni-Type-ControlSource-target"></a>
A version of the experiment's target to run alongside the run as a live control. Hosted runs only. Must be the same kind as the experiment's target (TARGET\_MISMATCH); not supported on reported runs (CONTROL\_TARGET\_UNSUPPORTED).
Type: [TargetConfig](API_TargetConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_ControlSource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ControlSource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ControlSource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ControlSource)
