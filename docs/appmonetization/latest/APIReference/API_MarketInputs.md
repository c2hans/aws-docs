---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_MarketInputs.html
---

# MarketInputs

Who the customers are, how many there are, how many pay today and how many drop out at checkout. Coupling outside this group: `expectedUsers` with `costs.fixedMonthlyCost` sets the fixed cost per payer. `measuredConversion` is used only without a value estimate, and `checkoutDropOff` only with one (see each member).

## Contents
<a name="API_MarketInputs_Contents"></a>

 ** checkoutDropOff **   <a name="appmonetization-Type-MarketInputs-checkoutDropOff"></a>
The developer's own checkout drop-off rates, one per pricing model, in place of the service's benchmarks. A member that is absent keeps its benchmark; `{}` keeps all four. Used only with a value estimate; without one the price does not depend on them. Absent: every benchmark.
Type: [CheckoutDropOff](API_CheckoutDropOff.md) object
Required: No

 ** customerTypes **   <a name="appmonetization-Type-MarketInputs-customerTypes"></a>
The types of customer who use the app, from one to three, each with its share of users and how its usage and value per use differ from an ordinary user. Absent: one ordinary type.
Type: Array of [CustomerType](API_CustomerType.md) objects
Array Members: Minimum number of 1 item. Maximum number of 3 items.
Required: No

 ** expectedUsers **   <a name="appmonetization-Type-MarketInputs-expectedUsers"></a>
Market size: the number of potential customers, meaning people who have the problem the app solves and would consider paying for a tool to solve it. Paying users are this number times the modeled paying share. Do not count installs, sign-ups or people who would only try the app. It changes paying users, cost to serve and the verdict, and the price only when fixed cost per paying user decides it. Defaults to the service's pre-launch benchmark.
Type: Long
Valid Range: Minimum value of 1. Maximum value of 10000000000.
Required: No

 ** measuredConversion **   <a name="appmonetization-Type-MarketInputs-measuredConversion"></a>
For a deployed app: how many of its users pay today. It takes effect when at least 30 users pay; with fewer, it is ignored with no error and the segment's benchmark conversion is used. `payingUsers` must not exceed `users`. Used only without a value estimate (no action has `minutesSaved`, `moneySaved` or `valuePerUse`, and there is no experiential estimate, see `valueKind`): then paying users are the market size (`expectedUsers`, or its benchmark) times `payingUsers` / `users` instead of times the segment's benchmark conversion, which sets the fixed and Free-plan cost per paying user behind the cost-based price, the Free plan's quota (or a trial instead), and the what-if results in `planOptions.evaluatedPlanPrices`. With a value estimate the modeled demand sets the paying share, and the measured conversion is shown in the rendered text but not used. Absent: the segment's benchmark conversion.
Type: [MeasuredConversion](API_MeasuredConversion.md) object
Required: No

## See Also
<a name="API_MarketInputs_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/MarketInputs)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/MarketInputs)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/MarketInputs)
