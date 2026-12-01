---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TraceAttributeStats.html
---

# TraceAttributeStats

The values one span attribute took across the cases with spans.

## Contents
<a name="API_TraceAttributeStats_Contents"></a>

 ** distinct **   <a name="cloudwatchomni-Type-TraceAttributeStats-distinct"></a>
The number of distinct values across the cases.
Type: Integer
Valid Range: Minimum value of 0.
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-TraceAttributeStats-name"></a>
The span attribute these values are for.
Type: String
Valid Values: `MODEL | TOOL_NAME | SYSTEM_INSTRUCTIONS`
Required: Yes

 ** values **   <a name="cloudwatchomni-Type-TraceAttributeStats-values"></a>
The most common values, up to 10, ordered by number of cases (most first) and then by value.
Type: Array of [TraceAttributeValue](API_TraceAttributeValue.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: Yes

 ** valuesHash **   <a name="cloudwatchomni-Type-TraceAttributeStats-valuesHash"></a>
A SHA-256 hash of the sorted distinct values, one per line, in the form sha256:<64 hex digits>. Equal sets of values have equal hashes, even when values is truncated.
Type: String
Pattern: `sha256:[0-9a-f]{64}`
Required: Yes

 ** version **   <a name="cloudwatchomni-Type-TraceAttributeStats-version"></a>
The version of the attribute's definition. Two runs' stats are comparable only at equal versions.
Type: Integer
Valid Range: Minimum value of 1.
Required: Yes

## See Also
<a name="API_TraceAttributeStats_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TraceAttributeStats)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TraceAttributeStats)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TraceAttributeStats)
