---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-networkfirewall-rulegroup-contextset.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkFirewall::RuleGroup ContextSet

A list of resource identifiers from the context store that is associated with the firewall. Use a context set to write stateful rules against AWS resources instead of IP addresses. This is part of a [RuleVariables](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-networkfirewall-firewallpolicy-policyvariables.html#cfn-networkfirewall-firewallpolicy-policyvariables-rulevariables).

## Syntax
<a name="aws-properties-networkfirewall-rulegroup-contextset-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-networkfirewall-rulegroup-contextset-syntax.json"></a>

```json
{
  "[Definition](#cfn-networkfirewall-rulegroup-contextset-definition)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-networkfirewall-rulegroup-contextset-syntax.yaml"></a>

```yaml
  [Definition](#cfn-networkfirewall-rulegroup-contextset-definition): {{
    - String}}
```

## Properties
<a name="aws-properties-networkfirewall-rulegroup-contextset-properties"></a>

`Definition`  <a name="cfn-networkfirewall-rulegroup-contextset-definition"></a>
The list of resource identifiers. Each entry is the ID of a resource that the context store records, for example `vpc-1234567890abcdef0`, `subnet-1234567890abcdef0`, `sg-1234567890abcdef0`, or `tgw-attach-1234567890abcdef0`. You can specify 1-1,000 entries.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `1000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
