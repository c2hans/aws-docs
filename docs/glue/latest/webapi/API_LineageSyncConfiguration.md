---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_LineageSyncConfiguration.html
---

# LineageSyncConfiguration

Configuration for synchronizing lineage from the external data source.

## Contents
<a name="API_LineageSyncConfiguration_Contents"></a>

 ** Status **   <a name="Glue-Type-LineageSyncConfiguration-Status"></a>
Whether lineage synchronization is `ENABLED` or `DISABLED`.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** ManagedCrawlerDetails **   <a name="Glue-Type-LineageSyncConfiguration-ManagedCrawlerDetails"></a>
Details of the managed crawler that performs lineage synchronization.
Type: [ManagedCrawlerDetails](API_ManagedCrawlerDetails.md) object
Required: No

 ** RefreshIntervalMinutes **   <a name="Glue-Type-LineageSyncConfiguration-RefreshIntervalMinutes"></a>
How often lineage is synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days).
Type: Integer
Valid Range: Minimum value of 1440. Maximum value of 10080.
Required: No

## See Also
<a name="API_LineageSyncConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/LineageSyncConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/LineageSyncConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/LineageSyncConfiguration)
