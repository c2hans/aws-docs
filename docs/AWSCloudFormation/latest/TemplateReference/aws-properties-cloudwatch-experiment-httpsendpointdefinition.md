---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-httpsendpointdefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment HttpsEndpointDefinition

A service target reached over HTTPS.

## Syntax
<a name="aws-properties-cloudwatch-experiment-httpsendpointdefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-httpsendpointdefinition-syntax.json"></a>

```json
{
  "[BaseUrl](#cfn-cloudwatch-experiment-httpsendpointdefinition-baseurl)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-httpsendpointdefinition-syntax.yaml"></a>

```yaml
  [BaseUrl](#cfn-cloudwatch-experiment-httpsendpointdefinition-baseurl): {{String}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-httpsendpointdefinition-properties"></a>

`BaseUrl`  <a name="cfn-cloudwatch-experiment-httpsendpointdefinition-baseurl"></a>
The base URL of the service. Must use https:// and cannot include userinfo, a query, or a fragment.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
