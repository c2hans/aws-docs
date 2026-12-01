---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_AssetsSyncConfiguration.html
---

# AssetsSyncConfiguration

Configuration for synchronizing assets from the external data source.

## Contents
<a name="API_AssetsSyncConfiguration_Contents"></a>

 ** Status **   <a name="Glue-Type-AssetsSyncConfiguration-Status"></a>
Whether assets synchronization is `ENABLED` or `DISABLED`.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** ManagedCrawlerDetails **   <a name="Glue-Type-AssetsSyncConfiguration-ManagedCrawlerDetails"></a>
Details of the managed crawler that performs assets synchronization.
Type: [ManagedCrawlerDetails](API_ManagedCrawlerDetails.md) object
Required: No

 ** RefreshIntervalMinutes **   <a name="Glue-Type-AssetsSyncConfiguration-RefreshIntervalMinutes"></a>
How often assets are synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days).
Type: Integer
Valid Range: Minimum value of 1440. Maximum value of 10080.
Required: No

## See Also
<a name="API_AssetsSyncConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/AssetsSyncConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/AssetsSyncConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/AssetsSyncConfiguration)
