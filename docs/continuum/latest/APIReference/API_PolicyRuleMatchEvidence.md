---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_PolicyRuleMatchEvidence.html
---

# PolicyRuleMatchEvidence

Evidence that a rule in one of your policies matched the package.

## Contents
<a name="API_PolicyRuleMatchEvidence_Contents"></a>

 ** enforcementMode **   <a name="continuum-Type-PolicyRuleMatchEvidence-enforcementMode"></a>
The enforcement mode of the rule.
Type: String
Valid Values: `NONE | AUDIT | ENFORCE`
Required: Yes

 ** policyArn **   <a name="continuum-Type-PolicyRuleMatchEvidence-policyArn"></a>
The ARN of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}`
Required: Yes

 ** ruleId **   <a name="continuum-Type-PolicyRuleMatchEvidence-ruleId"></a>
The ID of the rule that matched.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_PolicyRuleMatchEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/PolicyRuleMatchEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/PolicyRuleMatchEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/PolicyRuleMatchEvidence)
