---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-cases_LayoutConfiguration.html
---

# LayoutConfiguration

Object to store configuration of layouts associated to the template.

## Contents
<a name="API_connect-cases_LayoutConfiguration_Contents"></a>

 ** defaultLayout **   <a name="connect-Type-connect-cases_LayoutConfiguration-defaultLayout"></a>
 Unique identifier of a layout. In a request, provide `defaultLayout` or `defaultLayoutName`, not both.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

 ** defaultLayoutName **   <a name="connect-Type-connect-cases_LayoutConfiguration-defaultLayoutName"></a>
The name of the default layout. In a request, you can provide `defaultLayoutName` instead of `defaultLayout`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `.*[\S]`
Required: No

## See Also
<a name="API_connect-cases_LayoutConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connectcases-2022-10-03/LayoutConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connectcases-2022-10-03/LayoutConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connectcases-2022-10-03/LayoutConfiguration)
