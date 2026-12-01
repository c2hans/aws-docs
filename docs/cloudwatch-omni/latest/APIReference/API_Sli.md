---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_Sli.html
---

# Sli

What an SLO measures. Exactly one member is set.

## Contents
<a name="API_Sli_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** events **   <a name="cloudwatchomni-Type-Sli-events"></a>
Request-based: the share of events that were good, out of all events.
Type: [SliEvents](API_SliEvents.md) object
Required: No

 ** periods **   <a name="cloudwatchomni-Type-Sli-periods"></a>
Time-slice: the share of periods that were good.
Type: [SliPeriods](API_SliPeriods.md) object
Required: No

## See Also
<a name="API_Sli_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/Sli)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/Sli)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/Sli)
