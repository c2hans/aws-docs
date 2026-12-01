---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_GlossaryItem.html
---

# GlossaryItem

A summary of a business glossary.

## Contents
<a name="API_GlossaryItem_Contents"></a>

 ** CreatedAt **   <a name="Glue-Type-GlossaryItem-CreatedAt"></a>
The timestamp at which the glossary was created.
Type: Timestamp
Required: No

 ** Description **   <a name="Glue-Type-GlossaryItem-Description"></a>
The description of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** Id **   <a name="Glue-Type-GlossaryItem-Id"></a>
The unique identifier of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 36.
Pattern: `^[a-z0-9]+$`
Required: No

 ** Name **   <a name="Glue-Type-GlossaryItem-Name"></a>
The name of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** UpdatedAt **   <a name="Glue-Type-GlossaryItem-UpdatedAt"></a>
The timestamp at which the glossary was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_GlossaryItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/GlossaryItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/GlossaryItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/GlossaryItem)
