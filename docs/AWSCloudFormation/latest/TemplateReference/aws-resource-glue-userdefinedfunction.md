---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-glue-userdefinedfunction.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Glue::UserDefinedFunction

Represents the equivalent of a Hive user-defined function (`UDF`) definition.

## Syntax
<a name="aws-resource-glue-userdefinedfunction-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-glue-userdefinedfunction-syntax.json"></a>

```json
{
  "Type" : "AWS::Glue::UserDefinedFunction",
  "Properties" : {
      "[ArtifactLocation](#cfn-glue-userdefinedfunction-artifactlocation)" : {{String}},
      "[ClassName](#cfn-glue-userdefinedfunction-classname)" : {{String}},
      "[DatabaseName](#cfn-glue-userdefinedfunction-databasename)" : {{String}},
      "[FunctionName](#cfn-glue-userdefinedfunction-functionname)" : {{String}},
      "[FunctionType](#cfn-glue-userdefinedfunction-functiontype)" : {{String}},
      "[GovernanceMode](#cfn-glue-userdefinedfunction-governancemode)" : {{String}},
      "[OwnerName](#cfn-glue-userdefinedfunction-ownername)" : {{String}},
      "[OwnerType](#cfn-glue-userdefinedfunction-ownertype)" : {{String}},
      "[ResourceUris](#cfn-glue-userdefinedfunction-resourceuris)" : {{[ ResourceUri, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-glue-userdefinedfunction-syntax.yaml"></a>

```yaml
Type: AWS::Glue::UserDefinedFunction
Properties:
  [ArtifactLocation](#cfn-glue-userdefinedfunction-artifactlocation): {{String}}
  [ClassName](#cfn-glue-userdefinedfunction-classname): {{String}}
  [DatabaseName](#cfn-glue-userdefinedfunction-databasename): {{String}}
  [FunctionName](#cfn-glue-userdefinedfunction-functionname): {{String}}
  [FunctionType](#cfn-glue-userdefinedfunction-functiontype): {{String}}
  [GovernanceMode](#cfn-glue-userdefinedfunction-governancemode): {{String}}
  [OwnerName](#cfn-glue-userdefinedfunction-ownername): {{String}}
  [OwnerType](#cfn-glue-userdefinedfunction-ownertype): {{String}}
  [ResourceUris](#cfn-glue-userdefinedfunction-resourceuris): {{
    - ResourceUri}}
```

## Properties
<a name="aws-resource-glue-userdefinedfunction-properties"></a>

`ArtifactLocation`  <a name="cfn-glue-userdefinedfunction-artifactlocation"></a>
The Amazon S3 location that contains the function's artifacts. This location must be registered with AWS Lake Formation. AWS Glue returns this field only for functions whose `GovernanceMode` is `LAKE_FORMATION`.
*Required*: No
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClassName`  <a name="cfn-glue-userdefinedfunction-classname"></a>
The Java class that contains the function code.
*Required*: No
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DatabaseName`  <a name="cfn-glue-userdefinedfunction-databasename"></a>
The name of the catalog database that contains the function.
*Required*: Yes
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`FunctionName`  <a name="cfn-glue-userdefinedfunction-functionname"></a>
The name of the function.
*Required*: Yes
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`FunctionType`  <a name="cfn-glue-userdefinedfunction-functiontype"></a>
The type of the function.
*Required*: No
*Type*: String
*Allowed values*: `REGULAR_FUNCTION | AGGREGATE_FUNCTION | STORED_PROCEDURE`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`GovernanceMode`  <a name="cfn-glue-userdefinedfunction-governancemode"></a>
How access to the function is governed. `IAM_ONLY` means access is controlled by IAM permissions only. `LAKE_FORMATION` means AWS Lake Formation permissions (`EXECUTE`, `DESCRIBE`, `ALTER`, and `DROP`) also control who can run, describe, update, and delete the function.
*Required*: No
*Type*: String
*Allowed values*: `IAM_ONLY | LAKE_FORMATION`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`OwnerName`  <a name="cfn-glue-userdefinedfunction-ownername"></a>
The owner of the function.
*Required*: No
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OwnerType`  <a name="cfn-glue-userdefinedfunction-ownertype"></a>
The owner type.
*Required*: No
*Type*: String
*Allowed values*: `USER | ROLE | GROUP`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourceUris`  <a name="cfn-glue-userdefinedfunction-resourceuris"></a>
The resource URIs for the function.
*Required*: No
*Type*: Array of [ResourceUri](aws-properties-glue-userdefinedfunction-resourceuri.md)
*Maximum*: `1000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-glue-userdefinedfunction-return-values"></a>

### Ref
<a name="aws-resource-glue-userdefinedfunction-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-glue-userdefinedfunction-return-values-fn--getatt"></a>

####
<a name="aws-resource-glue-userdefinedfunction-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
Property description not available.
