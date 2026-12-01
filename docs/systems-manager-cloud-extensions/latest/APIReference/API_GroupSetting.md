---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_GroupSetting.html
---

# GroupSetting

The specification for a group setting. A group is a nested configuration block that contains its own settings and optional capabilities, for hierarchical configuration.

## Contents
<a name="API_GroupSetting_Contents"></a>

 ** settings **   <a name="systemsmanagercloudextensions-Type-GroupSetting-settings"></a>
The settings in this group.
Type: Array of [Setting](API_Setting.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: Yes

 ** capabilities **   <a name="systemsmanagercloudextensions-Type-GroupSetting-capabilities"></a>
The optional capabilities that apply to this group.
Type: Array of [Capability](API_Capability.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_GroupSetting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/GroupSetting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/GroupSetting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/GroupSetting)
