---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ExtensionDefaults.html
---

# ExtensionDefaults

The default settings for the profile entries in a profile.

## Contents
<a name="API_ExtensionDefaults_Contents"></a>

 ** executionRole **   <a name="systemsmanagercloudextensions-Type-ExtensionDefaults-executionRole"></a>
The ARN of the IAM role that an extension assumes when it calls AWS services. The principal of the Cloud Extensions orchestrator must be able to assume the role. In an update, an empty string removes the default role.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1011.
Pattern: `$|^arn:[a-z0-9-]+:iam:[a-z0-9-]*:[0-9]{0,12}:role/[a-zA-Z0-9/_+=,.@-]+`
Required: No

 ** interfaceDefaults **   <a name="systemsmanagercloudextensions-Type-ExtensionDefaults-interfaceDefaults"></a>
The default options for the interfaces of the extensions in this profile, by interface type.
Type: [InterfaceDefaults](API_InterfaceDefaults.md) object
Required: No

## See Also
<a name="API_ExtensionDefaults_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ExtensionDefaults)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ExtensionDefaults)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ExtensionDefaults)
