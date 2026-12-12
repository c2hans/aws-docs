---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-wafv2-rulegroup-urifragment.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::WAFv2::RuleGroup UriFragment

Inspect fragments of the request URI.

This is used to indicate the web request component to inspect, in the [FieldToMatch](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-wafv2-rulegroup-regexpatternsetreferencestatement.html#cfn-wafv2-rulegroup-regexpatternsetreferencestatement-fieldtomatch) specification.

Example JSON: `"UriFragment": { "FallbackBehavior": "MATCH" }`

## Syntax
<a name="aws-properties-wafv2-rulegroup-urifragment-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-wafv2-rulegroup-urifragment-syntax.json"></a>

```json
{
  "[FallbackBehavior](#cfn-wafv2-rulegroup-urifragment-fallbackbehavior)" : {{String}}
}
```

### YAML
<a name="aws-properties-wafv2-rulegroup-urifragment-syntax.yaml"></a>

```yaml
  [FallbackBehavior](#cfn-wafv2-rulegroup-urifragment-fallbackbehavior): {{String}}
```

## Properties
<a name="aws-properties-wafv2-rulegroup-urifragment-properties"></a>

`FallbackBehavior`  <a name="cfn-wafv2-rulegroup-urifragment-fallbackbehavior"></a>
The match status to assign to the web request if the request doesn't include a URI fragment.
You can specify the following fallback behaviors:
+ `MATCH` - Treat the web request as matching the rule statement. AWS WAF applies the rule action to the request.
+ `NO_MATCH` - Treat the web request as not matching the rule statement.
*Required*: No
*Type*: String
*Allowed values*: `MATCH | NO_MATCH`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
