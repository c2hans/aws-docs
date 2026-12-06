---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_BatchCreateCertificateAuthorityReplicaRequestEntry.html
---

# BatchCreateCertificateAuthorityReplicaRequestEntry

Describes a replica to create in a [BatchCreateCertificateAuthorityReplica](https://docs.aws.amazon.com/privateca/latest/APIReference/API_BatchCreateCertificateAuthorityReplica.html) request.

## Contents
<a name="API_BatchCreateCertificateAuthorityReplicaRequestEntry_Contents"></a>

 ** IdempotencyToken **   <a name="privateca-Type-BatchCreateCertificateAuthorityReplicaRequestEntry-IdempotencyToken"></a>
A unique, case-sensitive string that ensures the `BatchCreateCertificateAuthorityReplica` request for this Region completes no more than one time. If this token matches a previous request, AWS Private CA returns the same replica instead of creating another one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: Yes

 ** ReplicaRegion **   <a name="privateca-Type-BatchCreateCertificateAuthorityReplicaRequestEntry-ReplicaRegion"></a>
The AWS Region in which to create the replica. Specify a Region other than the Region of the primary CA. If the Region is an opt-in Region, you must enable it for your account first.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `([a-z]+-){2,3}\d+`
Required: Yes

 ** Tags **   <a name="privateca-Type-BatchCreateCertificateAuthorityReplicaRequestEntry-Tags"></a>
The key-value pairs to attach to the replica. You can attach up to 50 tags to a private CA. AWS Private CA doesn't copy the tags of the primary CA to the replica.
Type: Array of [Tag](API_Tag.md) objects
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Required: No

## See Also
<a name="API_BatchCreateCertificateAuthorityReplicaRequestEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/BatchCreateCertificateAuthorityReplicaRequestEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/BatchCreateCertificateAuthorityReplicaRequestEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/BatchCreateCertificateAuthorityReplicaRequestEntry)
