---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-ecr-publicpremiumrepository.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ECR::PublicPremiumRepository

<a name="aws-resource-ecr-publicpremiumrepository-description"></a>The `AWS::ECR::PublicPremiumRepository` resource Property description not available. for ECR.

## Syntax
<a name="aws-resource-ecr-publicpremiumrepository-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-ecr-publicpremiumrepository-syntax.json"></a>

```json
{
  "Type" : "AWS::ECR::PublicPremiumRepository",
  "Properties" : {
      "[MarketplaceProducts](#cfn-ecr-publicpremiumrepository-marketplaceproducts)" : {{[ String, ... ]}},
      "[RepositoryCatalogData](#cfn-ecr-publicpremiumrepository-repositorycatalogdata)" : {{RepositoryCatalogData}},
      "[RepositoryName](#cfn-ecr-publicpremiumrepository-repositoryname)" : {{String}},
      "[RepositoryPolicyText](#cfn-ecr-publicpremiumrepository-repositorypolicytext)" : {{Json}},
      "[State](#cfn-ecr-publicpremiumrepository-state)" : {{String}},
      "[Tags](#cfn-ecr-publicpremiumrepository-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-ecr-publicpremiumrepository-syntax.yaml"></a>

```yaml
Type: AWS::ECR::PublicPremiumRepository
Properties:
  [MarketplaceProducts](#cfn-ecr-publicpremiumrepository-marketplaceproducts): {{
    - String}}
  [RepositoryCatalogData](#cfn-ecr-publicpremiumrepository-repositorycatalogdata): {{
    RepositoryCatalogData}}
  [RepositoryName](#cfn-ecr-publicpremiumrepository-repositoryname): {{String}}
  [RepositoryPolicyText](#cfn-ecr-publicpremiumrepository-repositorypolicytext): {{Json}}
  [State](#cfn-ecr-publicpremiumrepository-state): {{String}}
  [Tags](#cfn-ecr-publicpremiumrepository-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-ecr-publicpremiumrepository-properties"></a>

`MarketplaceProducts`  <a name="cfn-ecr-publicpremiumrepository-marketplaceproducts"></a>
Property description not available.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `5`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RepositoryCatalogData`  <a name="cfn-ecr-publicpremiumrepository-repositorycatalogdata"></a>
Property description not available.
*Required*: No
*Type*: [RepositoryCatalogData](aws-properties-ecr-publicpremiumrepository-repositorycatalogdata.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RepositoryName`  <a name="cfn-ecr-publicpremiumrepository-repositoryname"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^(?=.{2,205}$)[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*$`
*Minimum*: `2`
*Maximum*: `205`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RepositoryPolicyText`  <a name="cfn-ecr-publicpremiumrepository-repositorypolicytext"></a>
Property description not available.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`State`  <a name="cfn-ecr-publicpremiumrepository-state"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `DRAFT | AVAILABLE | HIDDEN`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-ecr-publicpremiumrepository-tags"></a>
Property description not available.
*Required*: No
*Type*: Array of [Tag](aws-properties-ecr-publicpremiumrepository-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-ecr-publicpremiumrepository-return-values"></a>

### Ref
<a name="aws-resource-ecr-publicpremiumrepository-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-ecr-publicpremiumrepository-return-values-fn--getatt"></a>

####
<a name="aws-resource-ecr-publicpremiumrepository-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
Property description not available.

`RepositoryUri`  <a name="RepositoryUri-fn::getatt"></a>
Property description not available.
