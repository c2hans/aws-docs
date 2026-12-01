---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RedirectRouting.html
---

# RedirectRouting

The redirect settings for a domain.

## Contents
<a name="API_RedirectRouting_Contents"></a>

 ** StatusCode **   <a name="amplifygen3-Type-RedirectRouting-StatusCode"></a>
The HTTP status code to return for the redirect.
Type: String
Valid Values: `HTTP_301 | HTTP_302 | HTTP_307 | HTTP_308`
Required: Yes

 ** TargetUrl **   <a name="amplifygen3-Type-RedirectRouting-TargetUrl"></a>
The URL to redirect requests to.
Type: String
Length Constraints: Minimum length of 8. Maximum length of 2048.
Pattern: `https://.*`
Required: Yes

## See Also
<a name="API_RedirectRouting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RedirectRouting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RedirectRouting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RedirectRouting)
