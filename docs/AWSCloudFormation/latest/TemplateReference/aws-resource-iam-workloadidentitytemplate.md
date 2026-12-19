---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-workloadidentitytemplate.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::WorkloadIdentityTemplate

Creates a workload identity template under a workload identity provider.

The operation accepts two mutually exclusive modes, and the member you supply decides which one you are in. `TemplateDefinition` puts the request in template definition mode, and `PathPattern` puts it in direct authoring mode.

Use template definition mode when a service-owned definition already covers the workload you are onboarding. IAM then renders the pattern and the attestation policy for you, so there is less to get wrong. Use direct authoring mode when no definition covers your case, or when you need a pattern or an attestation policy that the available definitions do not offer.
+ **Template definition mode** – You name a service-owned definition through `TemplateDefinition` and supply only the values that definition leaves open. [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html) carries which values a given definition leaves open and the name it gives each one. IAM renders `PathPattern` and `AttestationPolicy` from the definition, so you author neither. In this mode, `Tags` is the only other request parameter you can supply.
+ **Direct authoring mode** – You must supply `Name`, `WorkloadIdentityProviderArn` and `PathPattern` yourself, and you can supply `Description`, `PathPrefix`, `AttestationPolicy` and `Tags`.

Because the two modes make different members mandatory, no member of this request is unconditionally required, and every parameter below therefore reads `Required: No`. The per-mode rules are what govern. `TemplateDefinition` is required in template definition mode and forbidden in direct authoring mode. `Name`, `WorkloadIdentityProviderArn` and `PathPattern` are required in direct authoring mode and forbidden in template definition mode, where IAM renders all three from the definition.

`AttestationPolicy` is optional on this operation. A policy supplied here is equivalent to one supplied later by [PutWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutWorkloadIdentityTemplateAttestationPolicy.html), and a template created without one admits nothing until a policy is set.

## Syntax
<a name="aws-resource-iam-workloadidentitytemplate-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-iam-workloadidentitytemplate-syntax.json"></a>

