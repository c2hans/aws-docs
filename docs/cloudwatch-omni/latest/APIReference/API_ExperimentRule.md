---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentRule.html
---

# ExperimentRule

The pass criteria for a run, set on StartExperimentRun or on the PutExperimentRunResults call that creates the run.

A case passes when every case criterion holds; the run passes when every gate holds.

## Contents
<a name="API_ExperimentRule_Contents"></a>

 ** gates **   <a name="cloudwatchomni-Type-ExperimentRule-gates"></a>
The run-level checks the run must meet to pass, from 1 to 20.
Type: Array of [RunGate](API_RunGate.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

 ** source **   <a name="cloudwatchomni-Type-ExperimentRule-source"></a>
The origin of the rule. Informational only; it does not change how the rule is applied.
Type: String
Valid Values: `FILE | INLINE`
Required: Yes

 ** caseCriteria **   <a name="cloudwatchomni-Type-ExperimentRule-caseCriteria"></a>
The conditions each case must meet to pass, up to 20. May be empty when the rule gates only on run-level metrics.
Type: Array of [CaseCriterion](API_CaseCriterion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** contentHash **   <a name="cloudwatchomni-Type-ExperimentRule-contentHash"></a>
A SHA-256 hash of the rule's caseCriteria and gates, in the form sha256:<64 hex digits>. Output only; ignored on input. Member order and explicit default values do not affect the hash; list order does.
Type: String
Pattern: `sha256:[0-9a-f]{64}`
Required: No

 ** name **   <a name="cloudwatchomni-Type-ExperimentRule-name"></a>
The name of the rule, from 1 to 256 characters.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_ExperimentRule_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentRule)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentRule)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentRule)
