---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-wellarchitected-agentprofilepolicy.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::WellArchitected::AgentProfilePolicy

Attaches an IAM resource-based policy to an agent profile. The policy controls cross-account access to the profile and its child resources, including recommendations, goals, and contexts. Each agent profile can have one policy attached, identified by the parent profile's ARN.

## Syntax
<a name="aws-resource-wellarchitected-agentprofilepolicy-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-wellarchitected-agentprofilepolicy-syntax.json"></a>

```json
{
  "Type" : "AWS::WellArchitected::AgentProfilePolicy",
  "Properties" : {
      "[Policy](#cfn-wellarchitected-agentprofilepolicy-policy)" : {{String}},
      "[ProfileArn](#cfn-wellarchitected-agentprofilepolicy-profilearn)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-wellarchitected-agentprofilepolicy-syntax.yaml"></a>

```yaml
Type: AWS::WellArchitected::AgentProfilePolicy
Properties:
  [Policy](#cfn-wellarchitected-agentprofilepolicy-policy): {{String}}
  [ProfileArn](#cfn-wellarchitected-agentprofilepolicy-profilearn): {{String}}
```

## Properties
<a name="aws-resource-wellarchitected-agentprofilepolicy-properties"></a>

`Policy`  <a name="cfn-wellarchitected-agentprofilepolicy-policy"></a>
The IAM resource-based policy document, supplied as a JSON string. The policy supports allow statements only, can't use negation condition operators, and has a maximum length of 51,200 characters.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `51200`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ProfileArn`  <a name="cfn-wellarchitected-agentprofilepolicy-profilearn"></a>
The Amazon Resource Name (ARN) of the parent agent profile that the policy is attached to. To flow the ARN from the parent `AWS::WellArchitected::AgentProfile` resource, use the `Ref` or `Fn::GetAtt` intrinsic function. This value is also the primary identifier of the policy attachment.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:[0-9]{12}:agent-profile/[a-zA-Z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-wellarchitected-agentprofilepolicy-return-values"></a>

### Ref
<a name="aws-resource-wellarchitected-agentprofilepolicy-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the agent profile ARN, which is the primary identifier of the policy attachment.
