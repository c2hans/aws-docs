---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_Replica.html
---

# Replica

Contains information about a replica of a multi-Region private certificate authority (CA).

## Contents
<a name="API_Replica_Contents"></a>

 ** Arn **   <a name="privateca-Type-Replica-Arn"></a>
The Amazon Resource Name (ARN) of the replica.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: No

 ** FailureReason **   <a name="privateca-Type-Replica-FailureReason"></a>
The reason AWS Private CA could not create the replica.
Type: String
Valid Values: `REQUEST_TIMED_OUT | UNSUPPORTED_ALGORITHM | OTHER`
Required: No

 ** Region **   <a name="privateca-Type-Replica-Region"></a>
The AWS Region of the replica.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `([a-z]+-){2,3}\d+`
Required: No

 ** Status **   <a name="privateca-Type-Replica-Status"></a>
The status of the replica. Valid values:
+  `CREATING` – AWS Private CA is creating the replica.
+  `ACTIVE` – The replica is active.
+  `DISABLED` – The replica is disabled.
+  `FAILED` – AWS Private CA could not create the replica. For the cause, see `FailureReason`.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE | ACTIVE | DELETED | DISABLED | EXPIRED | FAILED`
Required: No

## See Also
<a name="API_Replica_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/Replica)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/Replica)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/Replica)
