---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ControlReference.html
---

# ControlReference

Reference to a specific control within a framework version.

## Contents
<a name="API_ControlReference_Contents"></a>

 ** controlId **   <a name="assurance-Type-ControlReference-controlId"></a>
The control identifier within the framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** framework **   <a name="assurance-Type-ControlReference-framework"></a>
The framework identifier.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-ControlReference-frameworkVersion"></a>
The framework version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## See Also
<a name="API_ControlReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ControlReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ControlReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ControlReference)
