---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_StripeConfigurationInput.html
---

# StripeConfigurationInput

Stripe configuration: a restricted API key for the merchant's own Stripe account. You create the restricted key in the Stripe Dashboard. The key must be a restricted key (`rk_live_` or `rk_test_`); a secret key (`sk_`) or a publishable key (`pk_`) is rejected.

## Contents
<a name="API_StripeConfigurationInput_Contents"></a>

 ** publishableKey **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationInput-publishableKey"></a>
The Stripe publishable key, which begins with `pk_live_` or `pk_test_`. Optional. Its mode must match the restricted key's: use `pk_test_` with `rk_test_` and `pk_live_` with `rk_live_`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `pk_(live|test)_[A-Za-z0-9]+`
Required: No

 ** restrictedKey **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationInput-restrictedKey"></a>
A Stripe restricted API key, which begins with `rk_live_` or `rk_test_`. You create it in the Stripe Dashboard.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `[a-zA-Z0-9_]*`
Required: No

 ** restrictedKeyConfig **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationInput-restrictedKeyConfig"></a>
Contains a reference to a secret stored in AWS Secrets Manager.
Type: [SecretReference](API_SecretReference.md) object
Required: No

 ** restrictedKeySource **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationInput-restrictedKeySource"></a>
Where the restricted key is stored. If you provide `restrictedKey` and omit this field, `MANAGED` is used.
+  `MANAGED` - AgentCore stores the restricted key that you provide in `restrictedKey`.
+  `EXTERNAL` - The restricted key is in your own AWS Secrets Manager secret, referenced by `restrictedKeyConfig`.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_StripeConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/StripeConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/StripeConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/StripeConfigurationInput)
