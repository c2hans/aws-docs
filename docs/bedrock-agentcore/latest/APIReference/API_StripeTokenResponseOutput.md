---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StripeTokenResponseOutput.html
---

# StripeTokenResponseOutput

Stripe token response, containing the restricted key and, when the payment credential provider stores one, the publishable key.

## Contents
<a name="API_StripeTokenResponseOutput_Contents"></a>

 ** bearerToken **   <a name="BedrockAgentCore-Type-StripeTokenResponseOutput-bearerToken"></a>
The Stripe restricted key that the payment credential provider stores, with the `rk_live_` or `rk_test_` prefix. Send it in the `Authorization` header of Stripe API requests as a bearer token.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

 ** publishableKey **   <a name="BedrockAgentCore-Type-StripeTokenResponseOutput-publishableKey"></a>
The Stripe publishable key, with the `pk_live_` or `pk_test_` prefix. Returned only when the payment credential provider stores one. A publishable key is meant for browser code, such as the Stripe Payment Element.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `pk_(live|test)_[A-Za-z0-9]+`
Required: No

## See Also
<a name="API_StripeTokenResponseOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/StripeTokenResponseOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/StripeTokenResponseOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/StripeTokenResponseOutput)
