---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-workloadidentitytemplate-templatedefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityTemplate TemplateDefinition

<a name="aws-properties-iam-workloadidentitytemplate-templatedefinition-description"></a>The `TemplateDefinition` property type specifies Property description not available. for an [AWS::IAM::WorkloadIdentityTemplate](aws-resource-iam-workloadidentitytemplate.md).

## Syntax
<a name="aws-properties-iam-workloadidentitytemplate-templatedefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-workloadidentitytemplate-templatedefinition-syntax.json"></a>

```json
{
  "[ReplacementValues](#cfn-iam-workloadidentitytemplate-templatedefinition-replacementvalues)" : {{{{{Key}}: {{Value}}, ...}}},
  "[TemplateDefinitionArn](#cfn-iam-workloadidentitytemplate-templatedefinition-templatedefinitionarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-iam-workloadidentitytemplate-templatedefinition-syntax.yaml"></a>

```yaml
  [ReplacementValues](#cfn-iam-workloadidentitytemplate-templatedefinition-replacementvalues): {{
    {{Key}}: {{Value}}}}
  [TemplateDefinitionArn](#cfn-iam-workloadidentitytemplate-templatedefinition-templatedefinitionarn): {{String}}
```

## Properties
<a name="aws-properties-iam-workloadidentitytemplate-templatedefinition-properties"></a>

`ReplacementValues`  <a name="cfn-iam-workloadidentitytemplate-templatedefinition-replacementvalues"></a>
Property description not available.
*Required*: Yes
*Type*: Object of Object
*Pattern*: `^.*$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`TemplateDefinitionArn`  <a name="cfn-iam-workloadidentitytemplate-templatedefinition-templatedefinitionarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws(?:-[a-z]+)*:iam::aws:workload-identity-template-definition/[A-Za-z0-9._/-]+:[0-9]+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
