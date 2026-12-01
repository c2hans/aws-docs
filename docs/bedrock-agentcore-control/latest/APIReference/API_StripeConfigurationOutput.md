---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_StripeConfigurationOutput.html
---

# StripeConfigurationOutput

Stripe configuration output, with the ARN of the secret that holds the restricted key.

## Contents
<a name="API_StripeConfigurationOutput_Contents"></a>

 ** restrictedKeyArn **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationOutput-restrictedKeyArn"></a>
Contains information about a secret in AWS Secrets Manager.
Type: [Secret](API_Secret.md) object
Required: Yes

 ** connectedAccountId **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationOutput-connectedAccountId"></a>
The ID of a Stripe account, which begins with `acct_`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `acct_[a-zA-Z0-9]+`
Required: No

 ** publishableKey **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationOutput-publishableKey"></a>
The Stripe publishable key. Present only if you provided one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `pk_(live|test)_[A-Za-z0-9]+`
Required: No

 ** restrictedKeyJsonKey **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationOutput-restrictedKeyJsonKey"></a>
The key in the secret's JSON value that holds the restricted key. Present only when the secret stores the restricted key under a named key.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** restrictedKeySource **   <a name="bedrockagentcorecontrol-Type-StripeConfigurationOutput-restrictedKeySource"></a>
Where the restricted key is stored.
+  `MANAGED` - AgentCore stores the restricted key.
+  `EXTERNAL` - The restricted key is in your own AWS Secrets Manager secret.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_StripeConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/StripeConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/StripeConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/StripeConfigurationOutput)
