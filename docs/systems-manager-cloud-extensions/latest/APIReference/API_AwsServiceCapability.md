---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_AwsServiceCapability.html
---

# AwsServiceCapability

Requests permission for the extension to call the APIs of AWS services other than Cloud Extensions, such as AWS Secrets Manager. The extension calls these APIs by using the IAM execution role that you set for the profile entry or the profile.

## Contents
<a name="API_AwsServiceCapability_Contents"></a>

 ** services **   <a name="systemsmanagercloudextensions-Type-AwsServiceCapability-services"></a>
A map of AWS service names to the list of API operations that the extension is allowed to invoke. The map has 1 to 20 entries.
Type: String to array of strings map
Map Entries: Maximum number of 20 items.
Key Length Constraints: Minimum length of 1. Maximum length of 32.
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_AwsServiceCapability_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/AwsServiceCapability)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/AwsServiceCapability)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/AwsServiceCapability)
