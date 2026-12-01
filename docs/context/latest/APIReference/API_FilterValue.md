---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_FilterValue.html
---

# FilterValue

The value a condition compares with: a list for `in`, a single value otherwise.

## Contents
<a name="API_FilterValue_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** booleanValue **   <a name="context-Type-FilterValue-booleanValue"></a>
A Boolean value.
Type: Boolean
Required: No

 ** numberValue **   <a name="context-Type-FilterValue-numberValue"></a>
A number. It must be finite.
Type: Double
Required: No

 ** stringListValue **   <a name="context-Type-FilterValue-stringListValue"></a>
A list of 1 to 50 strings, each 1 to 2,048 characters. Valid only for an `in` condition.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** stringValue **   <a name="context-Type-FilterValue-stringValue"></a>
A string, 1 to 2,048 characters.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_FilterValue_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/FilterValue)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/FilterValue)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/FilterValue)
