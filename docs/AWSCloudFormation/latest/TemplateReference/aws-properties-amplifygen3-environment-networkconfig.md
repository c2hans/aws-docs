---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-networkconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment NetworkConfig

The VPC network configuration for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-networkconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-networkconfig-syntax.json"></a>

```json
{
  "[BuildNetworkConnectorArn](#cfn-amplifygen3-environment-networkconfig-buildnetworkconnectorarn)" : {{String}},
  "[ComputeNetworkConnectorArn](#cfn-amplifygen3-environment-networkconfig-computenetworkconnectorarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-networkconfig-syntax.yaml"></a>

```yaml
  [BuildNetworkConnectorArn](#cfn-amplifygen3-environment-networkconfig-buildnetworkconnectorarn): {{String}}
  [ComputeNetworkConnectorArn](#cfn-amplifygen3-environment-networkconfig-computenetworkconnectorarn): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-networkconfig-properties"></a>

`BuildNetworkConnectorArn`  <a name="cfn-amplifygen3-environment-networkconfig-buildnetworkconnectorarn"></a>
The Amazon Resource Name (ARN) of the network connector used for VPC access during builds.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$`
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ComputeNetworkConnectorArn`  <a name="cfn-amplifygen3-environment-networkconfig-computenetworkconnectorarn"></a>
The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$`
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
