---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-workloadidentityprovider.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityProvider

Contains the response to a successful [CreateWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProvider.html) request.

## Syntax
<a name="aws-resource-iam-workloadidentityprovider-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-iam-workloadidentityprovider-syntax.json"></a>

```json
{
  "Type" : "AWS::IAM::WorkloadIdentityProvider",
  "Properties" : {
      "[Description](#cfn-iam-workloadidentityprovider-description)" : {{String}},
      "[OutboundSigners](#cfn-iam-workloadidentityprovider-outboundsigners)" : {{OutboundSigners}},
      "[PolicyDocument](#cfn-iam-workloadidentityprovider-policydocument)" : {{Json}},
      "[ProviderName](#cfn-iam-workloadidentityprovider-providername)" : {{String}},
      "[ResourceScope](#cfn-iam-workloadidentityprovider-resourcescope)" : {{String}},
      "[Scheme](#cfn-iam-workloadidentityprovider-scheme)" : {{String}},
      "[Tags](#cfn-iam-workloadidentityprovider-tags)" : {{[ Tag, ... ]}},
      "[WorkloadIdentityDomain](#cfn-iam-workloadidentityprovider-workloadidentitydomain)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-iam-workloadidentityprovider-syntax.yaml"></a>

```yaml
Type: AWS::IAM::WorkloadIdentityProvider
Properties:
  [Description](#cfn-iam-workloadidentityprovider-description): {{String}}
  [OutboundSigners](#cfn-iam-workloadidentityprovider-outboundsigners): {{
    OutboundSigners}}
  [PolicyDocument](#cfn-iam-workloadidentityprovider-policydocument): {{Json}}
  [ProviderName](#cfn-iam-workloadidentityprovider-providername): {{String}}
  [ResourceScope](#cfn-iam-workloadidentityprovider-resourcescope): {{String}}
  [Scheme](#cfn-iam-workloadidentityprovider-scheme): {{String}}
  [Tags](#cfn-iam-workloadidentityprovider-tags): {{
    - Tag}}
  [WorkloadIdentityDomain](#cfn-iam-workloadidentityprovider-workloadidentitydomain): {{String}}
```

## Properties
<a name="aws-resource-iam-workloadidentityprovider-properties"></a>

`Description`  <a name="cfn-iam-workloadidentityprovider-description"></a>
The description of the provider. Present only when the provider carries one.
*Required*: No
*Type*: String
*Pattern*: `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`OutboundSigners`  <a name="cfn-iam-workloadidentityprovider-outboundsigners"></a>
The provider's outbound signing material. On a create this carries the JWT signers only, one for each supported signing algorithm, plus the publishing endpoints. The `X509` list is empty, because you attach a certificate authority after the provider exists. Present only when the provider holds signing material.
*Required*: No
*Type*: [OutboundSigners](aws-properties-iam-workloadidentityprovider-outboundsigners.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PolicyDocument`  <a name="cfn-iam-workloadidentityprovider-policydocument"></a>
The resource policy to attach, written whole.
Application-level quotas can bind sooner than the length constraint shown here, in which case the request returns `LimitExceededException`.
*Required*: No
*Type*: Json
*Pattern*: `[\u0009\u000A\u000D\u0020-\u00FF]+`
*Minimum*: `1`
*Maximum*: `131072`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ProviderName`  <a name="cfn-iam-workloadidentityprovider-providername"></a>
The friendly name of the provider, as supplied on the request.
*Required*: No
*Type*: String
*Pattern*: `^[A-Za-z0-9_.-]+$`
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ResourceScope`  <a name="cfn-iam-workloadidentityprovider-resourcescope"></a>
The resolved scope of the provider, so `ACCOUNT` is reported when the request omitted it.
*Required*: No
*Type*: String
*Allowed values*: `ACCOUNT | ORGANIZATION`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Scheme`  <a name="cfn-iam-workloadidentityprovider-scheme"></a>
The naming scheme of the provider. `SPIFFE` roots every identifier at the provider's domain, and `NONE` renders the path alone.
*Required*: No
*Type*: String
*Allowed values*: `NONE | SPIFFE`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-iam-workloadidentityprovider-tags"></a>
The tags attached to the provider. Present only when the provider carries tags. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *IAM User Guide*.
*Required*: No
*Type*: Array of [Tag](aws-properties-iam-workloadidentityprovider-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WorkloadIdentityDomain`  <a name="cfn-iam-workloadidentityprovider-workloadidentitydomain"></a>
The domain that roots the identifiers minted under the provider. Present only when a domain is claimed.
*Required*: No
*Type*: String
*Pattern*: `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-iam-workloadidentityprovider-return-values"></a>

### Ref
<a name="aws-resource-iam-workloadidentityprovider-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-iam-workloadidentityprovider-return-values-fn--getatt"></a>

####
<a name="aws-resource-iam-workloadidentityprovider-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The Amazon Resource Name (ARN) specifying the provider, for example `arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the *AWS General Reference*.

`ProviderId`  <a name="ProviderId-fn::getatt"></a>
The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with `AWPA` for an account-scoped provider and `AWPO` for an organization-scoped provider.

`Verifiers.JWT.JwksUri`  <a name="Verifiers.JWT.JwksUri-fn::getatt"></a>
Property description not available.

`Verifiers.JWT.OidcDiscoveryUri`  <a name="Verifiers.JWT.OidcDiscoveryUri-fn::getatt"></a>
Property description not available.

`Verifiers.JWT.OidcIssuerUri`  <a name="Verifiers.JWT.OidcIssuerUri-fn::getatt"></a>
Property description not available.

`Verifiers.X509.BundleEndpointUrl`  <a name="Verifiers.X509.BundleEndpointUrl-fn::getatt"></a>
Property description not available.
