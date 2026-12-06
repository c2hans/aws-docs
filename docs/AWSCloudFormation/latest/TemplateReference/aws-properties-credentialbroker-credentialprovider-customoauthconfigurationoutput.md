---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider CustomOAuthConfigurationOutput

The stored configuration of a provider for any other OAuth authorization server.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput-syntax.json"></a>

```json
{
  "[ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-clientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationOutput}},
  "[OauthDiscovery](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-oauthdiscovery)" : {{OAuthDiscovery}},
  "[OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration)" : {{OnBehalfOfTokenExchangeConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-clientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationOutput}}
  [OauthDiscovery](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-oauthdiscovery): {{
    OAuthDiscovery}}
  [OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration): {{
    OnBehalfOfTokenExchangeConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput-properties"></a>

`ClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-clientauthenticationconfiguration"></a>
The client credentials this provider uses to authenticate to its authorization server. The client secret is reported as an AWS Secrets Manager ARN, never as a value.
*Required*: No
*Type*: [ClientAuthenticationConfigurationOutput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OauthDiscovery`  <a name="cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-oauthdiscovery"></a>
How the authorization server's OAuth endpoints are determined. Set exactly one member: give a discovery URL and let the service fetch the endpoints, or state the endpoints yourself. On reads, this reports the endpoints the service resolved and is using.
*Required*: No
*Type*: [OAuthDiscovery](aws-properties-credentialbroker-credentialprovider-oauthdiscovery.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OnBehalfOfTokenExchangeConfiguration`  <a name="cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration"></a>
The provider's on-behalf-of token exchange configuration as stored, with client secrets reported as Secrets Manager ARNs rather than values. Present only when the provider is configured for token exchange.
*Required*: No
*Type*: [OnBehalfOfTokenExchangeConfigurationOutput](aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
