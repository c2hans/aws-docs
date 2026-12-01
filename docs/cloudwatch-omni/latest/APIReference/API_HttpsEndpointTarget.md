---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_HttpsEndpointTarget.html
---

# HttpsEndpointTarget

A URL of the experiment's HTTPS service.

## Contents
<a name="API_HttpsEndpointTarget_Contents"></a>

 ** url **   <a name="cloudwatchomni-Type-HttpsEndpointTarget-url"></a>
The URL of the service that the run tests. Userinfo and the query string are removed when it is stored.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** version **   <a name="cloudwatchomni-Type-HttpsEndpointTarget-version"></a>
The build or release deployed at url.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_HttpsEndpointTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/HttpsEndpointTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/HttpsEndpointTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/HttpsEndpointTarget)
