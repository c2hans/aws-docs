---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::PolicyEngine PolicyInformationProviderConfiguration

<a name="aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration-description"></a>The `PolicyInformationProviderConfiguration` property type specifies Property description not available. for an [AWS::BedrockAgentCore::PolicyEngine](aws-resource-bedrockagentcore-policyengine.md).

## Syntax
<a name="aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration-syntax.json"></a>

```json
{
  "[CredentialProvider](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-credentialprovider)" : {{PolicyInformationProviderCredentialProvider}},
  "[Settings](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-settings)" : {{{{{Key}}: {{Value}}, ...}}},
  "[Url](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-url)" : {{String}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration-syntax.yaml"></a>

```yaml
  [CredentialProvider](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-credentialprovider): {{
    PolicyInformationProviderCredentialProvider}}
  [Settings](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-settings): {{
    {{Key}}: {{Value}}}}
  [Url](#cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-url): {{String}}
```

## Properties
<a name="aws-properties-bedrockagentcore-policyengine-policyinformationproviderconfiguration-properties"></a>

`CredentialProvider`  <a name="cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-credentialprovider"></a>
Property description not available.
*Required*: Yes
*Type*: [PolicyInformationProviderCredentialProvider](aws-properties-bedrockagentcore-policyengine-policyinformationprovidercredentialprovider.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Settings`  <a name="cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-settings"></a>
Property description not available.
*Required*: No
*Type*: Object
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Url`  <a name="cfn-bedrockagentcore-policyengine-policyinformationproviderconfiguration-url"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^https://(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
