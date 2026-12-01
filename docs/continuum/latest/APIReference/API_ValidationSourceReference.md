---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ValidationSourceReference.html
---

# ValidationSourceReference

Source lines retained by the runtime, apart from secret redaction.

## Contents
<a name="API_ValidationSourceReference_Contents"></a>

 ** excerpt **   <a name="continuum-Type-ValidationSourceReference-excerpt"></a>
Exact source text read by the runtime, apart from secret redaction.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16384.
Required: Yes

 ** nodeId **   <a name="continuum-Type-ValidationSourceReference-nodeId"></a>
The diagram node supported by these lines.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z][A-Za-z0-9_]*`
Required: Yes

 ** path **   <a name="continuum-Type-ValidationSourceReference-path"></a>
File relative to the validation workspace root.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** startLine **   <a name="continuum-Type-ValidationSourceReference-startLine"></a>
First line, one-based and inclusive.
Type: Integer
Valid Range: Minimum value of 1.
Required: Yes

 ** endLine **   <a name="continuum-Type-ValidationSourceReference-endLine"></a>
Last line, inclusive. Absent means one line.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

## See Also
<a name="API_ValidationSourceReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ValidationSourceReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ValidationSourceReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ValidationSourceReference)
