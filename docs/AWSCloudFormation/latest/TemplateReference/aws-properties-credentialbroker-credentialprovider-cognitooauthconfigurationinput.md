---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider CognitoOAuthConfigurationInput

Settings for a provider that obtains credentials from an Amazon Cognito user pool. The user pool determines the endpoints, so `UserPoolId` is required.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput-syntax.json"></a>

```json
{
  "[ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-clientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationInput}},
  "[CognitoRegion](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-cognitoregion)" : {{String}},
  "[OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-onbehalfoftokenexchangeconfiguration)" : {{OnBehalfOfTokenExchangeConfigurationInput}},
  "[UserPoolId](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-userpoolid)" : {{String}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-clientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationInput}}
  [CognitoRegion](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-cognitoregion): {{String}}
  [OnBehalfOfTokenExchangeConfiguration](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-onbehalfoftokenexchangeconfiguration): {{
    OnBehalfOfTokenExchangeConfigurationInput}}
  [UserPoolId](#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-userpoolid): {{String}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput-properties"></a>

`ClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-clientauthenticationconfiguration"></a>
The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.
*Required*: No
*Type*: [ClientAuthenticationConfigurationInput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CognitoRegion`  <a name="cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-cognitoregion"></a>
Defaults to the call region when omitted.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OnBehalfOfTokenExchangeConfiguration`  <a name="cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-onbehalfoftokenexchangeconfiguration"></a>
Configures on-behalf-of token exchange (RFC 8693) for a credential provider, so the provider can trade a token identifying a user for a token scoped to another audience while preserving that user's identity. Supply this to enable the `TOKEN_EXCHANGE` grant; omit it on update to leave the existing exchange configuration unchanged.
*Required*: No
*Type*: [OnBehalfOfTokenExchangeConfigurationInput](aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`UserPoolId`  <a name="cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-userpoolid"></a>
Identifier of the Amazon Cognito user pool that issues the credentials.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `55`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
