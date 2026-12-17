---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dlm-lifecyclepolicy-crossregioncopyconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DLM::LifecyclePolicy CrossRegionCopyConfiguration

**[MultiAvailabilityZone policies only]** Specifies the cross-Region copy settings for a MultiAvailabilityZone policy, including the copy interval and destination Regions.

## Syntax
<a name="aws-properties-dlm-lifecyclepolicy-crossregioncopyconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dlm-lifecyclepolicy-crossregioncopyconfiguration-syntax.json"></a>

```json
{
  "[CopyInterval](#cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-copyinterval)" : {{CopyInterval}},
  "[Destinations](#cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-destinations)" : {{[ CrossRegionCopyTarget, ... ]}}
}
```

### YAML
<a name="aws-properties-dlm-lifecyclepolicy-crossregioncopyconfiguration-syntax.yaml"></a>

```yaml
  [CopyInterval](#cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-copyinterval): {{
    CopyInterval}}
  [Destinations](#cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-destinations): {{
    - CrossRegionCopyTarget}}
```

## Properties
<a name="aws-properties-dlm-lifecyclepolicy-crossregioncopyconfiguration-properties"></a>

`CopyInterval`  <a name="cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-copyinterval"></a>
Specifies how often the policy copies snapshots to the destination Regions. The first cross-Region copy is created after the first snapshot of the volume completes in-region. After that, the policy copies cross-Region at the specified interval, each time copying the most recent completed snapshot of the volume.
*Required*: No
*Type*: [CopyInterval](aws-properties-dlm-lifecyclepolicy-copyinterval.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Destinations`  <a name="cfn-dlm-lifecyclepolicy-crossregioncopyconfiguration-destinations"></a>
The destination Regions for the snapshot copies, specified as a list of `CrossRegionCopyTarget`. You can specify up to 3 destinations. You can specify each Region only once, and you can't specify the Region in which the policy is created.
*Required*: No
*Type*: Array of [CrossRegionCopyTarget](aws-properties-dlm-lifecyclepolicy-crossregioncopytarget.md)
*Minimum*: `1`
*Maximum*: `3`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
