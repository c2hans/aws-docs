---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-networkfirewall-rulegroup-rulevariables.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkFirewall::RuleGroup RuleVariables

Settings that are available for use in the rules in the rule group where this is defined.

## Syntax
<a name="aws-properties-networkfirewall-rulegroup-rulevariables-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-networkfirewall-rulegroup-rulevariables-syntax.json"></a>

```json
{
  "[ContextSets](#cfn-networkfirewall-rulegroup-rulevariables-contextsets)" : {{{{{Key}}: {{Value}}, ...}}},
  "[IPSets](#cfn-networkfirewall-rulegroup-rulevariables-ipsets)" : {{{{{Key}}: {{Value}}, ...}}},
  "[PortSets](#cfn-networkfirewall-rulegroup-rulevariables-portsets)" : {{{{{Key}}: {{Value}}, ...}}}
}
```

### YAML
<a name="aws-properties-networkfirewall-rulegroup-rulevariables-syntax.yaml"></a>

```yaml
  [ContextSets](#cfn-networkfirewall-rulegroup-rulevariables-contextsets): {{
    {{Key}}: {{Value}}}}
  [IPSets](#cfn-networkfirewall-rulegroup-rulevariables-ipsets): {{
    {{Key}}: {{Value}}}}
  [PortSets](#cfn-networkfirewall-rulegroup-rulevariables-portsets): {{
    {{Key}}: {{Value}}}}
```

## Properties
<a name="aws-properties-networkfirewall-rulegroup-rulevariables-properties"></a>

`ContextSets`  <a name="cfn-networkfirewall-rulegroup-rulevariables-contextsets"></a>
A list of context sets. Each context set lists resources from the context store that is associated with the firewall.
*Required*: No
*Type*: Object of [ContextSet](aws-properties-networkfirewall-rulegroup-contextset.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IPSets`  <a name="cfn-networkfirewall-rulegroup-rulevariables-ipsets"></a>
A list of IP addresses and address ranges, in CIDR notation.
*Required*: No
*Type*: Object of [IPSet](aws-properties-networkfirewall-rulegroup-ipset.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PortSets`  <a name="cfn-networkfirewall-rulegroup-rulevariables-portsets"></a>
A list of port ranges.
*Required*: No
*Type*: Object of [PortSet](aws-properties-networkfirewall-rulegroup-portset.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
