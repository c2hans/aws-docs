---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-oidcprovider-contextprovider.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::OIDCProvider ContextProvider

Contains the trusted identity propagation context provider configuration for a SAML or OpenID Connect (OIDC) identity provider. The context provider defines how the subject is derived and how keys from the external identity provider's assertion or token are mapped into trusted context keys.

This data type is used as a request parameter in the [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html), [UpdateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateOpenIDConnectProvider.html), [CreateSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateSAMLProvider.html), and [UpdateSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateSAMLProvider.html) operations, and as a response element in the [GetOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOpenIDConnectProvider.html) and [GetSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSAMLProvider.html) operations.

## Syntax
<a name="aws-properties-iam-oidcprovider-contextprovider-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-oidcprovider-contextprovider-syntax.json"></a>

```json
{
  "[KeyDefinitionList](#cfn-iam-oidcprovider-contextprovider-keydefinitionlist)" : {{[ ContextProviderKeyDefinition, ... ]}},
  "[SubjectSourceKey](#cfn-iam-oidcprovider-contextprovider-subjectsourcekey)" : {{String}},
  "[SubjectTypeSourceKey](#cfn-iam-oidcprovider-contextprovider-subjecttypesourcekey)" : {{String}},
  "[SubjectTypeValue](#cfn-iam-oidcprovider-contextprovider-subjecttypevalue)" : {{String}}
}
```

### YAML
<a name="aws-properties-iam-oidcprovider-contextprovider-syntax.yaml"></a>

```yaml
  [KeyDefinitionList](#cfn-iam-oidcprovider-contextprovider-keydefinitionlist): {{
    - ContextProviderKeyDefinition}}
  [SubjectSourceKey](#cfn-iam-oidcprovider-contextprovider-subjectsourcekey): {{String}}
  [SubjectTypeSourceKey](#cfn-iam-oidcprovider-contextprovider-subjecttypesourcekey): {{String}}
  [SubjectTypeValue](#cfn-iam-oidcprovider-contextprovider-subjecttypevalue): {{String}}
```

## Properties
<a name="aws-properties-iam-oidcprovider-contextprovider-properties"></a>

`KeyDefinitionList`  <a name="cfn-iam-oidcprovider-contextprovider-keydefinitionlist"></a>
A list of source-to-target key mappings that define how keys from the external identity provider's assertion or token are mapped into trusted context keys. You can specify from 0 to 10 mappings.
*Required*: No
*Type*: Array of [ContextProviderKeyDefinition](aws-properties-iam-oidcprovider-contextproviderkeydefinition.md)
*Maximum*: `10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SubjectSourceKey`  <a name="cfn-iam-oidcprovider-contextprovider-subjectsourcekey"></a>
The source key that is used to derive the subject for the injected trusted context. This value identifies the claim or attribute in the external identity provider's assertion or token that supplies the subject.
The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SubjectTypeSourceKey`  <a name="cfn-iam-oidcprovider-contextprovider-subjecttypesourcekey"></a>
The source key that supplies the subject type from the external identity provider's assertion or token.
The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row.
This parameter is mutually exclusive with `SubjectTypeValue`. Specify either `SubjectTypeSourceKey` or `SubjectTypeValue`, but not both.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SubjectTypeValue`  <a name="cfn-iam-oidcprovider-contextprovider-subjecttypevalue"></a>
A static value for the subject type, such as `user` or `workload`.
This parameter is optional and is mutually exclusive with `SubjectTypeSourceKey`. Specify either `SubjectTypeValue` or `SubjectTypeSourceKey`, but not both.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
