---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_GlossaryTermItem.html
---

# GlossaryTermItem

A summary of a glossary term.

## Contents
<a name="API_GlossaryTermItem_Contents"></a>

 ** CreatedAt **   <a name="Glue-Type-GlossaryTermItem-CreatedAt"></a>
The timestamp at which the glossary term was created.
Type: Timestamp
Required: No

 ** Id **   <a name="Glue-Type-GlossaryTermItem-Id"></a>
The unique identifier of the glossary term.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 36.
Pattern: `^[a-z0-9]+$`
Required: No

 ** Name **   <a name="Glue-Type-GlossaryTermItem-Name"></a>
The name of the glossary term.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** ShortDescription **   <a name="Glue-Type-GlossaryTermItem-ShortDescription"></a>
The short description of the glossary term.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** UpdatedAt **   <a name="Glue-Type-GlossaryTermItem-UpdatedAt"></a>
The timestamp at which the glossary term was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_GlossaryTermItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/GlossaryTermItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/GlossaryTermItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/GlossaryTermItem)
