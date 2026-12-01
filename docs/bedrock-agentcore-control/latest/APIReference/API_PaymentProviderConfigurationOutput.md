---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PaymentProviderConfigurationOutput.html
---

# PaymentProviderConfigurationOutput

Provider configuration output — no raw secrets, only ARNs. Varies by vendor type.

## Contents
<a name="API_PaymentProviderConfigurationOutput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** amazonPayConfiguration **   <a name="bedrockagentcorecontrol-Type-PaymentProviderConfigurationOutput-amazonPayConfiguration"></a>
The Amazon Pay configuration.
Type: [AmazonPayConfigurationOutput](API_AmazonPayConfigurationOutput.md) object
Required: No

 ** coinbaseCdpConfiguration **   <a name="bedrockagentcorecontrol-Type-PaymentProviderConfigurationOutput-coinbaseCdpConfiguration"></a>
The Coinbase CDP configuration.
Type: [CoinbaseCdpConfigurationOutput](API_CoinbaseCdpConfigurationOutput.md) object
Required: No

 ** payPalConfiguration **   <a name="bedrockagentcorecontrol-Type-PaymentProviderConfigurationOutput-payPalConfiguration"></a>
The PayPal configuration.
Type: [PayPalConfigurationOutput](API_PayPalConfigurationOutput.md) object
Required: No

 ** stripeConfiguration **   <a name="bedrockagentcorecontrol-Type-PaymentProviderConfigurationOutput-stripeConfiguration"></a>
The Stripe configuration.
Type: [StripeConfigurationOutput](API_StripeConfigurationOutput.md) object
Required: No

 ** stripePrivyConfiguration **   <a name="bedrockagentcorecontrol-Type-PaymentProviderConfigurationOutput-stripePrivyConfiguration"></a>
The Stripe Privy configuration.
Type: [StripePrivyConfigurationOutput](API_StripePrivyConfigurationOutput.md) object
Required: No

## See Also
<a name="API_PaymentProviderConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PaymentProviderConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PaymentProviderConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PaymentProviderConfigurationOutput)
