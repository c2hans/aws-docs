---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_SqlTableReference.html
---

# SqlTableReference

One table the statement reads. Exactly one member is set. Every table must belong to the requested connection in this agent context.

## Contents
<a name="API_SqlTableReference_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** glueTableArn **   <a name="context-Type-SqlTableReference-glueTableArn"></a>
An AWS Glue table, by its fully qualified AWS Glue table ARN, in your account and the current Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:glue:[a-z0-9-]+:\d{12}:table/[^\s]+`
Required: No

## See Also
<a name="API_SqlTableReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/SqlTableReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/SqlTableReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/SqlTableReference)
