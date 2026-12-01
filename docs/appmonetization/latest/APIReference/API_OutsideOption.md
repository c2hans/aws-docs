---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_OutsideOption.html
---

# OutsideOption

Something customers do today without any product, such as doing the task by hand. Give `quality` or `features`: one of them is required.

## Contents
<a name="API_OutsideOption_Contents"></a>

 ** monthlyCost **   <a name="appmonetization-Type-OutsideOption-monthlyCost"></a>
What it costs a typical customer per month, in USD, for example the hours they spend on it times what an hour of their time is worth. Give the full cost: when an action's value is above 0, it is weighed at the value share (see `valueShare`), the same as the hours it stands for.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000000.
Required: Yes

 ** name **   <a name="appmonetization-Type-OutsideOption-name"></a>
Short name, for example `write it by hand`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** features **   <a name="appmonetization-Type-OutsideOption-features"></a>
Its scores on the characteristics in `features`, instead of `quality`.
Type: String to double map
Map Entries: Maximum number of 6 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** quality **   <a name="appmonetization-Type-OutsideOption-quality"></a>
How good it is compared with this app, where this app is 1.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 10.
Required: No

## See Also
<a name="API_OutsideOption_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/OutsideOption)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/OutsideOption)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/OutsideOption)