```json
{
  "Type" : "AWS::IAM::WorkloadIdentityTemplate",
  "Properties" : {
      "[AttestationPolicy](#cfn-iam-workloadidentitytemplate-attestationpolicy)" : {{Json}},
      "[Description](#cfn-iam-workloadidentitytemplate-description)" : {{String}},
      "[Name](#cfn-iam-workloadidentitytemplate-name)" : {{String}},
      "[PathPattern](#cfn-iam-workloadidentitytemplate-pathpattern)" : {{String}},
      "[PathPrefix](#cfn-iam-workloadidentitytemplate-pathprefix)" : {{String}},
      "[ResourceScope](#cfn-iam-workloadidentitytemplate-resourcescope)" : {{String}},
      "[Tags](#cfn-iam-workloadidentitytemplate-tags)" : {{[ Tag, ... ]}},
      "[TemplateDefinition](#cfn-iam-workloadidentitytemplate-templatedefinition)" : {{TemplateDefinition}},
      "[WorkloadIdentityProviderArn](#cfn-iam-workloadidentitytemplate-workloadidentityproviderarn)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-iam-workloadidentitytemplate-syntax.yaml"></a>

```yaml
Type: AWS::IAM::WorkloadIdentityTemplate
Properties:
  [AttestationPolicy](#cfn-iam-workloadidentitytemplate-attestationpolicy): {{Json}}
  [Description](#cfn-iam-workloadidentitytemplate-description): {{String}}
  [Name](#cfn-iam-workloadidentitytemplate-name): {{String}}
  [PathPattern](#cfn-iam-workloadidentitytemplate-pathpattern): {{String}}
  [PathPrefix](#cfn-iam-workloadidentitytemplate-pathprefix): {{String}}
  [ResourceScope](#cfn-iam-workloadidentitytemplate-resourcescope): {{String}}
  [Tags](#cfn-iam-workloadidentitytemplate-tags): {{
    - Tag}}
  [TemplateDefinition](#cfn-iam-workloadidentitytemplate-templatedefinition): {{
    TemplateDefinition}}
  [WorkloadIdentityProviderArn](#cfn-iam-workloadidentitytemplate-workloadidentityproviderarn): {{String}}
```

## Properties
<a name="aws-resource-iam-workloadidentitytemplate-properties"></a>

`AttestationPolicy`  <a name="cfn-iam-workloadidentitytemplate-attestationpolicy"></a>
The attestation policy that decides which workloads can be attested through the template. A policy supplied here is equivalent to one supplied later by [PutWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutWorkloadIdentityTemplateAttestationPolicy.html).
Forbidden in template definition mode, where the service renders the policy from the definition.
*Required*: No
*Type*: Json
*Pattern*: `[\u0009\u000A\u000D\u0020-\u00FF]+`
*Minimum*: `1`
*Maximum*: `131072`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Description`  <a name="cfn-iam-workloadidentitytemplate-description"></a>
A description of the template. If you omit it, the template carries no description and responses omit the `Description` element.
Forbidden in template definition mode.
*Required*: No
*Type*: String
*Pattern*: `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$`
*Maximum*: `1000`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Name`  <a name="cfn-iam-workloadidentitytemplate-name"></a>
The name of the template. It is the leaf of the template's own resource ARN and it does not appear in any rendered identifier.
Required in direct authoring mode, and forbidden in template definition mode.
*Required*: No
*Type*: String
*Pattern*: `^[A-Za-z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`PathPattern`  <a name="cfn-iam-workloadidentitytemplate-pathpattern"></a>
The pattern that workload identifiers are rendered from. For the pattern grammar, and for the checks the regular expression cannot express, see [WorkloadIdentityTemplatePathPatternType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplatePathPatternType.html).
Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition.
*Required*: No
*Type*: String
*Pattern*: `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}|(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}|(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+))*$`
*Minimum*: `3`
*Maximum*: `16384`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`PathPrefix`  <a name="cfn-iam-workloadidentitytemplate-pathprefix"></a>
The namespace between the provider's naming root and the rendered pattern. Segments only, with no leading slash, no trailing slash and no empty segment.
Forbidden in template definition mode.
*Required*: No
*Type*: String
*Pattern*: `^(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/|$))[A-Za-z0-9._-]+)*$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ResourceScope`  <a name="cfn-iam-workloadidentitytemplate-resourcescope"></a>
The scope the template is created at. An `ORGANIZATION`-scoped template belongs to your organization. If you do not include this parameter, it defaults to `ACCOUNT`.
An `ORGANIZATION`-scoped template must reference an organization-scoped provider. An `ACCOUNT`-scoped template can reference an account-scoped provider in your account or an organization-scoped provider in your organization.
Forbidden in template definition mode.
*Required*: No
*Type*: String
*Allowed values*: `ACCOUNT | ORGANIZATION`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-iam-workloadidentitytemplate-tags"></a>
A list of tags that you want to attach to the new template. Each tag consists of a key name and an associated value. Tag keys are case sensitive, and two tag keys that differ only in case are rejected with `InvalidInputException`. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *IAM User Guide*.
`Tags` is accepted in both modes. A template definition never carries tags of its own.
If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created.
*Required*: No
*Type*: Array of [Tag](aws-properties-iam-workloadidentitytemplate-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TemplateDefinition`  <a name="cfn-iam-workloadidentitytemplate-templatedefinition"></a>
The service-owned definition to render the template from, carrying only the values that definition leaves open. For the values a definition leaves open and the name of each, see [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html).
Supplying this parameter selects template definition mode. It is forbidden in direct authoring mode.
*Required*: No
*Type*: [TemplateDefinition](aws-properties-iam-workloadidentitytemplate-templatedefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`WorkloadIdentityProviderArn`  <a name="cfn-iam-workloadidentitytemplate-workloadidentityproviderarn"></a>
The Amazon Resource Name (ARN) of the workload identity provider to create the template under.
Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition.
*Required*: No
*Type*: String
*Pattern*: `^arn:aws(?:-[a-z]+)*:iam::(?:[0-9]{12}|o-[a-z0-9]{10,32}):workload-identity-provider/[A-Za-z0-9_.-]{1,128}$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-iam-workloadidentitytemplate-return-values"></a>

### Ref
<a name="aws-resource-iam-workloadidentitytemplate-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-iam-workloadidentitytemplate-return-values-fn--getatt"></a>

####
<a name="aws-resource-iam-workloadidentitytemplate-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The template's own Amazon Resource Name (ARN). `Name` is its leaf. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the *AWS General Reference*.
For an `ORGANIZATION`-scoped template, the account segment of the ARN is the organization ID, for example `arn:aws:iam::o-abc123def4:workload-identity-template/PaymentsFleet`.
