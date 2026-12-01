---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AlternativesOutcome.html
---

# AlternativesOutcome

Which comparable apps were used and which were not.

## Contents
<a name="API_AlternativesOutcome_Contents"></a>

 ** comparablesDropped **   <a name="appmonetization-Type-AlternativesOutcome-comparablesDropped"></a>
Comparable apps that were not used, with the reason.
Type: Array of [DroppedComparable](API_DroppedComparable.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: Yes

 ** comparablesUsed **   <a name="appmonetization-Type-AlternativesOutcome-comparablesUsed"></a>
Names of the comparable apps whose prices were used.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

## See Also
<a name="API_AlternativesOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AlternativesOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AlternativesOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AlternativesOutcome)
