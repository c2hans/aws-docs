---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_EnabledFrameworkSummary.html
---

# EnabledFrameworkSummary

Summary of an enabled framework record.

## Contents
<a name="API_EnabledFrameworkSummary_Contents"></a>

 ** assessmentMode **   <a name="assurance-Type-EnabledFrameworkSummary-assessmentMode"></a>
The way that assessments run for the framework. This field is empty if assessment modes aren't available for your account.
Type: String
Valid Values: `SCHEDULED | CONTINUOUS`
Required: No

 ** createdAt **   <a name="assurance-Type-EnabledFrameworkSummary-createdAt"></a>
The timestamp when the framework was enabled.
Type: Timestamp
Required: No

 ** framework **   <a name="assurance-Type-EnabledFrameworkSummary-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: No

 ** frameworkVersion **   <a name="assurance-Type-EnabledFrameworkSummary-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** project **   <a name="assurance-Type-EnabledFrameworkSummary-project"></a>
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** type **   <a name="assurance-Type-EnabledFrameworkSummary-type"></a>
The type of the compliance framework.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: No

 ** updatedAt **   <a name="assurance-Type-EnabledFrameworkSummary-updatedAt"></a>
The timestamp when the enablement was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_EnabledFrameworkSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/EnabledFrameworkSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/EnabledFrameworkSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/EnabledFrameworkSummary)
