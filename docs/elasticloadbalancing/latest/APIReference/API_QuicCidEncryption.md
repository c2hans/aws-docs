---
source_url: https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_QuicCidEncryption.html
---

# QuicCidEncryption

Describes the QUIC connection ID encryption settings for a target group, including the secret that holds the encryption keys and the status of that secret.

## Contents
<a name="API_QuicCidEncryption_Contents"></a>

 ** Reason **
The reason that the secret status is `impaired`. The possible values are:
+  `Secret.AccessDenied` – Your keys are still readable and your connections are unaffected, but the load balancer can't rotate the secret. Restore access to the secret for Elastic Load Balancing.
+  `Secret.Deleted` – The secret no longer exists, so your targets can't read keys. If the secret is still in its recovery window, restore it and then set a rotation schedule in Secrets Manager. Otherwise, create a new target group.
After you correct the condition, the status stays `impaired` until the next rotation.
Type: String
Valid Values: `Secret.AccessDenied | Secret.Deleted`
Required: No

 ** SecretArn **
The Amazon Resource Name (ARN) of the secret that Elastic Load Balancing manages for you in Secrets Manager. Your targets read their encryption keys from this secret.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** SecretStatus **
The status of the secret. The possible values are:
+  `active` – The secret is available for normal use and rotation.
+  `impaired` – The load balancer can't rotate the secret. For the cause, see `Reason`.
Type: String
Valid Values: `active | impaired`
Required: No

## See Also
<a name="API_QuicCidEncryption_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticloadbalancingv2-2015-12-01/QuicCidEncryption)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticloadbalancingv2-2015-12-01/QuicCidEncryption)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticloadbalancingv2-2015-12-01/QuicCidEncryption)
