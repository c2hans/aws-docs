---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SliEvents.html
---

# SliEvents

A request-based SLI. Provide total and exactly one of bad or good. When good is provided, bad is derived as total minus good. Each query must aggregate to a single series and count events over whatever range it is given, because the service chooses the range it substitutes for the interval placeholder.

## Contents
<a name="API_SliEvents_Contents"></a>

 ** total **   <a name="cloudwatchomni-Type-SliEvents-total"></a>
Query counting all events over the given range.
Type: [AlertRuleQuery](API_AlertRuleQuery.md) object
Required: Yes

 ** bad **   <a name="cloudwatchomni-Type-SliEvents-bad"></a>
Query counting bad events over the given range.
Type: [AlertRuleQuery](API_AlertRuleQuery.md) object
Required: No

 ** good **   <a name="cloudwatchomni-Type-SliEvents-good"></a>
Query counting good events over the given range.
Type: [AlertRuleQuery](API_AlertRuleQuery.md) object
Required: No

## See Also
<a name="API_SliEvents_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SliEvents)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SliEvents)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SliEvents)
