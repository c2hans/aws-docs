---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_FailedReplica.html
---

# FailedReplica

Describes a replica Region where a [BatchCreateCertificateAuthorityReplica](https://docs.aws.amazon.com/privateca/latest/APIReference/API_BatchCreateCertificateAuthorityReplica.html) request failed.

## Contents
<a name="API_FailedReplica_Contents"></a>

 ** FailureReason **   <a name="privateca-Type-FailedReplica-FailureReason"></a>
The reason AWS Private CA could not create the replica. Valid values:
+  `CONFLICT` – The Region already has a replica of the CA. You don't need to retry this Region.
+  `INVALID_TAG` – A tag for the replica is not valid. Fix the tag, and then retry the Region.
+  `LIMIT_EXCEEDED` – The Region is at its quota for CAs. Delete a CA in the Region or request a quota increase, and then retry the Region.
+  `OTHER` – The request failed for another reason. For details, see `Message`.
+  `REQUEST_IN_PROGRESS` – An earlier request with the same idempotency token hasn't finished. Retry the Region later.
+  `REQUEST_TIMED_OUT` – The request for the Region didn't finish in time. Retry the Region.
Type: String
Valid Values: `REQUEST_TIMED_OUT | LIMIT_EXCEEDED | INVALID_TAG | CONFLICT | REQUEST_IN_PROGRESS | OTHER`
Required: Yes

 ** Message **   <a name="privateca-Type-FailedReplica-Message"></a>
A description of the failure.
Type: String
Required: Yes

 ** Region **   <a name="privateca-Type-FailedReplica-Region"></a>
The replica Region where the request failed.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `([a-z]+-){2,3}\d+`
Required: Yes

## See Also
<a name="API_FailedReplica_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/FailedReplica)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/FailedReplica)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/FailedReplica)
