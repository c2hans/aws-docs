---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentCaseSummary.html
---

# ExperimentCaseSummary

Case counts and rates for a run.

Rates use casesTotal as the denominator once the run is COMPLETED, and casesDone while it is RUNNING or STOPPING or when it is DID\_NOT\_FINISH. A rate is absent when its denominator is 0.

## Contents
<a name="API_ExperimentCaseSummary_Contents"></a>

 ** casesDone **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-casesDone"></a>
The number of cases that have reached a final status.
Type: Integer
Required: No

 ** casesReported **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-casesReported"></a>
The number of cases reported so far.
Type: Integer
Required: No

 ** casesTotal **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-casesTotal"></a>
The total number of cases in the run.
Type: Integer
Required: No

 ** completed **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-completed"></a>
The number of cases with status COMPLETED.
Type: Integer
Required: No

 ** failed **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-failed"></a>
The number of cases with status FAILED.
Type: Integer
Required: No

 ** notRun **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-notRun"></a>
The number of cases with status NOT\_RUN, including cases that were never reported.
Type: Integer
Required: No

 ** notScored **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-notScored"></a>
The number of cases with status NOT\_SCORED.
Type: Integer
Required: No

 ** notScoredRate **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-notScoredRate"></a>
The share of cases with no score, from 0 to 1.
Type: Double
Required: No

 ** passed **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-passed"></a>
The number of cases with status PASSED.
Type: Integer
Required: No

 ** passRate **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-passRate"></a>
The share of cases that passed, from 0 to 1. Present only for runs with a rule.
Type: Double
Required: No

 ** targetError **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-targetError"></a>
The number of cases with status TARGET\_ERROR.
Type: Integer
Required: No

 ** timedOut **   <a name="cloudwatchomni-Type-ExperimentCaseSummary-timedOut"></a>
The number of cases with status TIMED\_OUT.
Type: Integer
Required: No

## See Also
<a name="API_ExperimentCaseSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentCaseSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentCaseSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentCaseSummary)
