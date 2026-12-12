---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-eventsv2-eventsource-logconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::EventsV2::EventSource LogConfiguration

Log settings for the webhook requests an event source receives.

## Syntax
<a name="aws-properties-eventsv2-eventsource-logconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-eventsv2-eventsource-logconfiguration-syntax.json"></a>

```json
{
  "[IncludePayload](#cfn-eventsv2-eventsource-logconfiguration-includepayload)" : {{String}},
  "[Level](#cfn-eventsv2-eventsource-logconfiguration-level)" : {{String}}
}
```

### YAML
<a name="aws-properties-eventsv2-eventsource-logconfiguration-syntax.yaml"></a>

```yaml
  [IncludePayload](#cfn-eventsv2-eventsource-logconfiguration-includepayload): {{String}}
  [Level](#cfn-eventsv2-eventsource-logconfiguration-level): {{String}}
```

## Properties
<a name="aws-properties-eventsv2-eventsource-logconfiguration-properties"></a>

`IncludePayload`  <a name="cfn-eventsv2-eventsource-logconfiguration-includepayload"></a>
Specifies whether the webhook request payload is included in emitted log records.
Valid values: - FULL - The payload is included in every emitted record. - ON\_ERROR\_ONLY - The payload is included only in error records.
If you do not specify a value, EventBridge uses ON\_ERROR\_ONLY.
*Required*: No
*Type*: String
*Allowed values*: `FULL | ON_ERROR_ONLY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Level`  <a name="cfn-eventsv2-eventsource-logconfiguration-level"></a>
The minimum level of the log records EventBridge emits.
Valid values: - OFF - No log records are emitted. - ERROR - Only error records are emitted. - INFO - Error and informational records are emitted.
If you do not specify a level, EventBridge uses OFF.
*Required*: No
*Type*: String
*Allowed values*: `OFF | ERROR | INFO`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
