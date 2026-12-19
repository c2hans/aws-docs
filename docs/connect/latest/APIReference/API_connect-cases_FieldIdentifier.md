---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-cases_FieldIdentifier.html
---

# FieldIdentifier

Object for unique identifier of a field. Identify the field by `id` or `name`.

## Contents
<a name="API_connect-cases_FieldIdentifier_Contents"></a>

 ** id **   <a name="connect-Type-connect-cases_FieldIdentifier-id"></a>
Unique identifier of a field. Provide `id` or `name`, not both.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

 ** name **   <a name="connect-Type-connect-cases_FieldIdentifier-name"></a>
The name of the field. You can provide `name` instead of `id`. `PutCaseEventConfiguration` and `StartMergeCases` don't support `name`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `.*[\S]`
Required: No

## See Also
<a name="API_connect-cases_FieldIdentifier_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connectcases-2022-10-03/FieldIdentifier)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connectcases-2022-10-03/FieldIdentifier)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connectcases-2022-10-03/FieldIdentifier)
