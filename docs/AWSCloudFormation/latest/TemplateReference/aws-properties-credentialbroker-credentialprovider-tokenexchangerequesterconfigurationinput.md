---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider TokenExchangeRequesterConfigurationInput

How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-syntax.json"></a>

```json
{
  "[NoClient](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-noclient)" : {{Json}},
  "[RequesterClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-requesterclientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-syntax.yaml"></a>

```yaml
  [NoClient](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-noclient): {{Json}}
  [RequesterClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-requesterclientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-properties"></a>

`NoClient`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-noclient"></a>
Send no client credentials on the exchange request. Takes no parameters.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RequesterClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-requesterclientauthenticationconfiguration"></a>
Authenticate the exchange request with these client credentials.
*Required*: No
*Type*: [ClientAuthenticationConfigurationInput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
