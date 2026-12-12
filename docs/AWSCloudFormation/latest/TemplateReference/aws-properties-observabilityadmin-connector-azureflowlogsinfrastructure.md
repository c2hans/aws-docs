---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureFlowLogsInfrastructure

The location of your Flow Logs: your existing Storage Accounts, or Storage Accounts that the setup creates. Specify one.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure-syntax.json"></a>

```json
{
  "[AwsManaged](#cfn-observabilityadmin-connector-azureflowlogsinfrastructure-awsmanaged)" : {{AwsManaged}},
  "[CustomerManaged](#cfn-observabilityadmin-connector-azureflowlogsinfrastructure-customermanaged)" : {{CustomerManaged}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure-syntax.yaml"></a>

```yaml
  [AwsManaged](#cfn-observabilityadmin-connector-azureflowlogsinfrastructure-awsmanaged): {{
    AwsManaged}}
  [CustomerManaged](#cfn-observabilityadmin-connector-azureflowlogsinfrastructure-customermanaged): {{
    CustomerManaged}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure-properties"></a>

`AwsManaged`  <a name="cfn-observabilityadmin-connector-azureflowlogsinfrastructure-awsmanaged"></a>
Create one Storage Account in each Azure Region that ingests Flow Logs, in the subscription specified by `SubscriptionId`.
*Required*: No
*Type*: [AwsManaged](aws-properties-observabilityadmin-connector-awsmanaged.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CustomerManaged`  <a name="cfn-observabilityadmin-connector-azureflowlogsinfrastructure-customermanaged"></a>
Use your existing Storage Accounts that already store Flow Logs.
*Required*: No
*Type*: [CustomerManaged](aws-properties-observabilityadmin-connector-customermanaged.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
