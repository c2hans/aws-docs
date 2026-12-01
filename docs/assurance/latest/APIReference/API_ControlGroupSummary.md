---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ControlGroupSummary.html
---

# ControlGroupSummary

Summary view of a control group, without its child controls. Use ListControls with the group's controlId to retrieve the controls within a group.

## Contents
<a name="API_ControlGroupSummary_Contents"></a>

 ** controlId **   <a name="assurance-Type-ControlGroupSummary-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** title **   <a name="assurance-Type-ControlGroupSummary-title"></a>
The human-readable title of the control group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Required: Yes

 ** type **   <a name="assurance-Type-ControlGroupSummary-type"></a>
The type of the control group.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: Yes

 ** description **   <a name="assurance-Type-ControlGroupSummary-description"></a>
A description of the control group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Required: No

 ** framework **   <a name="assurance-Type-ControlGroupSummary-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: No

 ** frameworkVersion **   <a name="assurance-Type-ControlGroupSummary-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** status **   <a name="assurance-Type-ControlGroupSummary-status"></a>
The lifecycle status of the control group.
Type: String
Valid Values: `ACTIVE | PENDING | PRE_PROD`
Required: No

## See Also
<a name="API_ControlGroupSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ControlGroupSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ControlGroupSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ControlGroupSummary)
