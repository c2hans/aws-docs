---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloReport.html
---

# SloReport

The current measurements of one SLO. The figures are absent when the SLO is in the NODATA state, when nothing was counted in its window, or when its figures are not fresh; the state and measuredAt are always present.

## Contents
<a name="API_SloReport_Contents"></a>

 ** measuredAt **   <a name="cloudwatchomni-Type-SloReport-measuredAt"></a>
The time the report was computed. The same for every report in a response. The figures reflect readings published shortly before this time; a reading too old to use leaves the figures absent rather than reporting a stale value.
Type: Timestamp
Required: Yes

 ** sloId **   <a name="cloudwatchomni-Type-SloReport-sloId"></a>
The identifier of the SLO, as requested.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

 ** state **   <a name="cloudwatchomni-Type-SloReport-state"></a>
The current state of the SLO.
Type: [SloReportState](API_SloReportState.md) object
Required: Yes

 ** attainment **   <a name="cloudwatchomni-Type-SloReport-attainment"></a>
The percentage of good events or good periods over the SLO's own window, from 0 to 100.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

 ** burnRate **   <a name="cloudwatchomni-Type-SloReport-burnRate"></a>
The burn rate over the requested window.
Type: [SloReportBurnRate](API_SloReportBurnRate.md) object
Required: No

 ** errorBudgetConsumedRatio **   <a name="cloudwatchomni-Type-SloReport-errorBudgetConsumedRatio"></a>
The share of the error budget consumed over the window: 0 means untouched, 1 means used up, and above 1 means overspent.
Type: Double
Required: No

## See Also
<a name="API_SloReport_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloReport)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloReport)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloReport)
