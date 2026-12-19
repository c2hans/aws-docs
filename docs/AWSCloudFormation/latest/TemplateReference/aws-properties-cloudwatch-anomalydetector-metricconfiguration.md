---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-anomalydetector-metricconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::AnomalyDetector MetricConfiguration

<a name="aws-properties-cloudwatch-anomalydetector-metricconfiguration-description"></a>The `MetricConfiguration` property type specifies Property description not available. for an [AWS::CloudWatch::AnomalyDetector](aws-resource-cloudwatch-anomalydetector.md).

## Syntax
<a name="aws-properties-cloudwatch-anomalydetector-metricconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-anomalydetector-metricconfiguration-syntax.json"></a>

```json
{
  "[AdaptationSpeed](#cfn-cloudwatch-anomalydetector-metricconfiguration-adaptationspeed)" : {{String}},
  "[ExcludedTimeRanges](#cfn-cloudwatch-anomalydetector-metricconfiguration-excludedtimeranges)" : {{[ Range, ... ]}},
  "[MetricTimeZone](#cfn-cloudwatch-anomalydetector-metricconfiguration-metrictimezone)" : {{String}},
  "[OutlierFilteringStrength](#cfn-cloudwatch-anomalydetector-metricconfiguration-outlierfilteringstrength)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudwatch-anomalydetector-metricconfiguration-syntax.yaml"></a>

```yaml
  [AdaptationSpeed](#cfn-cloudwatch-anomalydetector-metricconfiguration-adaptationspeed): {{String}}
  [ExcludedTimeRanges](#cfn-cloudwatch-anomalydetector-metricconfiguration-excludedtimeranges): {{
    - Range}}
  [MetricTimeZone](#cfn-cloudwatch-anomalydetector-metricconfiguration-metrictimezone): {{String}}
  [OutlierFilteringStrength](#cfn-cloudwatch-anomalydetector-metricconfiguration-outlierfilteringstrength): {{String}}
```

## Properties
<a name="aws-properties-cloudwatch-anomalydetector-metricconfiguration-properties"></a>

`AdaptationSpeed`  <a name="cfn-cloudwatch-anomalydetector-metricconfiguration-adaptationspeed"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `FAST | NORMAL | SLOW`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ExcludedTimeRanges`  <a name="cfn-cloudwatch-anomalydetector-metricconfiguration-excludedtimeranges"></a>
Property description not available.
*Required*: No
*Type*: Array of [Range](aws-properties-cloudwatch-anomalydetector-range.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MetricTimeZone`  <a name="cfn-cloudwatch-anomalydetector-metricconfiguration-metrictimezone"></a>
Property description not available.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OutlierFilteringStrength`  <a name="cfn-cloudwatch-anomalydetector-metricconfiguration-outlierfilteringstrength"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `MINIMAL | MODERATE | STRICT`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
