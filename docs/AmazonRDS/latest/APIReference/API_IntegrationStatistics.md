---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_IntegrationStatistics.html
---

# IntegrationStatistics

Statistics for an integration with an Amazon S3 Tables target, such as replication lag and table counts. The service returns them only when you describe a single integration.

## Contents
<a name="API_IntegrationStatistics_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** ReplicationLagMilliseconds **
The replication lag, in milliseconds, between the source and the Amazon S3 Tables target.
Type: Long
Required: No

 ** TablesDropped **
The number of tables that the integration has dropped from replication.
Type: Long
Required: No

 ** TablesErrored **
The number of tables that are in an error state.
Type: Long
Required: No

 ** TablesReplicating **
The number of tables that the integration is currently replicating.
Type: Long
Required: No

## See Also
<a name="API_IntegrationStatistics_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/IntegrationStatistics)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/IntegrationStatistics)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/IntegrationStatistics)
