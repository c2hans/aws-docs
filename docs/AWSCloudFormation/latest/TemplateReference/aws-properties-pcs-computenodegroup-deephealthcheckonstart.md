---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-pcs-computenodegroup-deephealthcheckonstart.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::PCS::ComputeNodeGroup DeepHealthCheckOnStart

The deep health check that runs each time an instance starts, including after a reboot, before the compute node accepts jobs.

## Syntax
<a name="aws-properties-pcs-computenodegroup-deephealthcheckonstart-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-pcs-computenodegroup-deephealthcheckonstart-syntax.json"></a>

```json
{
  "[Profile](#cfn-pcs-computenodegroup-deephealthcheckonstart-profile)" : {{String}},
  "[RepairAction](#cfn-pcs-computenodegroup-deephealthcheckonstart-repairaction)" : {{String}}
}
```

### YAML
<a name="aws-properties-pcs-computenodegroup-deephealthcheckonstart-syntax.yaml"></a>

```yaml
  [Profile](#cfn-pcs-computenodegroup-deephealthcheckonstart-profile): {{String}}
  [RepairAction](#cfn-pcs-computenodegroup-deephealthcheckonstart-repairaction): {{String}}
```

## Properties
<a name="aws-properties-pcs-computenodegroup-deephealthcheckonstart-properties"></a>

`Profile`  <a name="cfn-pcs-computenodegroup-deephealthcheckonstart-profile"></a>
The deep health check profile to run. Each profile other than `NONE` runs NVIDIA Data Center GPU Manager (DCGM) diagnostics. More thorough profiles run more tests and add more time to instance launch. A profile other than `NONE` requires instance types with NVIDIA GPUs. You must specify this value when you specify `OnStart`. There is no default value. Valid values:
+ `NONE` – Turns off the deep health check. You can't specify `RepairAction` with this profile.
+ `QUICK` – Runs basic GPU tests (DCGM diagnostics level 1). This profile adds the least time to instance launch.
+ `MEDIUM` – Runs extended GPU tests (DCGM diagnostics level 2).
+ `LONG` – Runs GPU stress and diagnostic tests (DCGM diagnostics level 3). This profile adds the most time to instance launch.
*Required*: Yes
*Type*: String
*Allowed values*: `NONE | QUICK | MEDIUM | LONG`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RepairAction`  <a name="cfn-pcs-computenodegroup-deephealthcheckonstart-repairaction"></a>
The action that AWS PCS takes when an instance fails the deep health check. You can't specify this value when `Profile` is `NONE`. If you don't specify this value and `Profile` isn't `NONE`, AWS PCS uses `AUTO`. AWS PCS doesn't return a `RepairAction` that you didn't specify. Valid values:
+ `AUTO` – AWS PCS chooses the repair action based on the fault.
+ `REPLACE` – Replaces the instance before it accepts jobs.
+ `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.
+ `NONE` – Records the fault in Slurm and leaves the instance available for jobs.
*Required*: No
*Type*: String
*Allowed values*: `AUTO | REPLACE | ISOLATE | NONE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
