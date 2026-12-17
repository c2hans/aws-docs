---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_ParameterValue.html
---

# ParameterValue

A value supplied for a capability parameter.

## Contents
<a name="API_ParameterValue_Contents"></a>

 ** Name **   <a name="CODA-Type-ParameterValue-Name"></a>
The name of the parameter, which must match one of the capability's parameter definitions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** Value **   <a name="CODA-Type-ParameterValue-Value"></a>
The value of the parameter, which must match the parameter's declared type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9 _.,@/=+-]+`
Required: Yes

## See Also
<a name="API_ParameterValue_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/ParameterValue)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/ParameterValue)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/ParameterValue)
