---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AnyValue.html
---

# AnyValue

The value of a property on a node or an edge in an agent context. Exactly one member is set, and the member that is set determines the value's type.

## Contents
<a name="API_AnyValue_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** boolListValue **   <a name="context-Type-AnyValue-boolListValue"></a>
A list of up to 1,000 Boolean values.
Type: Array of booleans
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

 ** boolValue **   <a name="context-Type-AnyValue-boolValue"></a>
A Boolean value.
Type: Boolean
Required: No

 ** doubleListValue **   <a name="context-Type-AnyValue-doubleListValue"></a>
A list of up to 1,000 double-precision (64-bit) floating-point values.
Type: Array of doubles
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

 ** doubleValue **   <a name="context-Type-AnyValue-doubleValue"></a>
A double-precision (64-bit) floating-point value.
Type: Double
Required: No

 ** floatListValue **   <a name="context-Type-AnyValue-floatListValue"></a>
A list of up to 1,000 single-precision (32-bit) floating-point values.
Type: Array of floats
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

 ** floatValue **   <a name="context-Type-AnyValue-floatValue"></a>
A single-precision (32-bit) floating-point value.
Type: Float
Required: No

 ** intListValue **   <a name="context-Type-AnyValue-intListValue"></a>
A list of up to 1,000 32-bit signed integer values.
Type: Array of integers
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

 ** intValue **   <a name="context-Type-AnyValue-intValue"></a>
A 32-bit signed integer value.
Type: Integer
Required: No

 ** longListValue **   <a name="context-Type-AnyValue-longListValue"></a>
A list of up to 1,000 64-bit signed integer values.
Type: Array of longs
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

 ** longValue **   <a name="context-Type-AnyValue-longValue"></a>
A 64-bit signed integer value.
Type: Long
Required: No

 ** stringListValue **   <a name="context-Type-AnyValue-stringListValue"></a>
A list of up to 1,000 string values, each up to 2,048 characters.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

 ** stringValue **   <a name="context-Type-AnyValue-stringValue"></a>
A string value, up to 2,048 characters.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

## See Also
<a name="API_AnyValue_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AnyValue)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AnyValue)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AnyValue)
