---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AnnotationSummary.html
---

# AnnotationSummary

Summary view of an annotation returned in list results.

## Contents
<a name="API_AnnotationSummary_Contents"></a>

 ** assessmentId **   <a name="assurance-Type-AnnotationSummary-assessmentId"></a>
The identifier of the assessment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_]*`
Required: Yes

 ** controlId **   <a name="assurance-Type-AnnotationSummary-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** environment **   <a name="assurance-Type-AnnotationSummary-environment"></a>
The name of the governance environment the annotation belongs to.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`
Required: Yes

 ** evidenceId **   <a name="assurance-Type-AnnotationSummary-evidenceId"></a>
The identifier of the evidence the annotation applies to.
Type: String
Required: Yes

 ** evidenceVersion **   <a name="assurance-Type-AnnotationSummary-evidenceVersion"></a>
The version number of the evidence the annotation applies to.
Type: Integer
Required: Yes

 ** framework **   <a name="assurance-Type-AnnotationSummary-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-AnnotationSummary-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** project **   <a name="assurance-Type-AnnotationSummary-project"></a>
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## See Also
<a name="API_AnnotationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AnnotationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AnnotationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AnnotationSummary)
