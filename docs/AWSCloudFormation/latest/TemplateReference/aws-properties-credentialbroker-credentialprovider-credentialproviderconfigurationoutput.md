---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider CredentialProviderConfigurationOutput

Type-specific output configuration. The member that is set matches the provider type.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-syntax.json"></a>

```json
{
  "[ApiKeyConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-apikeyconfiguration)" : {{ApiKeyCredentialProviderConfigurationOutput}},
  "[OauthConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-oauthconfiguration)" : {{OAuthCredentialProviderConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-syntax.yaml"></a>

```yaml
  [ApiKeyConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-apikeyconfiguration): {{
    ApiKeyCredentialProviderConfigurationOutput}}
  [OauthConfiguration](#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-oauthconfiguration): {{
    OAuthCredentialProviderConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-properties"></a>

`ApiKeyConfiguration`  <a name="cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-apikeyconfiguration"></a>
Configuration of an API key credential provider, with the key reported as a Secrets Manager ARN rather than a value.
*Required*: No
*Type*: [ApiKeyCredentialProviderConfigurationOutput](aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OauthConfiguration`  <a name="cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-oauthconfiguration"></a>
Configuration of an OAuth credential provider.
*Required*: No
*Type*: [OAuthCredentialProviderConfigurationOutput](aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
