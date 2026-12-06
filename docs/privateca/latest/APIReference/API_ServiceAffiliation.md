---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_ServiceAffiliation.html
---

# ServiceAffiliation

Contains service-affiliation details, such as the affiliated AWS service code, for a service-affiliated private certificate authority (CA). Only the AWS service that the CA is affiliated with can issue certificates from it. This field is present only for service-affiliated CAs.

## Contents
<a name="API_ServiceAffiliation_Contents"></a>

 ** ServiceAffiliationCode **   <a name="privateca-Type-ServiceAffiliation-ServiceAffiliationCode"></a>
A code identifying the AWS service that the private CA is affiliated with.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Z][A-Z0-9_]*`
Required: Yes

## See Also
<a name="API_ServiceAffiliation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/ServiceAffiliation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/ServiceAffiliation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/ServiceAffiliation)
