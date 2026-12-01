---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ArraySetting.html
---

# ArraySetting

The specification for an array setting. The `itemDefinition` describes the element type.

## Contents
<a name="API_ArraySetting_Contents"></a>

 ** itemDefinition **   <a name="systemsmanagercloudextensions-Type-ArraySetting-itemDefinition"></a>
The definition of each element in the array.
Type: [SettingDefinition](API_SettingDefinition.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** maxLength **   <a name="systemsmanagercloudextensions-Type-ArraySetting-maxLength"></a>
The maximum number of elements in the array. The valid range is 1 to 100. This value must be at least `minLength`.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** minLength **   <a name="systemsmanagercloudextensions-Type-ArraySetting-minLength"></a>
The minimum number of elements in the array.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_ArraySetting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ArraySetting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ArraySetting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ArraySetting)
