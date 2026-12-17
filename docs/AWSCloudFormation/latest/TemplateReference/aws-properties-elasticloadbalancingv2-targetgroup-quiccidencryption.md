---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-elasticloadbalancingv2-targetgroup-quiccidencryption.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ElasticLoadBalancingV2::TargetGroup QuicCidEncryption

Describes the QUIC connection ID encryption settings for a target group, including the secret that holds the encryption keys and the status of that secret.

## Syntax
<a name="aws-properties-elasticloadbalancingv2-targetgroup-quiccidencryption-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-elasticloadbalancingv2-targetgroup-quiccidencryption-syntax.json"></a>

```json
{
  "[SecretArn](#cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretarn)" : {{String}},
  "[SecretStatus](#cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretstatus)" : {{String}}
}
```

### YAML
<a name="aws-properties-elasticloadbalancingv2-targetgroup-quiccidencryption-syntax.yaml"></a>

```yaml
  [SecretArn](#cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretarn): {{String}}
  [SecretStatus](#cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretstatus): {{String}}
```

## Properties
<a name="aws-properties-elasticloadbalancingv2-targetgroup-quiccidencryption-properties"></a>

`SecretArn`  <a name="cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretarn"></a>
The Amazon Resource Name (ARN) of the secret that Elastic Load Balancing manages for you in Secrets Manager. Your targets read their encryption keys from this secret.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SecretStatus`  <a name="cfn-elasticloadbalancingv2-targetgroup-quiccidencryption-secretstatus"></a>
The status of the secret. The possible values are:
+ `active` – The secret is available for normal use and rotation.
+ `impaired` – The load balancer can't rotate the secret. For the cause, see `Reason`.
*Required*: No
*Type*: String
*Allowed values*: `active | impaired`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
