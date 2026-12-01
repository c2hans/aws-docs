---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_IngestionConfig.html
---

# IngestionConfig

Ingestion configuration a data producer uses to push data into this connection's agent contexts.

## Contents
<a name="API_IngestionConfig_Contents"></a>

 ** roleArn **   <a name="context-Type-IngestionConfig-roleArn"></a>
The IAM role in your account that a data producer assumes to push data into this connection's agent contexts. Your account must own the role.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:(aws|aws-cn|aws-us-gov):iam::[0-9]{12}:role/(?:[a-zA-Z0-9+=,.@_-]{1,512}/)*[a-zA-Z0-9+=,.@_-]{1,64}`
Required: Yes

## See Also
<a name="API_IngestionConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/IngestionConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/IngestionConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/IngestionConfig)
