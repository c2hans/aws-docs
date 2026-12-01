---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CustomerType.html
---

# CustomerType

One type of customer. Usage and value per use are relative to an ordinary user of the app, and independent of each other: a heavy user can be worth less per use.

## Contents
<a name="API_CustomerType_Contents"></a>

 ** name **   <a name="appmonetization-Type-CustomerType-name"></a>
Short name of the customer type, for example `solo devs`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** share **   <a name="appmonetization-Type-CustomerType-share"></a>
Share of users of this type. Shares are relative: they are scaled to sum to 100.
Type: Double
Valid Range: Minimum value of 0.0001. Maximum value of 100.
Required: Yes

 ** usageMultiplier **   <a name="appmonetization-Type-CustomerType-usageMultiplier"></a>
Uses per month as a multiple of each action's `typicalMonthlyUsage` (2 = twice as many).
Type: Double
Valid Range: Minimum value of 0.0001. Maximum value of 1000.
Required: Yes

 ** valuePerUseMultiplier **   <a name="appmonetization-Type-CustomerType-valuePerUseMultiplier"></a>
Value of one use as a multiple of an ordinary user's (0.5 = half, 2 = twice).
Type: Double
Valid Range: Minimum value of 0.0001. Maximum value of 1000.
Required: Yes

 ** featureWeights **   <a name="appmonetization-Type-CustomerType-featureWeights"></a>
How much each characteristic in `features` matters to this type, when it differs from the shared `features.weights`. Absent: `features.weights` (equal weights when that is absent too). Used only when a comparable or an outside option in `alternatives` is scored by `features`; sent otherwise, it is rejected.
Type: String to double map
Map Entries: Maximum number of 6 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: No

 ** usageSpread **   <a name="appmonetization-Type-CustomerType-usageSpread"></a>
How similar customers of this type are in how much they use the app. Absent: the segment's default.
Type: String
Valid Values: `SIMILAR | NORMAL | VARIED | EXTREME`
Required: No

## See Also
<a name="API_CustomerType_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CustomerType)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CustomerType)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CustomerType)
