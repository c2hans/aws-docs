---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ControlReferenceDetail.html
---

# ControlReferenceDetail

A control that an evidence item is linked to, and how the link was created.

## Contents
<a name="API_ControlReferenceDetail_Contents"></a>

 ** controlId **   <a name="assurance-Type-ControlReferenceDetail-controlId"></a>
The control identifier within the framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** framework **   <a name="assurance-Type-ControlReferenceDetail-framework"></a>
The framework identifier.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-ControlReferenceDetail-frameworkVersion"></a>
The framework version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** linkSource **   <a name="assurance-Type-ControlReferenceDetail-linkSource"></a>
The source of the link. The value is one of the following:
+  `AUTO` – AWS Assurance added the link based on the evidence content.
+  `MANUAL` – You added the link.
Type: String
Valid Values: `AUTO | MANUAL`
Required: No

## See Also
<a name="API_ControlReferenceDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ControlReferenceDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ControlReferenceDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ControlReferenceDetail)
