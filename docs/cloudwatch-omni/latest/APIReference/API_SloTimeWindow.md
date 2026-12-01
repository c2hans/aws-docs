---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloTimeWindow.html
---

# SloTimeWindow

The window an SLO's objective is measured over. Exactly one member is set.

## Contents
<a name="API_SloTimeWindow_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** calendar **   <a name="cloudwatchomni-Type-SloTimeWindow-calendar"></a>
A calendar week or month. The totals restart at each boundary.
Type: [SloCalendarWindow](API_SloCalendarWindow.md) object
Required: No

 ** rolling **   <a name="cloudwatchomni-Type-SloTimeWindow-rolling"></a>
A window covering the most recent days, moving with every evaluation.
Type: [SloRollingWindow](API_SloRollingWindow.md) object
Required: No

## See Also
<a name="API_SloTimeWindow_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloTimeWindow)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloTimeWindow)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloTimeWindow)
