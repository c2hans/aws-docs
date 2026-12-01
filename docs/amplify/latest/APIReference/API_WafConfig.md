---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_WafConfig.html
---

# WafConfig

The AWS WAF web ACL association settings for an Amplify Gen 3 app.

## Contents
<a name="API_WafConfig_Contents"></a>

 ** StatusReason **   <a name="amplifygen3-Type-WafConfig-StatusReason"></a>
A human-readable explanation of the status. Present when WafStatus is ASSOCIATION\_FAILED or DISASSOCIATION\_FAILED.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** StatusReasonCode **   <a name="amplifygen3-Type-WafConfig-StatusReasonCode"></a>
A code that identifies the reason for the status. Present when WafStatus is ASSOCIATION\_FAILED or DISASSOCIATION\_FAILED.
Type: String
Valid Values: `WEBACL_NOT_FOUND | ASSOCIATION_LIMIT_EXCEEDED | FIREWALL_UPDATE_TIMEOUT | FIREWALL_UPDATE_FAILED | INTERNAL_ERROR`
Required: No

 ** WafStatus **   <a name="amplifygen3-Type-WafConfig-WafStatus"></a>
The status of the AWS WAF web ACL association.
Type: String
Valid Values: `ASSOCIATING | ASSOCIATED | ASSOCIATION_FAILED | DISASSOCIATING | DISASSOCIATION_FAILED`
Required: No

 ** WebAclArn **   <a name="amplifygen3-Type-WafConfig-WebAclArn"></a>
The Amazon Resource Name (ARN) of the AWS WAF web ACL.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:aws(-[\w-]+)?:wafv2:.*`
Required: No

## See Also
<a name="API_WafConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/WafConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/WafConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/WafConfig)
