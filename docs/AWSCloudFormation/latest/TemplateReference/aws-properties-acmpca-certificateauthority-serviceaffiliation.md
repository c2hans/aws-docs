---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-acmpca-certificateauthority-serviceaffiliation.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ACMPCA::CertificateAuthority ServiceAffiliation

Contains service-affiliation details, such as the affiliated AWS service code, for a service-affiliated private certificate authority (CA). Only the AWS service that the CA is affiliated with can issue certificates from it. This field is present only for service-affiliated CAs.

## Syntax
<a name="aws-properties-acmpca-certificateauthority-serviceaffiliation-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-acmpca-certificateauthority-serviceaffiliation-syntax.json"></a>

```json
{
  "[ServiceAffiliationCode](#cfn-acmpca-certificateauthority-serviceaffiliation-serviceaffiliationcode)" : {{String}}
}
```

### YAML
<a name="aws-properties-acmpca-certificateauthority-serviceaffiliation-syntax.yaml"></a>

```yaml
  [ServiceAffiliationCode](#cfn-acmpca-certificateauthority-serviceaffiliation-serviceaffiliationcode): {{String}}
```

## Properties
<a name="aws-properties-acmpca-certificateauthority-serviceaffiliation-properties"></a>

`ServiceAffiliationCode`  <a name="cfn-acmpca-certificateauthority-serviceaffiliation-serviceaffiliationcode"></a>
A code identifying the AWS service that the private CA is affiliated with.
*Required*: Yes
*Type*: String
*Pattern*: `[A-Z][A-Z0-9_]*`
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
