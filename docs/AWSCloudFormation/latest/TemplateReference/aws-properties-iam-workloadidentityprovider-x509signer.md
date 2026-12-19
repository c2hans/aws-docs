---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-workloadidentityprovider-x509signer.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityProvider X509Signer

<a name="aws-properties-iam-workloadidentityprovider-x509signer-description"></a>The `X509Signer` property type specifies Property description not available. for an [AWS::IAM::WorkloadIdentityProvider](aws-resource-iam-workloadidentityprovider.md).

## Syntax
<a name="aws-properties-iam-workloadidentityprovider-x509signer-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-workloadidentityprovider-x509signer-syntax.json"></a>

```json
{
  "[AccountId](#cfn-iam-workloadidentityprovider-x509signer-accountid)" : {{String}},
  "[CertificateAuthorityId](#cfn-iam-workloadidentityprovider-x509signer-certificateauthorityid)" : {{String}},
  "[KeyAlgorithm](#cfn-iam-workloadidentityprovider-x509signer-keyalgorithm)" : {{String}},
  "[SigningDelayInHours](#cfn-iam-workloadidentityprovider-x509signer-signingdelayinhours)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-iam-workloadidentityprovider-x509signer-syntax.yaml"></a>

```yaml
  [AccountId](#cfn-iam-workloadidentityprovider-x509signer-accountid): {{String}}
  [CertificateAuthorityId](#cfn-iam-workloadidentityprovider-x509signer-certificateauthorityid): {{String}}
  [KeyAlgorithm](#cfn-iam-workloadidentityprovider-x509signer-keyalgorithm): {{String}}
  [SigningDelayInHours](#cfn-iam-workloadidentityprovider-x509signer-signingdelayinhours): {{Integer}}
```

## Properties
<a name="aws-properties-iam-workloadidentityprovider-x509signer-properties"></a>

`AccountId`  <a name="cfn-iam-workloadidentityprovider-x509signer-accountid"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^[0-9]{12}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CertificateAuthorityId`  <a name="cfn-iam-workloadidentityprovider-x509signer-certificateauthorityid"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`KeyAlgorithm`  <a name="cfn-iam-workloadidentityprovider-x509signer-keyalgorithm"></a>
Property description not available.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SigningDelayInHours`  <a name="cfn-iam-workloadidentityprovider-x509signer-signingdelayinhours"></a>
Property description not available.
*Required*: No
*Type*: Integer
*Minimum*: `1`
*Maximum*: `48`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
