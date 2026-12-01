---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CheckoutDropOff.html
---

# CheckoutDropOff

Replacement checkout drop-off rates, by pricing model: the share of buyers who start a checkout but don't finish. Each member replaces the service's benchmark for that pricing model.

## Contents
<a name="API_CheckoutDropOff_Contents"></a>

 ** flat **   <a name="appmonetization-Type-CheckoutDropOff-flat"></a>
Share of buyers who start a checkout for a flat plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** freePlan **   <a name="appmonetization-Type-CheckoutDropOff-freePlan"></a>
Share of buyers who start signing up for a Free plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** perUse **   <a name="appmonetization-Type-CheckoutDropOff-perUse"></a>
Share of buyers who start a checkout for per-use pricing but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** tiered **   <a name="appmonetization-Type-CheckoutDropOff-tiered"></a>
Share of buyers who start a checkout for a tiered plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

## See Also
<a name="API_CheckoutDropOff_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CheckoutDropOff)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CheckoutDropOff)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CheckoutDropOff)
