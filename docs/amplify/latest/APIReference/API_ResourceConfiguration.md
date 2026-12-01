---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ResourceConfiguration.html
---

# ResourceConfiguration

The resource configuration for an integration.

## Contents
<a name="API_ResourceConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Bedrock **   <a name="amplifygen3-Type-ResourceConfiguration-Bedrock"></a>
The Amazon Bedrock integration resource configuration.
Type: [BedrockConfiguration](API_BedrockConfiguration.md) object
Required: No

 ** Custom **   <a name="amplifygen3-Type-ResourceConfiguration-Custom"></a>
The custom integration resource configuration.
Type: [CustomConfiguration](API_CustomConfiguration.md) object
Required: No

 ** Dsql **   <a name="amplifygen3-Type-ResourceConfiguration-Dsql"></a>
The Amazon Aurora DSQL integration resource configuration.
Type: [DsqlConfiguration](API_DsqlConfiguration.md) object
Required: No

 ** S3 **   <a name="amplifygen3-Type-ResourceConfiguration-S3"></a>
The Amazon S3 integration resource configuration.
Type: [S3Configuration](API_S3Configuration.md) object
Required: No

## See Also
<a name="API_ResourceConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ResourceConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ResourceConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ResourceConfiguration)
