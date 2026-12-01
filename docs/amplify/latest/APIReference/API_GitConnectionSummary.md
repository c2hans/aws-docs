---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GitConnectionSummary.html
---

# GitConnectionSummary

A Git provider account that is connected to your AWS account.

## Contents
<a name="API_GitConnectionSummary_Contents"></a>

 ** Owner **   <a name="amplifygen3-Type-GitConnectionSummary-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, this is the user or organization name.
+ For GitLab, this is the user name.
Type: String
Required: Yes

 ** Provider **   <a name="amplifygen3-Type-GitConnectionSummary-Provider"></a>
The Git provider.
Type: String
Valid Values: `GITHUB | GITLAB`
Required: Yes

## See Also
<a name="API_GitConnectionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GitConnectionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GitConnectionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GitConnectionSummary)
