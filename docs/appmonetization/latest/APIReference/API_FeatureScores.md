---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_FeatureScores.html
---

# FeatureScores

This app's scores on the characteristics customers decide on, and the weight of each.

## Contents
<a name="API_FeatureScores_Contents"></a>

 ** appScores **   <a name="appmonetization-Type-FeatureScores-appScores"></a>
This app's score on each characteristic, from 0 to 1 against the best in class.
Type: String to double map
Map Entries: Maximum number of 6 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Valid Range: Minimum value of 0. Maximum value of 1.
Required: Yes

 ** weights **   <a name="appmonetization-Type-FeatureScores-weights"></a>
How much each characteristic matters, shared by every customer type that has no `featureWeights` of its own; they also rank the comparables when more than 5 are usable. Weights are relative. Absent: equal weights.
Type: String to double map
Map Entries: Maximum number of 6 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: No

## See Also
<a name="API_FeatureScores_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/FeatureScores)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/FeatureScores)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/FeatureScores)
