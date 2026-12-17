---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase CloneToRefreshableConfiguration

The configuration for creating an Autonomous Database as a refreshable clone.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration-syntax.json"></a>

```json
{
  "[AutoRefreshFrequencyInSeconds](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshfrequencyinseconds)" : {{Integer}},
  "[AutoRefreshPointLagInSeconds](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshpointlaginseconds)" : {{Integer}},
  "[CloneType](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-clonetype)" : {{String}},
  "[OpenMode](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-openmode)" : {{String}},
  "[RefreshableMode](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-refreshablemode)" : {{String}},
  "[SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-sourceautonomousdatabaseid)" : {{String}},
  "[TimeOfAutoRefreshStart](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-timeofautorefreshstart)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration-syntax.yaml"></a>

```yaml
  [AutoRefreshFrequencyInSeconds](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshfrequencyinseconds): {{Integer}}
  [AutoRefreshPointLagInSeconds](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshpointlaginseconds): {{Integer}}
  [CloneType](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-clonetype): {{String}}
  [OpenMode](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-openmode): {{String}}
  [RefreshableMode](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-refreshablemode): {{String}}
  [SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-sourceautonomousdatabaseid): {{String}}
  [TimeOfAutoRefreshStart](#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-timeofautorefreshstart): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration-properties"></a>

`AutoRefreshFrequencyInSeconds`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshfrequencyinseconds"></a>
The frequency, in seconds, at which the refreshable clone is automatically refreshed.
*Required*: No
*Type*: Integer
*Minimum*: `3600`
*Maximum*: `604800`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`AutoRefreshPointLagInSeconds`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshpointlaginseconds"></a>
The time lag, in seconds, between the refreshable clone and its source database.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `604800`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CloneType`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-clonetype"></a>
The type of clone to create.
*Required*: No
*Type*: String
*Allowed values*: `FULL | METADATA | PARTIAL`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`OpenMode`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-openmode"></a>
The mode in which to open the refreshable clone, either read-only or read/write.
*Required*: No
*Type*: String
*Allowed values*: `READ_ONLY | READ_WRITE`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RefreshableMode`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-refreshablemode"></a>
The refresh mode of the refreshable clone, either automatic or manual.
*Required*: No
*Type*: String
*Allowed values*: `AUTOMATIC | MANUAL`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SourceAutonomousDatabaseId`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-sourceautonomousdatabaseid"></a>
The unique identifier of the source Autonomous Database to create the refreshable clone from.
*Required*: Yes
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`TimeOfAutoRefreshStart`  <a name="cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-timeofautorefreshstart"></a>
The date and time at which the automatic refresh of the refreshable clone starts.
*Required*: No
*Type*: String
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
