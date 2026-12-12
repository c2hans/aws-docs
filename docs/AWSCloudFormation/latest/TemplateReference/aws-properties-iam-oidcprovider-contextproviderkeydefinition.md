---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-oidcprovider-contextproviderkeydefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::OIDCProvider ContextProviderKeyDefinition

Defines a single mapping from a source key in the external identity provider's assertion or token to a target trusted context key.

This data type is used as a member of the [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html) data type.

## Syntax
<a name="aws-properties-iam-oidcprovider-contextproviderkeydefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-oidcprovider-contextproviderkeydefinition-syntax.json"></a>

```json
{
  "[SourceKey](#cfn-iam-oidcprovider-contextproviderkeydefinition-sourcekey)" : {{String}},
  "[TargetKey](#cfn-iam-oidcprovider-contextproviderkeydefinition-targetkey)" : {{String}}
}
```

### YAML
<a name="aws-properties-iam-oidcprovider-contextproviderkeydefinition-syntax.yaml"></a>

```yaml
  [SourceKey](#cfn-iam-oidcprovider-contextproviderkeydefinition-sourcekey): {{String}}
  [TargetKey](#cfn-iam-oidcprovider-contextproviderkeydefinition-targetkey): {{String}}
```

## Properties
<a name="aws-properties-iam-oidcprovider-contextproviderkeydefinition-properties"></a>

`SourceKey`  <a name="cfn-iam-oidcprovider-contextproviderkeydefinition-sourcekey"></a>
The key in the external identity provider's assertion or token to read the value from.
The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TargetKey`  <a name="cfn-iam-oidcprovider-contextproviderkeydefinition-targetkey"></a>
The trusted context key to map the source value into.
The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
