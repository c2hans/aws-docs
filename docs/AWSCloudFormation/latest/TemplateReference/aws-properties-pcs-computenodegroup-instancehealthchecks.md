---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-pcs-computenodegroup-instancehealthchecks.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::PCS::ComputeNodeGroup InstanceHealthChecks

The instance health check settings of a compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose.

## Syntax
<a name="aws-properties-pcs-computenodegroup-instancehealthchecks-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-pcs-computenodegroup-instancehealthchecks-syntax.json"></a>

```json
{
  "[DeepHealthChecks](#cfn-pcs-computenodegroup-instancehealthchecks-deephealthchecks)" : {{DeepHealthChecks}},
  "[HealthMonitoring](#cfn-pcs-computenodegroup-instancehealthchecks-healthmonitoring)" : {{HealthMonitoring}}
}
```

### YAML
<a name="aws-properties-pcs-computenodegroup-instancehealthchecks-syntax.yaml"></a>

```yaml
  [DeepHealthChecks](#cfn-pcs-computenodegroup-instancehealthchecks-deephealthchecks): {{
    DeepHealthChecks}}
  [HealthMonitoring](#cfn-pcs-computenodegroup-instancehealthchecks-healthmonitoring): {{
    HealthMonitoring}}
```

## Properties
<a name="aws-properties-pcs-computenodegroup-instancehealthchecks-properties"></a>

`DeepHealthChecks`  <a name="cfn-pcs-computenodegroup-instancehealthchecks-deephealthchecks"></a>
The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs.
*Required*: No
*Type*: [DeepHealthChecks](aws-properties-pcs-computenodegroup-deephealthchecks.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`HealthMonitoring`  <a name="cfn-pcs-computenodegroup-instancehealthchecks-healthmonitoring"></a>
The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults.
*Required*: No
*Type*: [HealthMonitoring](aws-properties-pcs-computenodegroup-healthmonitoring.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
