---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-runtime-certificateconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::Runtime CertificateConfiguration

<a name="aws-properties-bedrockagentcore-runtime-certificateconfiguration-description"></a>The `CertificateConfiguration` property type specifies Property description not available. for an [AWS::BedrockAgentCore::Runtime](aws-resource-bedrockagentcore-runtime.md).

## Syntax
<a name="aws-properties-bedrockagentcore-runtime-certificateconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-runtime-certificateconfiguration-syntax.json"></a>

```json
{
  "[S3](#cfn-bedrockagentcore-runtime-certificateconfiguration-s3)" : {{S3CertificateConfiguration}},
  "[SecretsManager](#cfn-bedrockagentcore-runtime-certificateconfiguration-secretsmanager)" : {{SecretsManagerCertificateConfiguration}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-runtime-certificateconfiguration-syntax.yaml"></a>

```yaml
  [S3](#cfn-bedrockagentcore-runtime-certificateconfiguration-s3): {{
    S3CertificateConfiguration}}
  [SecretsManager](#cfn-bedrockagentcore-runtime-certificateconfiguration-secretsmanager): {{
    SecretsManagerCertificateConfiguration}}
```

## Properties
<a name="aws-properties-bedrockagentcore-runtime-certificateconfiguration-properties"></a>

`S3`  <a name="cfn-bedrockagentcore-runtime-certificateconfiguration-s3"></a>
Property description not available.
*Required*: No
*Type*: [S3CertificateConfiguration](aws-properties-bedrockagentcore-runtime-s3certificateconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SecretsManager`  <a name="cfn-bedrockagentcore-runtime-certificateconfiguration-secretsmanager"></a>
Property description not available.
*Required*: No
*Type*: [SecretsManagerCertificateConfiguration](aws-properties-bedrockagentcore-runtime-secretsmanagercertificateconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
