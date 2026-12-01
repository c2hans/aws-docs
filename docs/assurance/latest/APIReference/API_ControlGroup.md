---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ControlGroup.html
---

# ControlGroup

A control group's own attributes, without its child leaf controls. To retrieve the leaf controls within a group, use `ListControls` with the group's `controlId`.

## Contents
<a name="API_ControlGroup_Contents"></a>

 ** type **   <a name="assurance-Type-ControlGroup-type"></a>
The type of the control group.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: Yes

 ** controlId **   <a name="assurance-Type-ControlGroup-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: No

 ** description **   <a name="assurance-Type-ControlGroup-description"></a>
A description of the control group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Required: No

 ** framework **   <a name="assurance-Type-ControlGroup-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: No

 ** frameworkVersion **   <a name="assurance-Type-ControlGroup-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** status **   <a name="assurance-Type-ControlGroup-status"></a>
The lifecycle status of the control group.
Type: String
Valid Values: `ACTIVE | PENDING | PRE_PROD`
Required: No

 ** title **   <a name="assurance-Type-ControlGroup-title"></a>
The human-readable title of the control group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Required: No

## See Also
<a name="API_ControlGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ControlGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ControlGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ControlGroup)
