---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_S3TablePublishStatus.html
---

# S3TablePublishStatus

Describes the status of system table publishing to S3 Tables for a cluster.

## Contents
<a name="API_S3TablePublishStatus_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** EnabledAll **
 `true` if the cluster is enrolled in all current and future system tables rather than an explicit subset.
Type: Boolean
Required: No

 ** LastIngestionTimes **  LastIngestionTimes.entry.N.key (key)  LastIngestionTimes.entry.N.value (value)
A map whose keys are the names of the published system tables and whose values are the time each table last received data. Use this to judge data freshness.
Type: String to string map
Key Length Constraints: Maximum length of 2147483647.
Value Length Constraints: Maximum length of 2147483647.
Required: No

 ** S3TableGranularity **
The scope of system table publishing in effect. Possible values are `cluster` and `account`.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** S3TableNamespace **
The namespace in the S3 table bucket that holds the published tables.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** S3Tables.member.N **
The system tables currently being published.
Type: Array of strings
Length Constraints: Maximum length of 2147483647.
Required: No

## See Also
<a name="API_S3TablePublishStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/S3TablePublishStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/S3TablePublishStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/S3TablePublishStatus)
