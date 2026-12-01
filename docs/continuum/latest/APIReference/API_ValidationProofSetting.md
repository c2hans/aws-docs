---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ValidationProofSetting.html
---

# ValidationProofSetting

Agent-declared boundary, prerequisites and substitutions, not verified inventory.

## Contents
<a name="API_ValidationProofSetting_Contents"></a>

 ** conditions **   <a name="continuum-Type-ValidationProofSetting-conditions"></a>
Preconditions the agent declared. Empty means none declared.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 32 items.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[\s\S]*\S[\s\S]*`
Required: Yes

 ** substitutions **   <a name="continuum-Type-ValidationProofSetting-substitutions"></a>
Mocks or substitutes the agent declared. Empty means none declared.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 32 items.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[\s\S]*\S[\s\S]*`
Required: Yes

 ** testBoundary **   <a name="continuum-Type-ValidationProofSetting-testBoundary"></a>
What was exercised for real. Plain text, including literal technical expressions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Pattern: `[\s\S]*\S[\s\S]*`
Required: Yes

## See Also
<a name="API_ValidationProofSetting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ValidationProofSetting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ValidationProofSetting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ValidationProofSetting)
