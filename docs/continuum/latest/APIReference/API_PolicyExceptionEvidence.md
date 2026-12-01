---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_PolicyExceptionEvidence.html
---

# PolicyExceptionEvidence

Evidence that a policy exception applied to the decision.

## Contents
<a name="API_PolicyExceptionEvidence_Contents"></a>

 ** exceptionArn **   <a name="continuum-Type-PolicyExceptionEvidence-exceptionArn"></a>
The ARN of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}`
Required: Yes

 ** policyArn **   <a name="continuum-Type-PolicyExceptionEvidence-policyArn"></a>
The ARN of the policy that the exception applies to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy|supply-chain-managed-policy)/[a-z0-9]{1,64}`
Required: Yes

 ** ruleIds **   <a name="continuum-Type-PolicyExceptionEvidence-ruleIds"></a>
The IDs of the rules that the exception suppressed.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_PolicyExceptionEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/PolicyExceptionEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/PolicyExceptionEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/PolicyExceptionEvidence)
