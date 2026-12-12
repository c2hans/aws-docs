---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-datazone-policygrant-projectpolicygrantprincipal.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DataZone::PolicyGrant ProjectPolicyGrantPrincipal

The project policy grant principal.

## Syntax
<a name="aws-properties-datazone-policygrant-projectpolicygrantprincipal-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-datazone-policygrant-projectpolicygrantprincipal-syntax.json"></a>

```json
{
  "[ProjectDesignation](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectdesignation)" : {{String}},
  "[ProjectGrantFilter](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectgrantfilter)" : {{ProjectGrantFilter}},
  "[ProjectIdentifier](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectidentifier)" : {{String}},
  "[UserCreatedDesignationId](#cfn-datazone-policygrant-projectpolicygrantprincipal-usercreateddesignationid)" : {{String}}
}
```

### YAML
<a name="aws-properties-datazone-policygrant-projectpolicygrantprincipal-syntax.yaml"></a>

```yaml
  [ProjectDesignation](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectdesignation): {{String}}
  [ProjectGrantFilter](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectgrantfilter): {{
    ProjectGrantFilter}}
  [ProjectIdentifier](#cfn-datazone-policygrant-projectpolicygrantprincipal-projectidentifier): {{String}}
  [UserCreatedDesignationId](#cfn-datazone-policygrant-projectpolicygrantprincipal-usercreateddesignationid): {{String}}
```

## Properties
<a name="aws-properties-datazone-policygrant-projectpolicygrantprincipal-properties"></a>

`ProjectDesignation`  <a name="cfn-datazone-policygrant-projectpolicygrantprincipal-projectdesignation"></a>
The project designation of the project policy grant principal.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]{1,36}$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ProjectGrantFilter`  <a name="cfn-datazone-policygrant-projectpolicygrantprincipal-projectgrantfilter"></a>
The project grant filter of the project policy grant principal.
*Required*: No
*Type*: [ProjectGrantFilter](aws-properties-datazone-policygrant-projectgrantfilter.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ProjectIdentifier`  <a name="cfn-datazone-policygrant-projectpolicygrantprincipal-projectidentifier"></a>
The project ID of the project policy grant principal.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]{1,36}$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`UserCreatedDesignationId`  <a name="cfn-datazone-policygrant-projectpolicygrantprincipal-usercreateddesignationid"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]{1,36}$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
