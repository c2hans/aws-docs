---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-elasticloadbalancingv2-listener-clientcertificateidentityfilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ElasticLoadBalancingV2::Listener ClientCertificateIdentityFilter

Information about a client certificate identity filter, which admits connections only from client certificates with specific attributes. The load balancer applies the filters after trust store validation passes.

Filters use `OR` logic, so a connection is admitted if the client certificate matches at least one filter. This property is only supported for Network Load Balancers.

For more information, see [Client certificate identity filters](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/client-certificate-filters.html) in the *Network Load Balancers Guide*.

## Syntax
<a name="aws-properties-elasticloadbalancingv2-listener-clientcertificateidentityfilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-elasticloadbalancingv2-listener-clientcertificateidentityfilter-syntax.json"></a>

```json
{
  "[Action](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-action)" : {{String}},
  "[Field](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-field)" : {{String}},
  "[MatchType](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-matchtype)" : {{String}},
  "[Value](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-elasticloadbalancingv2-listener-clientcertificateidentityfilter-syntax.yaml"></a>

```yaml
  [Action](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-action): {{String}}
  [Field](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-field): {{String}}
  [MatchType](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-matchtype): {{String}}
  [Value](#cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-value): {{String}}
```

## Properties
<a name="aws-properties-elasticloadbalancingv2-listener-clientcertificateidentityfilter-properties"></a>

`Action`  <a name="cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-action"></a>
The action to take when the client certificate matches the filter. The only supported action is `accept`.
*Required*: Yes
*Type*: [String](aws-properties-elasticloadbalancingv2-listener-action.md)
*Allowed values*: `accept`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Field`  <a name="cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-field"></a>
The client certificate field to match. The possible values are:
+ `subject-cn` – The common name in the certificate subject.
+ `subject-ou` – The organizational unit in the certificate subject.
+ `san-dns` – A DNS name in the subject alternative name (SAN).
+ `san-uri` – A URI in the subject alternative name (SAN).
If the client certificate doesn't contain the field, the filter doesn't match. If the field has multiple values, the filter matches if it matches any one of the values.
*Required*: Yes
*Type*: String
*Allowed values*: `subject-cn | subject-ou | san-dns | san-uri`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MatchType`  <a name="cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-matchtype"></a>
The match type. The possible values are `exact` and `prefix`.
For the `subject-cn`, `subject-ou`, and `san-dns` fields, matching is case-insensitive. For the `san-uri` field, the scheme and host are matched case-insensitively, and the rest of the URI is matched case-sensitively.
*Required*: Yes
*Type*: String
*Allowed values*: `exact | prefix`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-elasticloadbalancingv2-listener-clientcertificateidentityfilter-value"></a>
The value to match. The value must be 1–256 printable ASCII characters.
If the field is `san-uri`, the value must begin with a letter. Before the first colon, the value can contain only letters, digits, plus signs (\+), hyphens (-), or periods (.). If the match type is `exact`, the value must contain a colon. For example, `spiffe://example.com/workload` is a valid value.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
