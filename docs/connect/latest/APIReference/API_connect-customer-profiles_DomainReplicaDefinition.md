---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_DomainReplicaDefinition.html
---

# DomainReplicaDefinition

The configuration for replicating a domain to a replica Region.

## Contents
<a name="API_connect-customer-profiles_DomainReplicaDefinition_Contents"></a>

 ** CreatedAt **   <a name="connect-Type-connect-customer-profiles_DomainReplicaDefinition-CreatedAt"></a>
The timestamp of when the replica definition was created.
Type: Timestamp
Required: Yes

 ** KmsKey **   <a name="connect-Type-connect-customer-profiles_DomainReplicaDefinition-KmsKey"></a>
The customer managed AWS Key Management Service key ARN in the replica Region that is used to encrypt the domain's data in the replica Region.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: Yes

 ** LastUpdatedAt **   <a name="connect-Type-connect-customer-profiles_DomainReplicaDefinition-LastUpdatedAt"></a>
The timestamp of when the replica definition was most recently updated.
Type: Timestamp
Required: Yes

 ** Region **   <a name="connect-Type-connect-customer-profiles_DomainReplicaDefinition-Region"></a>
The Region that the domain is replicated to.
Type: String
Length Constraints: Minimum length of 8. Maximum length of 31.
Pattern: `^[a-z]{2,4}(-[a-z]+){1,3}(-[0-9]+)?$`
Required: Yes

 ** DeadLetterQueueUrl **   <a name="connect-Type-connect-customer-profiles_DomainReplicaDefinition-DeadLetterQueueUrl"></a>
The URL of the SQS dead letter queue in the replica Region, which is used for reporting errors associated with ingesting data from third party applications.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_connect-customer-profiles_DomainReplicaDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/DomainReplicaDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/DomainReplicaDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/DomainReplicaDefinition)
