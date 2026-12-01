---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_IdentityCenterConfiguration.html
---

# IdentityCenterConfiguration

Identity Center specific configuration.

## Contents
<a name="API_IdentityCenterConfiguration_Contents"></a>

 ** crossRegionConfiguration **   <a name="cloudwatchomni-Type-IdentityCenterConfiguration-crossRegionConfiguration"></a>
Cross-Region Identity Center access for Spaces in this domain.
Type: [IdentityCenterCrossRegionConfiguration](API_IdentityCenterCrossRegionConfiguration.md) object
Required: No

 ** identityCenterInstanceArn **   <a name="cloudwatchomni-Type-IdentityCenterConfiguration-identityCenterInstanceArn"></a>
Identity Center instance ARN
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:sso:::instance/[a-zA-Z0-9-]+`
Required: No

## See Also
<a name="API_IdentityCenterConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/IdentityCenterConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/IdentityCenterConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/IdentityCenterConfiguration)
