---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProviderPool EncryptionConfiguration

How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters.

## Syntax
<a name="aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration-syntax.json"></a>

```json
{
  "[CustomerManaged](#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-customermanaged)" : {{CustomerManagedEncryption}},
  "[ServiceManaged](#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-servicemanaged)" : {{Json}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration-syntax.yaml"></a>

```yaml
  [CustomerManaged](#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-customermanaged): {{
    CustomerManagedEncryption}}
  [ServiceManaged](#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-servicemanaged): {{Json}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration-properties"></a>

`CustomerManaged`  <a name="cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-customermanaged"></a>
Encrypt with a customer managed KMS key that you own.
*Required*: No
*Type*: [CustomerManagedEncryption](aws-properties-credentialbroker-credentialproviderpool-customermanagedencryption.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ServiceManaged`  <a name="cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-servicemanaged"></a>
Encrypt with a service-owned, AWS-managed key. Carries no parameters.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
