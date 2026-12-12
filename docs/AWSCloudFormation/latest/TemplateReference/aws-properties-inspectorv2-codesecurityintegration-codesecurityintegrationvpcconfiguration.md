---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::CodeSecurityIntegration CodeSecurityIntegrationVpcConfiguration

<a name="aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-description"></a>The `CodeSecurityIntegrationVpcConfiguration` property type specifies Property description not available. for an [AWS::InspectorV2::CodeSecurityIntegration](aws-resource-inspectorv2-codesecurityintegration.md).

## Syntax
<a name="aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-syntax.json"></a>

```json
{
  "[codeConnectionsHostArn](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-codeconnectionshostarn)" : {{String}},
  "[securityGroups](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-securitygroups)" : {{[ String, ... ]}},
  "[subnetIds](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-subnetids)" : {{[ String, ... ]}},
  "[tlsCertificate](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-tlscertificate)" : {{String}},
  "[vpcEndpointId](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcendpointid)" : {{String}},
  "[vpcId](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcid)" : {{String}}
}
```

### YAML
<a name="aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-syntax.yaml"></a>

```yaml
  [codeConnectionsHostArn](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-codeconnectionshostarn): {{String}}
  [securityGroups](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-securitygroups): {{
    - String}}
  [subnetIds](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-subnetids): {{
    - String}}
  [tlsCertificate](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-tlscertificate): {{String}}
  [vpcEndpointId](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcendpointid): {{String}}
  [vpcId](#cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcid): {{String}}
```

## Properties
<a name="aws-properties-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-properties"></a>

`codeConnectionsHostArn`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-codeconnectionshostarn"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^arn:aws(-[\w]+)*:(codestar-connections|codeconnections):.+:[0-9]{12}:host\/.+$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`securityGroups`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-securitygroups"></a>
Property description not available.
*Required*: No
*Type*: Array of String
*Maximum*: `5`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`subnetIds`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-subnetids"></a>
Property description not available.
*Required*: No
*Type*: Array of String
*Maximum*: `16`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`tlsCertificate`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-tlscertificate"></a>
Property description not available.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `16384`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`vpcEndpointId`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcendpointid"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^vpce-[0-9a-f]{8}([0-9a-f]{9})?$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`vpcId`  <a name="cfn-inspectorv2-codesecurityintegration-codesecurityintegrationvpcconfiguration-vpcid"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^vpc-([a-z0-9]{8}|[a-z0-9]{17})$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
