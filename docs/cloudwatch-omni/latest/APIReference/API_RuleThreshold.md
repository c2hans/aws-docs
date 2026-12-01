---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_RuleThreshold.html
---

# RuleThreshold

The pass threshold for an evaluator. Specify exactly one of minScore, for a numeric evaluator whose scoreDirection is HIGHER\_IS\_BETTER, maxScore, for a numeric evaluator whose scoreDirection is LOWER\_IS\_BETTER, or passLabels, for a categorical evaluator.

## Contents
<a name="API_RuleThreshold_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** maxScore **   <a name="cloudwatchomni-Type-RuleThreshold-maxScore"></a>
The maximum passing score, for a numeric evaluator whose scoreDirection is LOWER\_IS\_BETTER. A finite number from -1e9 to 1e9.
Type: Double
Required: No

 ** minScore **   <a name="cloudwatchomni-Type-RuleThreshold-minScore"></a>
The minimum passing score, for a numeric evaluator. A finite number from -1e9 to 1e9.
Type: Double
Required: No

 ** passLabels **   <a name="cloudwatchomni-Type-RuleThreshold-passLabels"></a>
The labels that pass, for a categorical evaluator. From 1 to 16 labels, each up to 256 characters.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 16 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_RuleThreshold_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/RuleThreshold)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/RuleThreshold)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/RuleThreshold)
