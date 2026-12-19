---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-workloadidentityprovider-x509.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityProvider X509

<a name="aws-properties-iam-workloadidentityprovider-x509-description"></a>The `X509` property type specifies Property description not available. for an [AWS::IAM::WorkloadIdentityProvider](aws-resource-iam-workloadidentityprovider.md).

## Syntax
<a name="aws-properties-iam-workloadidentityprovider-x509-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-workloadidentityprovider-x509-syntax.json"></a>

```json
{
  "[Enabled](#cfn-iam-workloadidentityprovider-x509-enabled)" : {{Boolean}},
  "[Signers](#cfn-iam-workloadidentityprovider-x509-signers)" : {{[ X509Signer, ... ]}}
}
```

### YAML
<a name="aws-properties-iam-workloadidentityprovider-x509-syntax.yaml"></a>

```yaml
  [Enabled](#cfn-iam-workloadidentityprovider-x509-enabled): {{Boolean}}
  [Signers](#cfn-iam-workloadidentityprovider-x509-signers): {{
    - X509Signer}}
```

## Properties
<a name="aws-properties-iam-workloadidentityprovider-x509-properties"></a>

`Enabled`  <a name="cfn-iam-workloadidentityprovider-x509-enabled"></a>
Property description not available.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Signers`  <a name="cfn-iam-workloadidentityprovider-x509-signers"></a>
Property description not available.
*Required*: Yes
*Type*: Array of [X509Signer](aws-properties-iam-workloadidentityprovider-x509signer.md)
*Minimum*: `1`
*Maximum*: `10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
