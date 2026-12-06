---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProviderPool IdentityCenterConfiguration

Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.

## Syntax
<a name="aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration-syntax.json"></a>

```json
{
  "[IdcInstanceArn](#cfn-credentialbroker-credentialproviderpool-identitycenterconfiguration-idcinstancearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration-syntax.yaml"></a>

```yaml
  [IdcInstanceArn](#cfn-credentialbroker-credentialproviderpool-identitycenterconfiguration-idcinstancearn): {{String}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration-properties"></a>

`IdcInstanceArn`  <a name="cfn-credentialbroker-credentialproviderpool-identitycenterconfiguration-idcinstancearn"></a>
Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso:::instance/ssoins-[0-9a-f]{16}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
