---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AgentUsageDetail.html
---

# AgentUsageDetail

Detail about a usage that the AWS Workload Credentials Provider reported. Exactly one member is set.

## Contents
<a name="API_AgentUsageDetail_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Automation **   <a name="ACM-Type-AgentUsageDetail-Automation"></a>
A usage the provider reported while it renewed one configured certificate.
Type: [AgentAutomationDetail](API_AgentAutomationDetail.md) object
Required: No

 ** Discovery **   <a name="ACM-Type-AgentUsageDetail-Discovery"></a>
A usage the provider observed while it scanned a host for served certificates.
Type: [AgentDiscoveryDetail](API_AgentDiscoveryDetail.md) object
Required: No

## See Also
<a name="API_AgentUsageDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AgentUsageDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AgentUsageDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AgentUsageDetail)
