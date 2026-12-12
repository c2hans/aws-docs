---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-pcs-computenodegroup-healthmonitoring.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::PCS::ComputeNodeGroup HealthMonitoring

The health monitoring settings of a compute node group. Health monitoring continuously checks running instances for hardware and software faults.

## Syntax
<a name="aws-properties-pcs-computenodegroup-healthmonitoring-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-pcs-computenodegroup-healthmonitoring-syntax.json"></a>

```json
{
  "[Mode](#cfn-pcs-computenodegroup-healthmonitoring-mode)" : {{String}},
  "[RepairAction](#cfn-pcs-computenodegroup-healthmonitoring-repairaction)" : {{String}}
}
```

### YAML
<a name="aws-properties-pcs-computenodegroup-healthmonitoring-syntax.yaml"></a>

```yaml
  [Mode](#cfn-pcs-computenodegroup-healthmonitoring-mode): {{String}}
  [RepairAction](#cfn-pcs-computenodegroup-healthmonitoring-repairaction): {{String}}
```

## Properties
<a name="aws-properties-pcs-computenodegroup-healthmonitoring-properties"></a>

`Mode`  <a name="cfn-pcs-computenodegroup-healthmonitoring-mode"></a>
The health monitoring mode. You must specify this value when you specify `HealthMonitoring`. There is no default value. Valid values:
+ `NONE` – Turns off health monitoring. You can't specify `RepairAction` with this mode.
+ `STANDARD` – Continuously checks running instances for hardware and software faults.
*Required*: Yes
*Type*: String
*Allowed values*: `NONE | STANDARD`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RepairAction`  <a name="cfn-pcs-computenodegroup-healthmonitoring-repairaction"></a>
The action that AWS PCS takes when health monitoring finds a fault on an instance. You can't specify this value when `Mode` is `NONE`. If you don't specify this value and `Mode` isn't `NONE`, AWS PCS uses `AUTO`. AWS PCS doesn't return a `RepairAction` that you didn't specify. Valid values:
+ `AUTO` – AWS PCS chooses the repair action based on the fault.
+ `REPLACE` – Replaces the instance after running jobs finish.
+ `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.
+ `NONE` – Records the fault in Slurm and leaves the instance available for jobs.
*Required*: No
*Type*: String
*Allowed values*: `AUTO | REPLACE | ISOLATE | NONE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
