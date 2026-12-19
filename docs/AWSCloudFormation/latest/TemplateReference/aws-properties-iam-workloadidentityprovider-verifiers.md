---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-workloadidentityprovider-verifiers.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityProvider Verifiers

<a name="aws-properties-iam-workloadidentityprovider-verifiers-description"></a>The `Verifiers` property type specifies Property description not available. for an [AWS::IAM::WorkloadIdentityProvider](aws-resource-iam-workloadidentityprovider.md).

## Syntax
<a name="aws-properties-iam-workloadidentityprovider-verifiers-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-workloadidentityprovider-verifiers-syntax.json"></a>

```json
{
  "[JWT](#cfn-iam-workloadidentityprovider-verifiers-jwt)" : {{JwtVerifier}},
  "[X509](#cfn-iam-workloadidentityprovider-verifiers-x509)" : {{X509Verifier}}
}
```

### YAML
<a name="aws-properties-iam-workloadidentityprovider-verifiers-syntax.yaml"></a>

```yaml
  [JWT](#cfn-iam-workloadidentityprovider-verifiers-jwt): {{
    JwtVerifier}}
  [X509](#cfn-iam-workloadidentityprovider-verifiers-x509): {{
    X509Verifier}}
```

## Properties
<a name="aws-properties-iam-workloadidentityprovider-verifiers-properties"></a>

`JWT`  <a name="cfn-iam-workloadidentityprovider-verifiers-jwt"></a>
Property description not available.
*Required*: No
*Type*: [JwtVerifier](aws-properties-iam-workloadidentityprovider-jwtverifier.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`X509`  <a name="cfn-iam-workloadidentityprovider-verifiers-x509"></a>
Property description not available.
*Required*: No
*Type*: [X509Verifier](aws-properties-iam-workloadidentityprovider-x509verifier.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
