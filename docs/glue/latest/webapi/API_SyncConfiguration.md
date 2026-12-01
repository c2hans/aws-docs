---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_SyncConfiguration.html
---

# SyncConfiguration

Configures how a federated catalog is kept in sync with its external data source.

## Contents
<a name="API_SyncConfiguration_Contents"></a>

 ** RoleArn **   <a name="Glue-Type-SyncConfiguration-RoleArn"></a>
The ARN of the IAM role that AWS Glue assumes to synchronize the federated catalog.
Type: String
Pattern: `^arn:aws(-(cn|us-gov|eusc|iso(-[bef])?))?:iam::[0-9]{12}:role/.+`
Required: Yes

 ** AssetsSyncConfiguration **   <a name="Glue-Type-SyncConfiguration-AssetsSyncConfiguration"></a>
Configuration for synchronizing assets, such as databases and tables.
Type: [AssetsSyncConfiguration](API_AssetsSyncConfiguration.md) object
Required: No

 ** LineageSyncConfiguration **   <a name="Glue-Type-SyncConfiguration-LineageSyncConfiguration"></a>
Configuration for synchronizing lineage.
Type: [LineageSyncConfiguration](API_LineageSyncConfiguration.md) object
Required: No

## See Also
<a name="API_SyncConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/SyncConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/SyncConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/SyncConfiguration)
