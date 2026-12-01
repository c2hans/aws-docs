---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AlternativeInputs.html
---

# AlternativeInputs

What customers could use instead of the app. Comparables that agree, with `costs.source` LIVE or ACTUALS, are needed for HIGH confidence; MEDIUM needs none.

## Contents
<a name="API_AlternativeInputs_Contents"></a>

 ** comparables **   <a name="appmonetization-Type-AlternativeInputs-comparables"></a>
Comparable apps, each read from its public pricing page, used only when `comparablesOptIn` is OPTED\_IN. Each usable one becomes an alternative customers weigh against the app. At most 5 are used, best quality first; the rest, and any that cannot be used, are returned in `alternatives.comparablesDropped` with the reason. With OPTED\_OUT they are still validated, but not used and not listed there. Absent: no comparables.
Type: Array of [Comparable](API_Comparable.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** comparablesOptIn **   <a name="appmonetization-Type-AlternativeInputs-comparablesOptIn"></a>
The developer's explicit answer to whether comparable apps' public prices may be used. Required when `comparables` is sent. Absent otherwise: OPTED\_OUT. Never inferred as OPTED\_IN.
Type: String
Valid Values: `OPTED_IN | OPTED_OUT`
Required: No

 ** outsideOptions **   <a name="appmonetization-Type-AlternativeInputs-outsideOptions"></a>
What customers do today without any product, such as doing the task by hand. Each one is an alternative customers weigh against the app, at its `monthlyCost`. These are not products, so they need no `comparablesOptIn`. Absent: none.
Type: Array of [OutsideOption](API_OutsideOption.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

## See Also
<a name="API_AlternativeInputs_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AlternativeInputs)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AlternativeInputs)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AlternativeInputs)
