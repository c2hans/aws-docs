---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ExtensionConfiguration.html
---

# ExtensionConfiguration

The configuration schema that an extension declares. The schema defines the settings that you can customize and the capabilities that the extension requires from the host environment.

## Contents
<a name="API_ExtensionConfiguration_Contents"></a>

 ** capabilities **   <a name="systemsmanagercloudextensions-Type-ExtensionConfiguration-capabilities"></a>
The host capabilities that this extension requires to function, such as file system access, AWS service calls, and permission to run commands.
Type: Array of [Capability](API_Capability.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** interfaces **   <a name="systemsmanagercloudextensions-Type-ExtensionConfiguration-interfaces"></a>
The interfaces that this extension serves to clients.
Type: Array of [Interface](API_Interface.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** settings **   <a name="systemsmanagercloudextensions-Type-ExtensionConfiguration-settings"></a>
The configurable settings that this extension exposes.
Type: Array of [Setting](API_Setting.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

## See Also
<a name="API_ExtensionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ExtensionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ExtensionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ExtensionConfiguration)
