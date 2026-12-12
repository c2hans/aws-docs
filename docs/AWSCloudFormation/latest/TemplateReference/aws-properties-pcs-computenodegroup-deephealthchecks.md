---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-pcs-computenodegroup-deephealthchecks.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::PCS::ComputeNodeGroup DeepHealthChecks

The deep health check settings of a compute node group. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. Deep health checks with a profile other than `NONE` require instance types with NVIDIA GPUs.

## Syntax
<a name="aws-properties-pcs-computenodegroup-deephealthchecks-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-pcs-computenodegroup-deephealthchecks-syntax.json"></a>

```json
{
  "[OnStart](#cfn-pcs-computenodegroup-deephealthchecks-onstart)" : {{DeepHealthCheckOnStart}}
}
```

### YAML
<a name="aws-properties-pcs-computenodegroup-deephealthchecks-syntax.yaml"></a>

```yaml
  [OnStart](#cfn-pcs-computenodegroup-deephealthchecks-onstart): {{
    DeepHealthCheckOnStart}}
```

## Properties
<a name="aws-properties-pcs-computenodegroup-deephealthchecks-properties"></a>

`OnStart`  <a name="cfn-pcs-computenodegroup-deephealthchecks-onstart"></a>
The deep health check to run each time an instance starts, including after a reboot, before the compute node accepts jobs. If the check fails after a reboot, AWS PCS takes the same `RepairAction` as at launch. For example, with `REPLACE`, AWS PCS replaces the instance instead of returning it to service. If the compute node group has scripts in the `NodeBootstrapped` stage of `NodeLifecycleActions`, the deep health check runs after those scripts. If a script fails and its `OnError` setting terminates the compute node, the deep health check doesn't run. You must specify this value when you specify `DeepHealthChecks`.
*Required*: Yes
*Type*: [DeepHealthCheckOnStart](aws-properties-pcs-computenodegroup-deephealthcheckonstart.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
