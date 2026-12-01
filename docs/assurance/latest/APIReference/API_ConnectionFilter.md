---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ConnectionFilter.html
---

# ConnectionFilter

A filter criterion for `ListEnvironmentConnections`.

## Contents
<a name="API_ConnectionFilter_Contents"></a>

 ** name **   <a name="assurance-Type-ConnectionFilter-name"></a>
The connection attribute to match. The only valid value is `connection-type`, which matches the provider type of the connection, such as `s3`.
Type: String
Valid Values: `connection-type`
Required: Yes

 ** values **   <a name="assurance-Type-ConnectionFilter-values"></a>
The values to match the attribute against. A connection matches if its attribute equals any of the values.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:/=+@()-]*`
Required: Yes

## See Also
<a name="API_ConnectionFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ConnectionFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ConnectionFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ConnectionFilter)
