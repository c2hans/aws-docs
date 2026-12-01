---
source_url: https://docs.aws.amazon.com/dlm/latest/APIReference/API_CopyInterval.html
---

# CopyInterval

 **[MultiAvailabilityZone policies only]** Specifies the interval at which the policy copies snapshots to the destination Regions.

## Contents
<a name="API_CopyInterval_Contents"></a>

 ** Interval **   <a name="dlm-Type-CopyInterval-Interval"></a>
The interval between copies, in the unit that you specify for `IntervalUnit`.
Type: Integer
Valid Range: Minimum value of 1.
Required: Yes

 ** IntervalUnit **   <a name="dlm-Type-CopyInterval-IntervalUnit"></a>
The unit of time for the copy interval.
+  `HOURS`; The interval is specified in hours.
+  `DAYS`; The interval is specified in days.
Type: String
Valid Values: `HOURS | DAYS`
Required: Yes

## See Also
<a name="API_CopyInterval_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dlm-2018-01-12/CopyInterval)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dlm-2018-01-12/CopyInterval)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dlm-2018-01-12/CopyInterval)
