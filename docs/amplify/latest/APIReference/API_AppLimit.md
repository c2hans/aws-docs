---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppLimit.html
---

# AppLimit

An app whose usage of a per-app limit exceeds the target plan's limit.

## Contents
<a name="API_AppLimit_Contents"></a>

 ** Arn **   <a name="amplifygen3-Type-AppLimit-Arn"></a>
The Amazon Resource Name (ARN) of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Required: Yes

 ** Current **   <a name="amplifygen3-Type-AppLimit-Current"></a>
The app's current usage.
Type: Integer
Required: Yes

 ** Region **   <a name="amplifygen3-Type-AppLimit-Region"></a>
The AWS Region of the app.
Type: String
Required: Yes

 ** TargetLimit **   <a name="amplifygen3-Type-AppLimit-TargetLimit"></a>
The target plan's limit for each app.
Type: Integer
Required: Yes

## See Also
<a name="API_AppLimit_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppLimit)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppLimit)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppLimit)
