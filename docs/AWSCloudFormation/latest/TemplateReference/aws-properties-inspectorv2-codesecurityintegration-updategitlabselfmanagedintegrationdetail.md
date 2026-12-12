---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::CodeSecurityIntegration UpdateGitLabSelfManagedIntegrationDetail

Contains details required to update an integration with a self-managed GitLab instance.

## Syntax
<a name="aws-properties-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-syntax.json"></a>

```json
{
  "[authCode](#cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-authcode)" : {{String}},
  "[stateToken](#cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-statetoken)" : {{String}}
}
```

### YAML
<a name="aws-properties-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-syntax.yaml"></a>

```yaml
  [authCode](#cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-authcode): {{String}}
  [stateToken](#cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-statetoken): {{String}}
```

## Properties
<a name="aws-properties-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-properties"></a>

`authCode`  <a name="cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-authcode"></a>
The authorization code received from the self-managed GitLab instance to update the integration.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`stateToken`  <a name="cfn-inspectorv2-codesecurityintegration-updategitlabselfmanagedintegrationdetail-statetoken"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^[A-Za-z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
