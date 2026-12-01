---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CaseTurn.html
---

# CaseTurn

One turn of a case: an input sent to the target and the target's response. Turns are ordered by their position in the list.

## Contents
<a name="API_CaseTurn_Contents"></a>

 ** input **   <a name="cloudwatchomni-Type-CaseTurn-input"></a>
The input sent to the target for the turn. Truncated above 16 KB (UTF-8) in the case record, and then listed in truncated.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 262144.
Required: No

 ** output **   <a name="cloudwatchomni-Type-CaseTurn-output"></a>
The target's response to the turn. Truncated above 16 KB (UTF-8) in the case record.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 262144.
Required: No

 ** traceId **   <a name="cloudwatchomni-Type-CaseTurn-traceId"></a>
The trace ID of the turn. Required on every turn of a COMPLETED case. A case that didn't complete may end in turns without a trace ID, such as turns that weren't run; every turn before them must have one.
Type: String
Pattern: `[0-9a-fA-F]{32}`
Required: No

 ** truncated **   <a name="cloudwatchomni-Type-CaseTurn-truncated"></a>
The fields that were truncated. List the fields shortened before sending; the service adds the fields it truncates.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 2 items.
Valid Values: `input | output`
Required: No

## See Also
<a name="API_CaseTurn_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CaseTurn)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CaseTurn)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CaseTurn)
