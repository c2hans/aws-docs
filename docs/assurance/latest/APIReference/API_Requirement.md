---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_Requirement.html
---

# Requirement

A single check within a leaf control, scored independently during an assessment. For document-based controls, the description defines what the evaluation looks for. Findings, assessment results, and remediation tasks reference the requirement by `id`.

## Contents
<a name="API_Requirement_Contents"></a>

 ** description **   <a name="assurance-Type-Requirement-description"></a>
A description of the requirement.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** id **   <a name="assurance-Type-Requirement-id"></a>
The unique identifier of the requirement.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## See Also
<a name="API_Requirement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/Requirement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/Requirement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/Requirement)
