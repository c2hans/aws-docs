---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_StringFilter.html
---

# StringFilter

A list filter condition on a text attribute, such as a name, an ARN, or an account ID.

## Contents
<a name="API_StringFilter_Contents"></a>

 ** Comparison **   <a name="CODA-Type-StringFilter-Comparison"></a>
The comparison applied to `Value`.
Type: String
Valid Values: `EQUALS | CONTAINS`
Required: Yes

 ** Value **   <a name="CODA-Type-StringFilter-Value"></a>
The value to compare with the attribute. If the condition has no value, the request fails.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_StringFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/StringFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/StringFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/StringFilter)
