---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-cases_FieldItem.html
---

# FieldItem

Object for field related information. In a request, identify the field by `id` or `name`.

## Contents
<a name="API_connect-cases_FieldItem_Contents"></a>

 ** id **   <a name="connect-Type-connect-cases_FieldItem-id"></a>
Unique identifier of a field. In a request, provide `id` or `name`, not both.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

 ** name **   <a name="connect-Type-connect-cases_FieldItem-name"></a>
The name of the field. In a request, you can provide `name` instead of `id`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `.*[\S]`
Required: No

## See Also
<a name="API_connect-cases_FieldItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connectcases-2022-10-03/FieldItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connectcases-2022-10-03/FieldItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connectcases-2022-10-03/FieldItem)
