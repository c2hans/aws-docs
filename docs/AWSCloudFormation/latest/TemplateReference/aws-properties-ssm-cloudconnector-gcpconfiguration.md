---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ssm-cloudconnector-gcpconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SSM::CloudConnector GcpConfiguration

The access details and targets for connecting to a Google Cloud Platform (GCP) environment, including the workload identity pool provider and service account used for authentication and the projects to target.

## Syntax
<a name="aws-properties-ssm-cloudconnector-gcpconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ssm-cloudconnector-gcpconfiguration-syntax.json"></a>

```json
{
  "[OrganizationId](#cfn-ssm-cloudconnector-gcpconfiguration-organizationid)" : {{String}},
  "[ServiceAccountEmail](#cfn-ssm-cloudconnector-gcpconfiguration-serviceaccountemail)" : {{String}},
  "[Targets](#cfn-ssm-cloudconnector-gcpconfiguration-targets)" : {{GcpConfigurationTargets}},
  "[WorkloadIdentityPoolProvider](#cfn-ssm-cloudconnector-gcpconfiguration-workloadidentitypoolprovider)" : {{String}}
}
```

### YAML
<a name="aws-properties-ssm-cloudconnector-gcpconfiguration-syntax.yaml"></a>

```yaml
  [OrganizationId](#cfn-ssm-cloudconnector-gcpconfiguration-organizationid): {{String}}
  [ServiceAccountEmail](#cfn-ssm-cloudconnector-gcpconfiguration-serviceaccountemail): {{String}}
  [Targets](#cfn-ssm-cloudconnector-gcpconfiguration-targets): {{
    GcpConfigurationTargets}}
  [WorkloadIdentityPoolProvider](#cfn-ssm-cloudconnector-gcpconfiguration-workloadidentitypoolprovider): {{String}}
```

## Properties
<a name="aws-properties-ssm-cloudconnector-gcpconfiguration-properties"></a>

`OrganizationId`  <a name="cfn-ssm-cloudconnector-gcpconfiguration-organizationid"></a>
The ID of the GCP organization.
*Required*: No
*Type*: String
*Pattern*: `^[1-9][0-9]{0,18}$`
*Minimum*: `1`
*Maximum*: `19`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ServiceAccountEmail`  <a name="cfn-ssm-cloudconnector-gcpconfiguration-serviceaccountemail"></a>
The email address of the GCP service account used for authentication.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z][a-z0-9\-]*[a-z0-9]@[a-z][a-z0-9\-]*[a-z0-9]\.iam\.gserviceaccount\.com$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Targets`  <a name="cfn-ssm-cloudconnector-gcpconfiguration-targets"></a>
The target GCP projects for the cloud connector.
*Required*: No
*Type*: [GcpConfigurationTargets](aws-properties-ssm-cloudconnector-gcpconfigurationtargets.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WorkloadIdentityPoolProvider`  <a name="cfn-ssm-cloudconnector-gcpconfiguration-workloadidentitypoolprovider"></a>
The full resource name of the GCP workload identity pool provider used for authentication.
*Required*: Yes
*Type*: String
*Pattern*: `^projects/[1-9][0-9]{0,18}/locations/global/workloadIdentityPools/[a-z0-9-]{4,32}/providers/[a-z0-9-]{4,32}$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
