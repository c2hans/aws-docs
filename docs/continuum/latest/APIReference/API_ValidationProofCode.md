---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ValidationProofCode.html
---

# ValidationProofCode

The validation Proof Code.

## Contents
<a name="API_ValidationProofCode_Contents"></a>

 ** proofCode **   <a name="continuum-Type-ValidationProofCode-proofCode"></a>
The proof Code.
Type: Array of [ValidationProofMaterial](API_ValidationProofMaterial.md) objects
Array Members: Minimum number of 1 item. Maximum number of 64 items.
Required: Yes

 ** command **   <a name="continuum-Type-ValidationProofCode-command"></a>
Exact command the existing gate ran. Absent: invocation was not recorded.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 131072.
Pattern: `[\s\S]*\S[\s\S]*`
Required: No

 ** workingDirectory **   <a name="continuum-Type-ValidationProofCode-workingDirectory"></a>
Repository-relative gate directory; a single dot means root. Absent: not recorded.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_ValidationProofCode_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ValidationProofCode)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ValidationProofCode)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ValidationProofCode)
