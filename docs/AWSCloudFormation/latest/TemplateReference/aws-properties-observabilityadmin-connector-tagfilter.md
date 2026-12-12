---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-tagfilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector TagFilter

A tag filter. A resource matches only if it has the tag. Filters for different tag keys must all match; for one tag key, any of the values can match.

## Syntax
<a name="aws-properties-observabilityadmin-connector-tagfilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-tagfilter-syntax.json"></a>

```json
{
  "[Key](#cfn-observabilityadmin-connector-tagfilter-key)" : {{String}},
  "[Values](#cfn-observabilityadmin-connector-tagfilter-values)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-tagfilter-syntax.yaml"></a>

```yaml
  [Key](#cfn-observabilityadmin-connector-tagfilter-key): {{String}}
  [Values](#cfn-observabilityadmin-connector-tagfilter-values): {{
    - String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-tagfilter-properties"></a>

`Key`  <a name="cfn-observabilityadmin-connector-tagfilter-key"></a>
The tag key. Up to 512 characters. The characters < > % & \\ ? / $ { } ' " ` and control characters aren't allowed.
*Required*: Yes
*Type*: String
*Pattern*: `^[^<>%&\\?/${}'"`\u0000-\u001F\u007F]+$`
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Values`  <a name="cfn-observabilityadmin-connector-tagfilter-values"></a>
The tag values to match. A resource matches if it has any of these values for the tag key.
*Required*: Yes
*Type*: Array of String
*Minimum*: `0 | 1`
*Maximum*: `256 | 50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
