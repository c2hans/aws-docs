---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilityParameterDefinition.html
---

# CapabilityParameterDefinition

A parameter that a capability accepts when it is delegated.

## Contents
<a name="API_CapabilityParameterDefinition_Contents"></a>

 ** Description **   <a name="CODA-Type-CapabilityParameterDefinition-Description"></a>
A description of the parameter.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: Yes

 ** IsRequired **   <a name="CODA-Type-CapabilityParameterDefinition-IsRequired"></a>
Specifies whether a value for the parameter is required.
Type: Boolean
Required: Yes

 ** Name **   <a name="CODA-Type-CapabilityParameterDefinition-Name"></a>
The name of the parameter.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** Source **   <a name="CODA-Type-CapabilityParameterDefinition-Source"></a>
The source of the parameter's value.
Type: String
Valid Values: `SERVICE_PROVIDER`
Required: Yes

 ** Type **   <a name="CODA-Type-CapabilityParameterDefinition-Type"></a>
The data type of the parameter's value.
Type: String
Valid Values: `STRING | NUMBER | BOOLEAN`
Required: Yes

## See Also
<a name="API_CapabilityParameterDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilityParameterDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilityParameterDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilityParameterDefinition)
