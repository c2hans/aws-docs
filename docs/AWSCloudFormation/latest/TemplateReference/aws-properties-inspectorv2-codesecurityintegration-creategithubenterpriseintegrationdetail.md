---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::CodeSecurityIntegration CreateGitHubEnterpriseIntegrationDetail

<a name="aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-description"></a>The `CreateGitHubEnterpriseIntegrationDetail` property type specifies Property description not available. for an [AWS::InspectorV2::CodeSecurityIntegration](aws-resource-inspectorv2-codesecurityintegration.md).

## Syntax
<a name="aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-syntax.json"></a>

```json
{
  "[instanceUrl](#cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-instanceurl)" : {{String}},
  "[vpcConfiguration](#cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-vpcconfiguration)" : {{CodeSecurityIntegrationVpcConfiguration}}
}
```

### YAML
<a name="aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-syntax.yaml"></a>

```yaml
  [instanceUrl](#cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-instanceurl): {{String}}
  [vpcConfiguration](#cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-vpcconfiguration): {{
    CodeSecurityIntegrationVpcConfiguration}}
```

## Properties
<a name="aws-properties-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-properties"></a>

`instanceUrl`  <a name="cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-instanceurl"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^https://[-a-zA-Z0-9()@:%_+.~#?&//=]{1,1024}$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`vpcConfiguration`  <a name="cfn-inspectorv2-codesecurityintegration-creategithubenterpriseintegrationdetail-vpcconfiguration"></a>
Property description not available.
*Required*: No
*Type*: [CodeSecurityIntegrationVpcConfiguration](aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
