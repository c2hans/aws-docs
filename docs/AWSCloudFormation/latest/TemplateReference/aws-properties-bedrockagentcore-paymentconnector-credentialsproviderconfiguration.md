---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-paymentconnector-credentialsproviderconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::PaymentConnector CredentialsProviderConfiguration

The configuration for a payment connector. Specifies the payment provider type and either its associated credential provider or, for an AWS Billing payment connector, its billing configuration.

## Syntax
<a name="aws-properties-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-syntax.json"></a>

```json
{
  "[AmazonPay](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-amazonpay)" : {{PaymentCredentialProviderConfiguration}},
  "[CoinbaseCDP](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-coinbasecdp)" : {{PaymentCredentialProviderConfiguration}},
  "[PayPal](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-paypal)" : {{PaymentCredentialProviderConfiguration}},
  "[Stripe](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripe)" : {{PaymentCredentialProviderConfiguration}},
  "[StripePrivy](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripeprivy)" : {{PaymentCredentialProviderConfiguration}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-syntax.yaml"></a>

```yaml
  [AmazonPay](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-amazonpay): {{
    PaymentCredentialProviderConfiguration}}
  [CoinbaseCDP](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-coinbasecdp): {{
    PaymentCredentialProviderConfiguration}}
  [PayPal](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-paypal): {{
    PaymentCredentialProviderConfiguration}}
  [Stripe](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripe): {{
    PaymentCredentialProviderConfiguration}}
  [StripePrivy](#cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripeprivy): {{
    PaymentCredentialProviderConfiguration}}
```

## Properties
<a name="aws-properties-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-properties"></a>

`AmazonPay`  <a name="cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-amazonpay"></a>
The credential provider configuration for an Amazon Pay payment connector.
*Required*: No
*Type*: [PaymentCredentialProviderConfiguration](aws-properties-bedrockagentcore-paymentconnector-paymentcredentialproviderconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CoinbaseCDP`  <a name="cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-coinbasecdp"></a>
The credential provider configuration for a Coinbase CDP payment connector.
*Required*: No
*Type*: [PaymentCredentialProviderConfiguration](aws-properties-bedrockagentcore-paymentconnector-paymentcredentialproviderconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PayPal`  <a name="cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-paypal"></a>
The credential provider configuration for a PayPal payment connector.
*Required*: No
*Type*: [PaymentCredentialProviderConfiguration](aws-properties-bedrockagentcore-paymentconnector-paymentcredentialproviderconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Stripe`  <a name="cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripe"></a>
The credential provider configuration for a Stripe payment connector.
*Required*: No
*Type*: [PaymentCredentialProviderConfiguration](aws-properties-bedrockagentcore-paymentconnector-paymentcredentialproviderconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StripePrivy`  <a name="cfn-bedrockagentcore-paymentconnector-credentialsproviderconfiguration-stripeprivy"></a>
The credential provider configuration for a Stripe Privy payment connector.
*Required*: No
*Type*: [PaymentCredentialProviderConfiguration](aws-properties-bedrockagentcore-paymentconnector-paymentcredentialproviderconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
