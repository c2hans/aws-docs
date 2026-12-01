---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DnsRecord.html
---

# DnsRecord

A DNS record that must be configured for a domain association.

## Contents
<a name="API_DnsRecord_Contents"></a>

 ** Name **   <a name="amplifygen3-Type-DnsRecord-Name"></a>
The name of the DNS record.
Type: String
Required: Yes

 ** Purpose **   <a name="amplifygen3-Type-DnsRecord-Purpose"></a>
The purpose of the DNS record.
Type: String
Valid Values: `CERTIFICATE_VALIDATION | OWNERSHIP_VERIFICATION | NAMESERVER_DELEGATION | DNS_VALIDATION`
Required: Yes

 ** Type **   <a name="amplifygen3-Type-DnsRecord-Type"></a>
The type of the DNS record.
Type: String
Valid Values: `CNAME | TXT | A | AAAA | NS`
Required: Yes

 ** Value **   <a name="amplifygen3-Type-DnsRecord-Value"></a>
The value of the DNS record.
Type: String
Required: Yes

## See Also
<a name="API_DnsRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DnsRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DnsRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DnsRecord)
