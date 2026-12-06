---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider ApiKeyCredentialProviderConfigurationOutput

Redacted API key configuration.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-syntax.json"></a>

```json
{
  "[ApiKeySecretOutput](#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-apikeysecretoutput)" : {{ApiKeySecretOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-syntax.yaml"></a>

```yaml
  [ApiKeySecretOutput](#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-apikeysecretoutput): {{
    ApiKeySecretOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-properties"></a>

`ApiKeySecretOutput`  <a name="cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-apikeysecretoutput"></a>
Secret pointer and source; never the API key value.
*Required*: No
*Type*: [ApiKeySecretOutput](aws-properties-credentialbroker-credentialprovider-apikeysecretoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
