---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider ApiKeyCredentialProviderConfigurationInput

API key credential provider input configuration. On create, ApiKeySecretInput is required (enforced by the service); on update it is optional and omitting it leaves the stored secret unchanged.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-syntax.json"></a>

```json
{
  "[ApiKeySecretInput](#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-apikeysecretinput)" : {{ApiKeySecretInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-syntax.yaml"></a>

```yaml
  [ApiKeySecretInput](#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-apikeysecretinput): {{
    ApiKeySecretInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-properties"></a>

`ApiKeySecretInput`  <a name="cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-apikeysecretinput"></a>
API key material: a raw managed key or an external secret reference.
*Required*: No
*Type*: [ApiKeySecretInput](aws-properties-credentialbroker-credentialprovider-apikeysecretinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
