---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloCalendarWindow.html
---

# SloCalendarWindow

A calendar window that restarts at each week or month boundary.

## Contents
<a name="API_SloCalendarWindow_Contents"></a>

 ** unit **   <a name="cloudwatchomni-Type-SloCalendarWindow-unit"></a>
The calendar unit of the window.
Type: String
Valid Values: `WEEK | MONTH`
Required: Yes

 ** timeZone **   <a name="cloudwatchomni-Type-SloCalendarWindow-timeZone"></a>
The IANA time zone that defines the period boundaries, such as Europe/London. Defaults to UTC.
Type: String
Required: No

 ** weekStartDay **   <a name="cloudwatchomni-Type-SloCalendarWindow-weekStartDay"></a>
The day a week starts on. Allowed only when the unit is WEEK. Defaults to MONDAY.
Type: String
Valid Values: `MONDAY | TUESDAY | WEDNESDAY | THURSDAY | FRIDAY | SATURDAY | SUNDAY`
Required: No

## See Also
<a name="API_SloCalendarWindow_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloCalendarWindow)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloCalendarWindow)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloCalendarWindow)
