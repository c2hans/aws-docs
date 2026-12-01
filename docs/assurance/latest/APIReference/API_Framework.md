---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_Framework.html
---

# Framework

Contains details about a compliance framework, including its name, version, type (MANAGED or CUSTOM), status, and the environment it belongs to.

## Contents
<a name="API_Framework_Contents"></a>

 ** type **   <a name="assurance-Type-Framework-type"></a>
The type of the compliance framework.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: Yes

 ** createdAt **   <a name="assurance-Type-Framework-createdAt"></a>
The timestamp when the framework was created.
Type: Timestamp
Required: No

 ** description **   <a name="assurance-Type-Framework-description"></a>
The optional description of the framework.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** environment **   <a name="assurance-Type-Framework-environment"></a>
The governance environment the framework belongs to. Present for CUSTOM frameworks.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`
Required: No

 ** frameworkName **   <a name="assurance-Type-Framework-frameworkName"></a>
The name of the framework. Names that begin with `AWS:` are reserved for AWS managed frameworks.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: No

 ** frameworkVersion **   <a name="assurance-Type-Framework-frameworkVersion"></a>
The version that you assigned to the framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** status **   <a name="assurance-Type-Framework-status"></a>
The lifecycle status of the framework.
Type: String
Valid Values: `ACTIVE | PENDING | PRE_PROD`
Required: No

 ** title **   <a name="assurance-Type-Framework-title"></a>
The human-readable title of the framework.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** updatedAt **   <a name="assurance-Type-Framework-updatedAt"></a>
The timestamp when the framework was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_Framework_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/Framework)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/Framework)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/Framework)
