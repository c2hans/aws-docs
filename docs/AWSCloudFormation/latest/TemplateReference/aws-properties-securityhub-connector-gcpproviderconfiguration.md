---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-securityhub-connector-gcpproviderconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SecurityHub::Connector GcpProviderConfiguration

The configuration for connecting to a GCP environment.

## Syntax
<a name="aws-properties-securityhub-connector-gcpproviderconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-securityhub-connector-gcpproviderconfiguration-syntax.json"></a>

```json
{
  "[AWSConfigConnectorArn](#cfn-securityhub-connector-gcpproviderconfiguration-awsconfigconnectorarn)" : {{String}},
  "[GCPRegions](#cfn-securityhub-connector-gcpproviderconfiguration-gcpregions)" : {{[ String, ... ]}},
  "[ScopeConfiguration](#cfn-securityhub-connector-gcpproviderconfiguration-scopeconfiguration)" : {{GcpScopeConfiguration}}
}
```

### YAML
<a name="aws-properties-securityhub-connector-gcpproviderconfiguration-syntax.yaml"></a>

```yaml
  [AWSConfigConnectorArn](#cfn-securityhub-connector-gcpproviderconfiguration-awsconfigconnectorarn): {{String}}
  [GCPRegions](#cfn-securityhub-connector-gcpproviderconfiguration-gcpregions): {{
    - String}}
  [ScopeConfiguration](#cfn-securityhub-connector-gcpproviderconfiguration-scopeconfiguration): {{
    GcpScopeConfiguration}}
```

## Properties
<a name="aws-properties-securityhub-connector-gcpproviderconfiguration-properties"></a>

`AWSConfigConnectorArn`  <a name="cfn-securityhub-connector-gcpproviderconfiguration-awsconfigconnectorarn"></a>
The ARN of the multi-cloud configuration connector used to establish the connection to GCP.
*Required*: Yes
*Type*: String
*Pattern*: `.*\S.*`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GCPRegions`  <a name="cfn-securityhub-connector-gcpproviderconfiguration-gcpregions"></a>
The list of GCP regions to monitor.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ScopeConfiguration`  <a name="cfn-securityhub-connector-gcpproviderconfiguration-scopeconfiguration"></a>
The scope configuration that defines which GCP resources are monitored.
*Required*: Yes
*Type*: [GcpScopeConfiguration](aws-properties-securityhub-connector-gcpscopeconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
