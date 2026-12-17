---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-sagemaker-cluster-drainpolicy.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SageMaker::Cluster DrainPolicy

<a name="aws-properties-sagemaker-cluster-drainpolicy-description"></a>The `DrainPolicy` property type specifies Property description not available. for an [AWS::SageMaker::Cluster](aws-resource-sagemaker-cluster.md).

## Syntax
<a name="aws-properties-sagemaker-cluster-drainpolicy-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-sagemaker-cluster-drainpolicy-syntax.json"></a>

```json
{
  "[DrainTimeoutInSeconds](#cfn-sagemaker-cluster-drainpolicy-draintimeoutinseconds)" : {{Integer}},
  "[OnDrainTimeout](#cfn-sagemaker-cluster-drainpolicy-ondraintimeout)" : {{String}}
}
```

### YAML
<a name="aws-properties-sagemaker-cluster-drainpolicy-syntax.yaml"></a>

```yaml
  [DrainTimeoutInSeconds](#cfn-sagemaker-cluster-drainpolicy-draintimeoutinseconds): {{Integer}}
  [OnDrainTimeout](#cfn-sagemaker-cluster-drainpolicy-ondraintimeout): {{String}}
```

## Properties
<a name="aws-properties-sagemaker-cluster-drainpolicy-properties"></a>

`DrainTimeoutInSeconds`  <a name="cfn-sagemaker-cluster-drainpolicy-draintimeoutinseconds"></a>
Property description not available.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `5400`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OnDrainTimeout`  <a name="cfn-sagemaker-cluster-drainpolicy-ondraintimeout"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `Skip | Force`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
