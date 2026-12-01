---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_StatusOverride.html
---

# StatusOverride

A decision declared on a control or requirement in a project, with its justification and attribution.

## Contents
<a name="API_StatusOverride_Contents"></a>

 ** declaredAt **   <a name="assurance-Type-StatusOverride-declaredAt"></a>
The time when the decision was declared. AWS Assurance sets this value and updates it each time you declare the decision again.
Type: Timestamp
Required: Yes

 ** declaredBy **   <a name="assurance-Type-StatusOverride-declaredBy"></a>
The principal who declared the decision. If you sign in through AWS IAM Identity Center, this is your user identifier. Otherwise, it's the ARN of the AWS Identity and Access Management (IAM) principal that you used to make the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** justification **   <a name="assurance-Type-StatusOverride-justification"></a>
The justification supplied with the decision.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** type **   <a name="assurance-Type-StatusOverride-type"></a>
The decision.
Type: String
Valid Values: `NOT_APPLICABLE | NONE`
Required: Yes

## See Also
<a name="API_StatusOverride_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/StatusOverride)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/StatusOverride)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/StatusOverride)
