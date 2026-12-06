---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AgentDiscoveryDetail.html
---

# AgentDiscoveryDetail

What a discovery scan by the AWS Workload Credentials Provider observed about a served certificate.

## Contents
<a name="API_AgentDiscoveryDetail_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Port **   <a name="ACM-Type-AgentDiscoveryDetail-Port"></a>
The TCP or UDP port the certificate was observed on.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 65535.
Required: Yes

 ** ServerName **   <a name="ACM-Type-AgentDiscoveryDetail-ServerName"></a>
The Server Name Indication (SNI) server name the certificate was served for, when the provider reported one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

## See Also
<a name="API_AgentDiscoveryDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AgentDiscoveryDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AgentDiscoveryDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AgentDiscoveryDetail)
