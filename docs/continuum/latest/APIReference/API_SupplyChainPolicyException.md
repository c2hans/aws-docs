---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_SupplyChainPolicyException.html
---

# SupplyChainPolicyException

Temporarily suppresses specific rules of exactly one referenced customer or service-managed policy. An exception never produces an allow decision.

## Contents
<a name="API_SupplyChainPolicyException_Contents"></a>

 ** expiresAt **   <a name="continuum-Type-SupplyChainPolicyException-expiresAt"></a>
Must be in the future and no later than 365 days after the exception was originally created.
Type: Timestamp
Required: Yes

 ** justification **   <a name="continuum-Type-SupplyChainPolicyException-justification"></a>
Why the exception is needed.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** name **   <a name="continuum-Type-SupplyChainPolicyException-name"></a>
Customer-chosen display name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_.-]*`
Required: Yes

 ** package **   <a name="continuum-Type-SupplyChainPolicyException-package"></a>
The package that the exception applies to. Rules are suppressed only for packages that match this identity.
Type: [PackageIdentity](API_PackageIdentity.md) object
Required: Yes

 ** policyArn **   <a name="continuum-Type-SupplyChainPolicyException-policyArn"></a>
The ARN of the policy that the exception applies to, either a customer-managed or a service-managed policy in the same account and Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy|supply-chain-managed-policy)/[a-z0-9]{1,64}`
Required: Yes

 ** ruleIds **   <a name="continuum-Type-SupplyChainPolicyException-ruleIds"></a>
The IDs of the rules in that policy to suppress.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_SupplyChainPolicyException_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/SupplyChainPolicyException)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/SupplyChainPolicyException)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/SupplyChainPolicyException)
