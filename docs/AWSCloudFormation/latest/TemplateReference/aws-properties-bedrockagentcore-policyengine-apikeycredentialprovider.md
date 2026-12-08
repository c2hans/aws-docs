---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-policyengine-apikeycredentialprovider.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::PolicyEngine ApiKeyCredentialProvider

An API key credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using an API key.

## Syntax
<a name="aws-properties-bedrockagentcore-policyengine-apikeycredentialprovider-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-policyengine-apikeycredentialprovider-syntax.json"></a>

```json
{
  "[Arn](#cfn-bedrockagentcore-policyengine-apikeycredentialprovider-arn)" : {{String}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-policyengine-apikeycredentialprovider-syntax.yaml"></a>

```yaml
  [Arn](#cfn-bedrockagentcore-policyengine-apikeycredentialprovider-arn): {{String}}
```

## Properties
<a name="aws-properties-bedrockagentcore-policyengine-apikeycredentialprovider-properties"></a>

`Arn`  <a name="cfn-bedrockagentcore-policyengine-apikeycredentialprovider-arn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:([^:]*):([^:]*):([^:]*):([0-9]{12})?:(.+)$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
