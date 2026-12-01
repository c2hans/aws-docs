---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ValidationProofMaterial.html
---

# ValidationProofMaterial

The validation Proof Material.

## Contents
<a name="API_ValidationProofMaterial_Contents"></a>

 ** content **   <a name="continuum-Type-ValidationProofMaterial-content"></a>
The content.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 131072.
Required: Yes

 ** path **   <a name="continuum-Type-ValidationProofMaterial-path"></a>
Where the file lived, relative to the validation workspace root, e.g. ".scanner/harness/ctxmod.py". Absent on command-only entries or when not recorded.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_ValidationProofMaterial_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ValidationProofMaterial)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ValidationProofMaterial)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ValidationProofMaterial)
