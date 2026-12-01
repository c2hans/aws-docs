---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_S3ConnectionKey.html
---

# S3ConnectionKey

Identifies an Amazon S3 connection.

## Contents
<a name="API_S3ConnectionKey_Contents"></a>

 ** sourceUri **   <a name="assurance-Type-S3ConnectionKey-sourceUri"></a>
The Amazon S3 URI of the connection. To find it, call `ListEnvironmentConnections` and read `s3.sourceUri`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9](/.*)?`
Required: Yes

## See Also
<a name="API_S3ConnectionKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/S3ConnectionKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/S3ConnectionKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/S3ConnectionKey)
