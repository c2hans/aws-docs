---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_SettingDefinition.html
---

# SettingDefinition

Defines the data type and validation constraints for a setting value. Exactly one member is set.

## Contents
<a name="API_SettingDefinition_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** array **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-array"></a>
The specification for an array setting.
Type: [ArraySetting](API_ArraySetting.md) object
Required: No

 ** boolean **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-boolean"></a>
The specification for a Boolean setting.
Type: [BooleanSetting](API_BooleanSetting.md) object
Required: No

 ** float **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-float"></a>
The specification for a floating-point setting.
Type: [FloatSetting](API_FloatSetting.md) object
Required: No

 ** group **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-group"></a>
The specification for a group setting. A group is a nested configuration block that contains its own settings and optional capabilities.
Type: [GroupSetting](API_GroupSetting.md) object
Required: No

 ** integer **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-integer"></a>
The specification for an integer setting.
Type: [IntegerSetting](API_IntegerSetting.md) object
Required: No

 ** string **   <a name="systemsmanagercloudextensions-Type-SettingDefinition-string"></a>
The specification for a string setting.
Type: [StringSetting](API_StringSetting.md) object
Required: No

## See Also
<a name="API_SettingDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/SettingDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/SettingDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/SettingDefinition)
