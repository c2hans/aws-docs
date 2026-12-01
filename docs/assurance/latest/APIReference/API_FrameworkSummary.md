---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_FrameworkSummary.html
---

# FrameworkSummary

Summary of a framework resource.

## Contents
<a name="API_FrameworkSummary_Contents"></a>

 ** type **   <a name="assurance-Type-FrameworkSummary-type"></a>
The type of the compliance framework.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: Yes

 ** environment **   <a name="assurance-Type-FrameworkSummary-environment"></a>
The name of the governance environment the framework belongs to.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`
Required: No

 ** framework **   <a name="assurance-Type-FrameworkSummary-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: No

 ** frameworkVersion **   <a name="assurance-Type-FrameworkSummary-frameworkVersion"></a>
The framework version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** status **   <a name="assurance-Type-FrameworkSummary-status"></a>
The lifecycle status of the framework.
Type: String
Valid Values: `ACTIVE | PENDING | PRE_PROD`
Required: No

 ** title **   <a name="assurance-Type-FrameworkSummary-title"></a>
The human-readable title of the framework.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

## See Also
<a name="API_FrameworkSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/FrameworkSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/FrameworkSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/FrameworkSummary)
