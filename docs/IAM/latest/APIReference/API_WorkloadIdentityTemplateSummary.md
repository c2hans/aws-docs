---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateSummary.html
---

# WorkloadIdentityTemplateSummary

Contains information about one workload identity template, as the template appears on a [ListWorkloadIdentityTemplates](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplates.html) page.

The summary does not carry the attestation policy or the tags. Both are read through their own operations, [GetWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityTemplateAttestationPolicy.html) and [ListWorkloadIdentityTemplateTags](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplateTags.html).

## Contents
<a name="API_WorkloadIdentityTemplateSummary_Contents"></a>

 ** Arn **
The template's own Amazon Resource Name (ARN). For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the * AWS General Reference*.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

 ** CreateDate **
The date and time, in ISO 8601 date-time format, when the template was created.
Type: Timestamp
Required: Yes

 ** Name **
The name of the template, and the leaf of its own resource ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[A-Za-z0-9_-]+$`
Required: Yes

 ** PathPattern **
The pattern that workload identifiers are rendered from.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 16384.
Pattern: `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}|(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}|(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+))*$`
Required: Yes

 ** ResourceScope **
The scope the template is stored at.
Type: String
Valid Values: `ACCOUNT | ORGANIZATION`
Required: Yes

 ** WorkloadIdentityProviderArn **
The Amazon Resource Name (ARN) of the provider the template was created under.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

 ** Description **
The description of the template.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1000.
Pattern: `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$`
Required: No

 ** PathPrefix **
The namespace the pattern sits under.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+)*$`
Required: No

## See Also
<a name="API_WorkloadIdentityTemplateSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityTemplateSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityTemplateSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityTemplateSummary)
