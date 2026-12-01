---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ValidationProofResultMaterial.html
---

# ValidationProofResultMaterial

One predeclared result path, read by the runtime around the existing gate.

## Contents
<a name="API_ValidationProofResultMaterial_Contents"></a>

 ** change **   <a name="continuum-Type-ValidationProofResultMaterial-change"></a>
Computed by comparing runtime reads, never selected by the agent.
Type: String
Valid Values: `CREATED | MODIFIED | DELETED | UNCHANGED`
Required: Yes

 ** path **   <a name="continuum-Type-ValidationProofResultMaterial-path"></a>
Canonical workspace-relative path or sandbox /tmp/... path.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** after **   <a name="continuum-Type-ValidationProofResultMaterial-after"></a>
Present iff the result existed after the gate. Empty text is a real zero-byte file. CREATED and MODIFIED require it. UNCHANGED has both contents present and equal, or both absent.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 131072.
Required: No

 ** before **   <a name="continuum-Type-ValidationProofResultMaterial-before"></a>
Present iff the result existed before the gate. Empty text is a real zero-byte file. MODIFIED and DELETED require it. UNCHANGED has both contents present and equal, or both absent.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 131072.
Required: No

## See Also
<a name="API_ValidationProofResultMaterial_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ValidationProofResultMaterial)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ValidationProofResultMaterial)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ValidationProofResultMaterial)
