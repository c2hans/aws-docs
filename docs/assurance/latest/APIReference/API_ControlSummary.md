---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ControlSummary.html
---

# ControlSummary

A summary of a leaf control returned by `ListControls`, including identity and display attributes. To retrieve requirements and control intents, use `GetControl` or `BatchGetControl`.

## Contents
<a name="API_ControlSummary_Contents"></a>

 ** type **   <a name="assurance-Type-ControlSummary-type"></a>
The type of the control.
Type: String
Valid Values: `MANAGED | CUSTOM`
Required: Yes

 ** controlId **   <a name="assurance-Type-ControlSummary-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: No

 ** description **   <a name="assurance-Type-ControlSummary-description"></a>
A description of the control.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Required: No

 ** status **   <a name="assurance-Type-ControlSummary-status"></a>
The lifecycle status of the control.
Type: String
Valid Values: `ACTIVE | PENDING | PRE_PROD`
Required: No

 ** title **   <a name="assurance-Type-ControlSummary-title"></a>
The human-readable title of the control.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Required: No

 ** workflowType **   <a name="assurance-Type-ControlSummary-workflowType"></a>
How AWS Assurance evaluates the control. Applies only to leaf controls. Valid values:
+  `automated-scan` – Evaluates the configuration of your AWS resources.
+  `document` – Evaluates the evidence documents that you provide.
+  `hybrid` – Evaluates both resource configuration and evidence documents.
Type: String
Valid Values: `automated-scan | document | hybrid`
Required: No

## See Also
<a name="API_ControlSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ControlSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ControlSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ControlSummary)
