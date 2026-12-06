---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OktaOAuthConfigurationInput

Settings for a provider that obtains credentials from Okta. The Okta organization's domain determines its endpoints, so `OktaDomain` is required.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput-syntax.json"></a>

```json
{
  "[ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-clientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationInput}},
  "[OktaDomain](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-oktadomain)" : {{String}},
  "[OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-onbehalfoftokenexchangeconfiguration)" : {{OnBehalfOfTokenExchangeConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-clientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationInput}}
  [OktaDomain](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-oktadomain): {{String}}
  [OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-onbehalfoftokenexchangeconfiguration): {{
    OnBehalfOfTokenExchangeConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput-properties"></a>

`ClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-clientauthenticationconfiguration"></a>
The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.
*Required*: No
*Type*: [ClientAuthenticationConfigurationInput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OktaDomain`  <a name="cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-oktadomain"></a>
Okta org domain (e.g. "mycompany.okta.com"). Resolves per-tenant endpoints.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `253`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OnBehalfOfTokenExchangeConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-onbehalfoftokenexchangeconfiguration"></a>
Configures on-behalf-of token exchange (RFC 8693) for a credential provider, so the provider can trade a token identifying a user for a token scoped to another audience while preserving that user's identity. Supply this to enable the `TOKEN_EXCHANGE` grant; omit it on update to leave the existing exchange configuration unchanged.
*Required*: No
*Type*: [OnBehalfOfTokenExchangeConfigurationInput](aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
