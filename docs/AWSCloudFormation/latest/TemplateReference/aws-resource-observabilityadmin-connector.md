---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-observabilityadmin-connector.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector

A connector to a third-party cloud provider.

## Syntax
<a name="aws-resource-observabilityadmin-connector-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-observabilityadmin-connector-syntax.json"></a>

```json
{
  "Type" : "AWS::ObservabilityAdmin::Connector",
  "Properties" : {
      "[ConnectorConfiguration](#cfn-observabilityadmin-connector-connectorconfiguration)" : {{ConnectorConfiguration}},
      "[Name](#cfn-observabilityadmin-connector-name)" : {{String}},
      "[RoleArn](#cfn-observabilityadmin-connector-rolearn)" : {{String}},
      "[Tags](#cfn-observabilityadmin-connector-tags)" : {{[ Tag, ... ]}},
      "[TelemetryManifest](#cfn-observabilityadmin-connector-telemetrymanifest)" : {{TelemetryManifest}}
    }
}
```

### YAML
<a name="aws-resource-observabilityadmin-connector-syntax.yaml"></a>

```yaml
Type: AWS::ObservabilityAdmin::Connector
Properties:
  [ConnectorConfiguration](#cfn-observabilityadmin-connector-connectorconfiguration): {{
    ConnectorConfiguration}}
  [Name](#cfn-observabilityadmin-connector-name): {{String}}
  [RoleArn](#cfn-observabilityadmin-connector-rolearn): {{String}}
  [Tags](#cfn-observabilityadmin-connector-tags): {{
    - Tag}}
  [TelemetryManifest](#cfn-observabilityadmin-connector-telemetrymanifest): {{
    TelemetryManifest}}
```

## Properties
<a name="aws-resource-observabilityadmin-connector-properties"></a>

`ConnectorConfiguration`  <a name="cfn-observabilityadmin-connector-connectorconfiguration"></a>
The configuration for connecting to the third-party cloud provider.
*Required*: Yes
*Type*: [ConnectorConfiguration](aws-properties-observabilityadmin-connector-connectorconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Name`  <a name="cfn-observabilityadmin-connector-name"></a>
The name of the connector.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z][a-zA-Z0-9\-_.]*$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RoleArn`  <a name="cfn-observabilityadmin-connector-rolearn"></a>
The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that CloudWatch assumes to obtain credentials for the third-party cloud provider.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$`
*Minimum*: `20`
*Maximum*: `1011`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-observabilityadmin-connector-tags"></a>
Property description not available.
*Required*: No
*Type*: Array of [Tag](aws-properties-observabilityadmin-connector-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TelemetryManifest`  <a name="cfn-observabilityadmin-connector-telemetrymanifest"></a>
Declares which resources in a cloud provider to collect telemetry from and which telemetry types to collect.
*Required*: No
*Type*: [TelemetryManifest](aws-properties-observabilityadmin-connector-telemetrymanifest.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-observabilityadmin-connector-return-values"></a>

### Ref
<a name="aws-resource-observabilityadmin-connector-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-observabilityadmin-connector-return-values-fn--getatt"></a>

####
<a name="aws-resource-observabilityadmin-connector-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the connector.

`Provider`  <a name="Provider-fn::getatt"></a>
The cloud provider that the connector connects to.
