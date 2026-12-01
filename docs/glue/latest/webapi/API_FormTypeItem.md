---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_FormTypeItem.html
---

# FormTypeItem

A summary of a form type.

## Contents
<a name="API_FormTypeItem_Contents"></a>

 ** Id **   <a name="Glue-Type-FormTypeItem-Id"></a>
The identifier of the form type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `^(?![\.:])([\w.]+(::))?[A-Z]\w*$`
Required: No

 ** Name **   <a name="Glue-Type-FormTypeItem-Name"></a>
The name of the form type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[A-Z]\w*$`
Required: No

 ** UpdatedAt **   <a name="Glue-Type-FormTypeItem-UpdatedAt"></a>
The timestamp at which the form type was last updated. This value is not returned for built-in form types.
Type: Timestamp
Required: No

## See Also
<a name="API_FormTypeItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/FormTypeItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/FormTypeItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/FormTypeItem)
