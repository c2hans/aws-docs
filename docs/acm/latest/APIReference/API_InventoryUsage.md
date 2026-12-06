---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryUsage.html
---

# InventoryUsage

One place where a certificate was observed in use. This is a record of what was observed, not an AWS resource.

## Contents
<a name="API_InventoryUsage_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CertificateIdentifier **   <a name="ACM-Type-InventoryUsage-CertificateIdentifier"></a>
The identifier of the certificate in use.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** LastObservedAt **   <a name="ACM-Type-InventoryUsage-LastObservedAt"></a>
When the certificate was last observed at the target, to the second.
Type: Timestamp
Required: Yes

 ** Target **   <a name="ACM-Type-InventoryUsage-Target"></a>
Where the certificate is used.
Type: [UsageTarget](API_UsageTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** AccountId **   <a name="ACM-Type-InventoryUsage-AccountId"></a>
The account that holds the target. Absent when it is not known.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** AgentReported **   <a name="ACM-Type-InventoryUsage-AgentReported"></a>
Detail about a usage that the AWS Workload Credentials Provider reported. Absent for a usage that AWS Certificate Manager (ACM) reports.
Type: [AgentUsageDetail](API_AgentUsageDetail.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** Region **   <a name="ACM-Type-InventoryUsage-Region"></a>
The Region of the target. Absent for a global resource, such as an Amazon CloudFront distribution, and when it is not known.
Type: String
Length Constraints: Minimum length of 6. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)+-[0-9]+`
Required: No

## See Also
<a name="API_InventoryUsage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryUsage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryUsage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryUsage)
