---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_DroppedComparable.html
---

# DroppedComparable

A comparable app that was not used.

## Contents
<a name="API_DroppedComparable_Contents"></a>

 ** name **   <a name="appmonetization-Type-DroppedComparable-name"></a>
Name of the comparable app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** price **   <a name="appmonetization-Type-DroppedComparable-price"></a>
The comparable app's price.
Type: [Price](API_Price.md) object
Required: Yes

 ** reason **   <a name="appmonetization-Type-DroppedComparable-reason"></a>
Why the comparable app was not used.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## See Also
<a name="API_DroppedComparable_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/DroppedComparable)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/DroppedComparable)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/DroppedComparable)
