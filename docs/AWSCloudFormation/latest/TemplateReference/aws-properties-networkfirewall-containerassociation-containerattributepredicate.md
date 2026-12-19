---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-networkfirewall-containerassociation-containerattributepredicate.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkFirewall::ContainerAssociation ContainerAttributePredicate

A key-value filter pair used in container association filter groups to narrow which containers are tracked. The key must match exactly, except that the Amazon EKS key `namespace` isn't case sensitive. The value can be an exact value or a wildcard pattern. To exclude containers that match the value, set `Negated` to `true`.

## Syntax
<a name="aws-properties-networkfirewall-containerassociation-containerattributepredicate-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-networkfirewall-containerassociation-containerattributepredicate-syntax.json"></a>

```json
{
  "[Key](#cfn-networkfirewall-containerassociation-containerattributepredicate-key)" : {{String}},
  "[Negated](#cfn-networkfirewall-containerassociation-containerattributepredicate-negated)" : {{Boolean}},
  "[Value](#cfn-networkfirewall-containerassociation-containerattributepredicate-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-networkfirewall-containerassociation-containerattributepredicate-syntax.yaml"></a>

```yaml
  [Key](#cfn-networkfirewall-containerassociation-containerattributepredicate-key): {{String}}
  [Negated](#cfn-networkfirewall-containerassociation-containerattributepredicate-negated): {{Boolean}}
  [Value](#cfn-networkfirewall-containerassociation-containerattributepredicate-value): {{String}}
```

## Properties
<a name="aws-properties-networkfirewall-containerassociation-containerattributepredicate-properties"></a>

`Key`  <a name="cfn-networkfirewall-containerassociation-containerattributepredicate-key"></a>
The attribute key to filter on. For Amazon EKS, specify `namespace` to filter by namespace, or specify a Kubernetes label key. The key `namespace` isn't case sensitive, and label keys are case sensitive. For Amazon ECS, specify a container instance attribute name. Keys don't support wildcards.
The key can be 1-256 characters. Valid characters are letters (A-Z, a-z), numbers, hyphens (`-`), underscores (`_`), periods (`.`), and forward slashes (`/`).
*Required*: Yes
*Type*: String
*Pattern*: `^\S+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Negated`  <a name="cfn-networkfirewall-containerassociation-containerattributepredicate-negated"></a>
Specifies whether to exclude containers that match the filter. If `false`, a container matches when it has the attribute key and its value matches `Value`. If `true`, a container matches when it has the attribute key and its value doesn't match `Value`. The default is `false`.
A container that doesn't have the attribute key doesn't match the filter, whether or not the filter is negated. For example, a container without an `app` label matches neither `app` equal to `payments` nor `app` not equal to `payments`.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-networkfirewall-containerassociation-containerattributepredicate-value"></a>
The attribute value to match. You can specify an exact value, such as `payments-api`, or a wildcard pattern, such as `payments-*`.
The value can be 1-256 characters. Valid characters are letters (A-Z, a-z), numbers, hyphens (`-`), underscores (`_`), periods (`.`), forward slashes (`/`), colons (`:`), asterisks (`*`), and backslashes (`\`).
Network Firewall evaluates the value using the following rules:
+ An asterisk (`*`) matches zero or more characters. For example, `payments-*` matches `payments-`, `payments-api`, and `payments-api-v2`, and `*-prod` matches `web-prod`.
+ The pattern must match the entire value. For example, `payments-*` doesn't match `my-payments-api`. To match a value that contains `payments` anywhere, use `*payments*`.
+ Matching is case sensitive. For example, `Payments-*` doesn't match `payments-api`.
+ To match a literal asterisk, escape it with a backslash (`\*`). To match a literal backslash, use `\\`. A backslash followed by any other character matches a literal backslash followed by that character.
+ A wildcard pattern matches only containers that have the attribute. For example, a filter with key `app` and value `*` matches every container that has an `app` label, but doesn't match a container without an `app` label.
+ A value that doesn't contain `*` or `\` matches only that exact value.
A value can contain at most 10 unescaped asterisks. Escaped asterisks (`\*`) don't count toward this limit. A value can't end with a single unescaped backslash.
*Required*: Yes
*Type*: String
*Pattern*: `^\S+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
