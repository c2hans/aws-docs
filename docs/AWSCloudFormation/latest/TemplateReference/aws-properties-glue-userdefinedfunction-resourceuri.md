---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-glue-userdefinedfunction-resourceuri.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Glue::UserDefinedFunction ResourceUri

The URIs for function resources.

## Syntax
<a name="aws-properties-glue-userdefinedfunction-resourceuri-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-glue-userdefinedfunction-resourceuri-syntax.json"></a>

```json
{
  "[LastModified](#cfn-glue-userdefinedfunction-resourceuri-lastmodified)" : {{String}},
  "[ResourceType](#cfn-glue-userdefinedfunction-resourceuri-resourcetype)" : {{String}},
  "[Uri](#cfn-glue-userdefinedfunction-resourceuri-uri)" : {{String}}
}
```

### YAML
<a name="aws-properties-glue-userdefinedfunction-resourceuri-syntax.yaml"></a>

```yaml
  [LastModified](#cfn-glue-userdefinedfunction-resourceuri-lastmodified): {{String}}
  [ResourceType](#cfn-glue-userdefinedfunction-resourceuri-resourcetype): {{String}}
  [Uri](#cfn-glue-userdefinedfunction-resourceuri-uri): {{String}}
```

## Properties
<a name="aws-properties-glue-userdefinedfunction-resourceuri-properties"></a>

`LastModified`  <a name="cfn-glue-userdefinedfunction-resourceuri-lastmodified"></a>
The time at which the resource was last modified in Amazon S3. AWS Glue records this value when you create or update a function whose `GovernanceMode` is `LAKE_FORMATION`. Analytics engines use it to verify that the resource hasn't changed. This is an output-only field.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourceType`  <a name="cfn-glue-userdefinedfunction-resourceuri-resourcetype"></a>
The type of the resource.
*Required*: No
*Type*: String
*Allowed values*: `JAR | FILE | ARCHIVE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Uri`  <a name="cfn-glue-userdefinedfunction-resourceuri-uri"></a>
The URI for accessing the resource.
*Required*: No
*Type*: String
*Pattern*: `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
