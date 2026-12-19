---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-oidcprovider.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::OIDCProvider

Creates an IAM entity to describe an identity provider (IdP) that supports [OpenID Connect (OIDC)](http://openid.net/connect/).

The OIDC provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy establishes a trust relationship between AWS and the OIDC provider.

If you are using an OIDC identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity provider. These OIDC identity providers are already built-in to AWS and are available for your use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see [Creating a role for web identity or OpenID connect federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_oidc.html) in the *IAM User Guide*.

When you create the IAM OIDC provider, you specify the following:
+ The URL of the OIDC identity provider (IdP) to trust
+ A list of client IDs (also known as audiences) that identify the application or applications allowed to authenticate using the OIDC provider
+ A list of tags that are attached to the specified IAM OIDC provider
+ A list of thumbprints of one or more server certificates that the IdP uses
+ A trusted identity propagation context provider that defines how the subject is derived and how keys from the provider's token are mapped into trusted context keys. Specifying a context provider enables trusted identity propagation for the provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).
+ The ARN of an AWS IAM Identity Center instance to associate with the OIDC provider. If you specify an IAM Identity Center instance, you must also specify a context provider.

You get the URL, client IDs, and thumbprints from the OIDC IdP you want to use to access AWS.

**Note**
AWS secures communication with OIDC identity providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration.

**Note**
The trust for the OIDC provider is derived from the IAM provider that this operation creates. Therefore, it is best to limit access to the [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html) operation to highly privileged users.

To control who can configure trusted identity propagation on an OIDC provider, use the [iam:EnableIdentityPropagation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityPropagation), [iam:EnableIdentityCenterAssociation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityCenterAssociation), [iam:RequestIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityProviderIssuers), [iam:ResourceIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityProviderIssuers), [iam:RequestIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityCenterInstanceArn), and [iam:ResourceIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityCenterInstanceArn) condition keys in IAM policies. The `Request` keys contain the values in the request. The `Resource` keys contain the values stored on the provider.

## Syntax
<a name="aws-resource-iam-oidcprovider-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-iam-oidcprovider-syntax.json"></a>

```json
{
  "Type" : "AWS::IAM::OIDCProvider",
  "Properties" : {
      "[ClientIdList](#cfn-iam-oidcprovider-clientidlist)" : {{[ String, ... ]}},
      "[ContextProvider](#cfn-iam-oidcprovider-contextprovider)" : {{ContextProvider}},
      "[IdentityCenterInstanceArn](#cfn-iam-oidcprovider-identitycenterinstancearn)" : {{String}},
      "[Tags](#cfn-iam-oidcprovider-tags)" : {{[ Tag, ... ]}},
      "[ThumbprintList](#cfn-iam-oidcprovider-thumbprintlist)" : {{[ String, ... ]}},
      "[Url](#cfn-iam-oidcprovider-url)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-iam-oidcprovider-syntax.yaml"></a>

```yaml
Type: AWS::IAM::OIDCProvider
Properties:
  [ClientIdList](#cfn-iam-oidcprovider-clientidlist): {{
    - String}}
  [ContextProvider](#cfn-iam-oidcprovider-contextprovider): {{
    ContextProvider}}
  [IdentityCenterInstanceArn](#cfn-iam-oidcprovider-identitycenterinstancearn): {{String}}
  [Tags](#cfn-iam-oidcprovider-tags): {{
    - Tag}}
  [ThumbprintList](#cfn-iam-oidcprovider-thumbprintlist): {{
    - String}}
  [Url](#cfn-iam-oidcprovider-url): {{String}}
```

## Properties
<a name="aws-resource-iam-oidcprovider-properties"></a>

`ClientIdList`  <a name="cfn-iam-oidcprovider-clientidlist"></a>
A list of client IDs (also known as audiences) that are associated with the specified IAM OIDC provider resource object. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html).
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ContextProvider`  <a name="cfn-iam-oidcprovider-contextprovider"></a>
The trusted identity propagation context provider configuration to associate with the OpenID Connect (OIDC) provider. The context provider defines how the subject is derived and how keys from the provider's token are mapped into trusted context keys. Specifying a context provider enables trusted identity propagation for the provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).
*Required*: No
*Type*: [ContextProvider](aws-properties-iam-oidcprovider-contextprovider.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IdentityCenterInstanceArn`  <a name="cfn-iam-oidcprovider-identitycenterinstancearn"></a>
The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the OpenID Connect (OIDC) provider. If you specify this parameter, you must also specify `ContextProvider`.
For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the *IAM Identity Center API Reference*.
You can use this property only in AWS Regions where AWS IAM Identity Center is generally available.
*Required*: No
*Type*: String
*Minimum*: `10`
*Maximum*: `1224`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-iam-oidcprovider-tags"></a>
A list of tags that are attached to the specified IAM OIDC provider. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *IAM User Guide*.
*Required*: No
*Type*: Array of [Tag](aws-properties-iam-oidcprovider-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ThumbprintList`  <a name="cfn-iam-oidcprovider-thumbprintlist"></a>
A list of certificate thumbprints that are associated with the specified IAM OIDC provider resource object. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html).
This property is optional. If it is not included, IAM will retrieve and use the top intermediate certificate authority (CA) thumbprint of the OpenID Connect identity provider server certificate.
*Required*: No
*Type*: Array of String
*Minimum*: `40`
*Maximum*: `40 | 5`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Url`  <a name="cfn-iam-oidcprovider-url"></a>
The URL that the IAM OIDC provider resource object is associated with. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html).
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-iam-oidcprovider-return-values"></a>

### Ref
<a name="aws-resource-iam-oidcprovider-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the ARN.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-iam-oidcprovider-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-iam-oidcprovider-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
Returns the Amazon Resource Name (ARN) for the specified `AWS::IAM::OIDCProvider` resource.

`IdentityStoreArn`  <a name="IdentityStoreArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the identity store that is resolved from the associated IAM Identity Center instance.
For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the *IAM Identity Center API Reference*.
This element is returned only when an IAM Identity Center instance is associated with the OIDC provider.

## Examples
<a name="aws-resource-iam-oidcprovider--examples"></a>

### To create an OIDC provider with trusted identity propagation
<a name="aws-resource-iam-oidcprovider--examples--To_create_an_OIDC_provider_with_trusted_identity_propagation"></a>

The following example creates an OIDC provider with a context provider that uses the sub claim as the subject and maps the department claim to a trusted context key. It also associates an IAM Identity Center instance with the provider.

The IAM Identity Center association is optional and is needed only for [group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html). With group-based access, the value of the `sub` claim must match the user's username in the IAM Identity Center identity store.

#### JSON
<a name="aws-resource-iam-oidcprovider--examples--To_create_an_OIDC_provider_with_trusted_identity_propagation--json"></a>

```json
{
    "AWSTemplateFormatVersion": "2010-09-09",
    "Resources": {
        "MyOIDCProvider": {
            "Type": "AWS::IAM::OIDCProvider",
            "Properties": {
                "Url": "https://server.example.com",
                "ClientIdList": [
                    "my-application-id"
                ],
                "ContextProvider": {
                    "SubjectSourceKey": "sub",
                    "SubjectTypeValue": "user",
                    "KeyDefinitionList": [
                        {
                            "SourceKey": "department",
                            "TargetKey": "department"
                        }
                    ]
                },
                "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
            }
        }
    }
}
```

#### YAML
<a name="aws-resource-iam-oidcprovider--examples--To_create_an_OIDC_provider_with_trusted_identity_propagation--yaml"></a>

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Resources:
  MyOIDCProvider:
    Type: AWS::IAM::OIDCProvider
    Properties:
      Url: https://server.example.com
      ClientIdList:
        - my-application-id
      ContextProvider:
        SubjectSourceKey: sub
        SubjectTypeValue: user
        KeyDefinitionList:
          - SourceKey: department
            TargetKey: department
      IdentityCenterInstanceArn: arn:aws:sso:::instance/ssoins-1234567890abcdef
```
