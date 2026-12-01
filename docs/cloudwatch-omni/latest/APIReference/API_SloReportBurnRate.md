---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloReportBurnRate.html
---

# SloReportBurnRate

The rate at which an SLO is spending its error budget over a recent window.

## Contents
<a name="API_SloReportBurnRate_Contents"></a>

 ** windowMinutes **   <a name="cloudwatchomni-Type-SloReportBurnRate-windowMinutes"></a>
The window actually used, in minutes: the requested window, shortened to the time the SLO's current SLI took effect when it reaches back before it.
Type: Integer
Required: Yes

 ** estimatedExhaustionTime **   <a name="cloudwatchomni-Type-SloReportBurnRate-estimatedExhaustionTime"></a>
When the error budget runs out if this burn rate continues. A projection, not a guarantee. Absent when the budget is used up or the rate does not exhaust it before the window ends.
Type: Timestamp
Required: No

 ** value **   <a name="cloudwatchomni-Type-SloReportBurnRate-value"></a>
The rate of budget spend over the window. 1 means on pace to use exactly the budget over the SLO's window. Absent when there was no traffic in it.
Type: Double
Required: No

## See Also
<a name="API_SloReportBurnRate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloReportBurnRate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloReportBurnRate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloReportBurnRate)
