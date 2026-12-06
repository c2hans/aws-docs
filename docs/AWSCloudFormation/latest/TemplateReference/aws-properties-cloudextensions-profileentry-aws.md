---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-aws.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry Aws

Requests permission for the extension to call the APIs of AWS services other than Cloud Extensions, such as AWS Secrets Manager. The extension calls these APIs by using the IAM execution role that you set for the profile entry or the profile.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-aws-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-aws-syntax.json"></a>

```json
{
  "[Services](#cfn-cloudextensions-profileentry-aws-services)" : {{{{{Key}}: {{Value}}, ...}}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-aws-syntax.yaml"></a>

```yaml
  [Services](#cfn-cloudextensions-profileentry-aws-services): {{
    {{Key}}: {{Value}}}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-aws-properties"></a>

`Services`  <a name="cfn-cloudextensions-profileentry-aws-services"></a>
A map of AWS service names to the list of API operations that the extension is allowed to invoke. The map has 1 to 20 entries.
*Required*: Yes
*Type*: Object of Array
*Pattern*: `^.{1,32}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
