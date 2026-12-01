---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ObservationFilters.html
---

# ObservationFilters

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Filters for listing observations.

## Contents
<a name="API_ObservationFilters_Contents"></a>

 ** services **   <a name="cloudwatchomni-Type-ObservationFilters-services"></a>
Match observations affecting any of these services.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** severity **   <a name="cloudwatchomni-Type-ObservationFilters-severity"></a>
Match observations at any of these severities.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 3 items.
Valid Values: `LOW | MEDIUM | HIGH`
Required: No

 ** status **   <a name="cloudwatchomni-Type-ObservationFilters-status"></a>
Match observations in any of these statuses.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 2 items.
Valid Values: `ACTIVE | INACTIVE`
Required: No

 ** timeRange **   <a name="cloudwatchomni-Type-ObservationFilters-timeRange"></a>
Match observations whose lifetime overlaps this range — those created at or before end and last updated at or after start.
Type: [IntelligenceTimeRange](API_IntelligenceTimeRange.md) object
Required: No

## See Also
<a name="API_ObservationFilters_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ObservationFilters)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ObservationFilters)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ObservationFilters)
