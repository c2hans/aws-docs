---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider CredentialProviderConfigurationInput

Credential provider input configuration. Exactly one member is set based on the provider type. The same shape is used for create and update: on create the service requires the type-specific fields (enforced in the business layer); on update every field is optional and an omitted field is left unchanged (partial update).

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput-syntax.json"></a>

```json
{
  "[ApiKeyConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-apikeyconfiguration)" : {{ApiKeyCredentialProviderConfigurationInput}},
  "[OauthConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-oauthconfiguration)" : {{OAuthCredentialProviderConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput-syntax.yaml"></a>

```yaml
  [ApiKeyConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-apikeyconfiguration): {{
    ApiKeyCredentialProviderConfigurationInput}}
  [OauthConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-oauthconfiguration): {{
    OAuthCredentialProviderConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput-properties"></a>

`ApiKeyConfiguration`  <a name="cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-apikeyconfiguration"></a>
API key configuration.
*Required*: No
*Type*: [ApiKeyCredentialProviderConfigurationInput](aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OauthConfiguration`  <a name="cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-oauthconfiguration"></a>
OAuth / OIDC configuration.
*Required*: No
*Type*: [OAuthCredentialProviderConfigurationInput](aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
