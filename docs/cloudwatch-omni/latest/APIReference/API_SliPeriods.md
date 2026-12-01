---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SliPeriods.html
---

# SliPeriods

A time-slice SLI. The query produces one value per period, and each period is judged good or bad against a threshold. Provide exactly one of good or bad. A period whose query returns no data is held for up to an hour in case its data arrives late. If it is still empty after that, it counts as good and is added to the total. Periods that are never evaluated, because evaluation stopped for longer than the catch-up limit, count as neither good nor bad.

## Contents
<a name="API_SliPeriods_Contents"></a>

 ** query **   <a name="cloudwatchomni-Type-SliPeriods-query"></a>
Query for the per-period value, such as a p99 latency or a success ratio, evaluated once per period over that period's data only.
Type: [AlertRuleQuery](API_AlertRuleQuery.md) object
Required: Yes

 ** bad **   <a name="cloudwatchomni-Type-SliPeriods-bad"></a>
A period is bad when its value meets this condition.
Type: [SliPeriodCondition](API_SliPeriodCondition.md) object
Required: No

 ** good **   <a name="cloudwatchomni-Type-SliPeriods-good"></a>
A period is good when its value meets this condition.
Type: [SliPeriodCondition](API_SliPeriodCondition.md) object
Required: No

 ** periodMinutes **   <a name="cloudwatchomni-Type-SliPeriods-periodMinutes"></a>
The length of each period in minutes, aligned to the clock: 1 or 5. Defaults to 1. The error budget is counted in periods.
Type: Integer
Required: No

## See Also
<a name="API_SliPeriods_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SliPeriods)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SliPeriods)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SliPeriods)
