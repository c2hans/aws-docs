---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CustomTarget.html
---

# CustomTarget

A label for what was tried, for a custom target.

## Contents
<a name="API_CustomTarget_Contents"></a>

 ** endpoint **   <a name="cloudwatchomni-Type-CustomTarget-endpoint"></a>
A free-form description of where or how the custom target was invoked, for example a URL or a prompt name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[^\p{C}]+`
Required: No

 ** version **   <a name="cloudwatchomni-Type-CustomTarget-version"></a>
A label for the version that was tried, for example "sonnet-5.5 \+ prompt-v3".
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_CustomTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CustomTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CustomTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CustomTarget)
