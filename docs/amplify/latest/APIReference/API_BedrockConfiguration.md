---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BedrockConfiguration.html
---

# BedrockConfiguration

The configuration for an Amazon Bedrock integration resource.

## Contents
<a name="API_BedrockConfiguration_Contents"></a>

 ** RegionName **   <a name="amplifygen3-Type-BedrockConfiguration-RegionName"></a>
The AWS Region of the resource.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z]{2}(-[a-z]+)+-\d`
Required: Yes

 ** ModelId **   <a name="amplifygen3-Type-BedrockConfiguration-ModelId"></a>
The ID of the Amazon Bedrock model.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_BedrockConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BedrockConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BedrockConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BedrockConfiguration)
