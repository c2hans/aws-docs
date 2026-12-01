---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_FreeTierOutcome.html
---

# FreeTierOutcome

The Free plan's modeled outcome. Absent when `plans` has no Free plan and no free trial is suggested, for example when the request's `planOptions.freeTierInclusion` is EXCLUDE, or is absent for ENTERPRISE with no `planOptions.pricingModelPreference`, or absent with a `pricingModelPreference` other than TIERED. One case is NOT\_INCLUDED instead of absent: a per-use model the service chose, with no `pricingModelPreference`, for a segment whose default considers a Free plan (`statusSource` SEGMENT\_DEFAULT). `planOptions.freeTierInclusion` INCLUDE never gives a per-use model: with no preference it limits the choice to TIERED, and with a PER\_USE or PER\_USE\_SPLIT preference it is rejected.

## Contents
<a name="API_FreeTierOutcome_Contents"></a>

 ** status **   <a name="appmonetization-Type-FreeTierOutcome-status"></a>
Whether a Free plan is included, or what is suggested instead.
Type: String
Valid Values: `INCLUDED | TRIAL_SUGGESTED | NOT_INCLUDED`
Required: Yes

 ** conversion **   <a name="appmonetization-Type-FreeTierOutcome-conversion"></a>
Modeled share of free users who convert to the paid plan. Not returned.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** freeUsers **   <a name="appmonetization-Type-FreeTierOutcome-freeUsers"></a>
Modeled number of free users, as a whole number. INCLUDED, or NOT\_INCLUDED with what a Free plan would cost.
Type: Double
Valid Range: Minimum value of 0.
Required: No

 ** monthlyCost **   <a name="appmonetization-Type-FreeTierOutcome-monthlyCost"></a>
Monthly cost of serving the free users: for INCLUDED, the Free plan's cost; for TRIAL\_SUGGESTED and NOT\_INCLUDED, what a Free plan at the default quota would cost. Up to 4 decimal places.
Type: [Price](API_Price.md) object
Required: No

 ** statusSource **   <a name="appmonetization-Type-FreeTierOutcome-statusSource"></a>
Whether `status` follows the request's `planOptions.freeTierInclusion` or the segment's default.
Type: String
Valid Values: `REQUESTED | SEGMENT_DEFAULT`
Required: No

 ** trialDays **   <a name="appmonetization-Type-FreeTierOutcome-trialDays"></a>
Length of the suggested free trial. TRIAL\_SUGGESTED only.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 365.
Required: No

## See Also
<a name="API_FreeTierOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/FreeTierOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/FreeTierOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/FreeTierOutcome)
