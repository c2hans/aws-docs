---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OnBehalfOfTokenExchangeConfigurationOutput

The provider's on-behalf-of token exchange configuration as stored, with client secrets reported as Secrets Manager ARNs rather than values. Present only when the provider is configured for token exchange.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-syntax.json"></a>

```json
{
  "[SubjectTokenSource](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-subjecttokensource)" : {{SubjectTokenSourceConfiguration}},
  "[TokenExchangeActorConfiguration](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangeactorconfiguration)" : {{TokenExchangeActorConfigurationOutput}},
  "[TokenExchangeRequesterConfiguration](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangerequesterconfiguration)" : {{TokenExchangeRequesterConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-syntax.yaml"></a>

```yaml
  [SubjectTokenSource](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-subjecttokensource): {{
    SubjectTokenSourceConfiguration}}
  [TokenExchangeActorConfiguration](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangeactorconfiguration): {{
    TokenExchangeActorConfigurationOutput}}
  [TokenExchangeRequesterConfiguration](#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangerequesterconfiguration): {{
    TokenExchangeRequesterConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-properties"></a>

`SubjectTokenSource`  <a name="cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-subjecttokensource"></a>
Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member.
*Required*: Yes
*Type*: [SubjectTokenSourceConfiguration](aws-properties-credentialbroker-credentialprovider-subjecttokensourceconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TokenExchangeActorConfiguration`  <a name="cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangeactorconfiguration"></a>
The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token.
*Required*: No
*Type*: [TokenExchangeActorConfigurationOutput](aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TokenExchangeRequesterConfiguration`  <a name="cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangerequesterconfiguration"></a>
How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.
*Required*: No
*Type*: [TokenExchangeRequesterConfigurationOutput](aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
