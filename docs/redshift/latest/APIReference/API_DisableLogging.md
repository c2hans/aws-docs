---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_DisableLogging.html
---

# DisableLogging

Stops logging information, such as queries and connection attempts, for the specified Amazon Redshift cluster.

## Request Parameters
<a name="API_DisableLogging_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** ClusterIdentifier **
The identifier of the cluster on which logging is to be stopped.
Example: `examplecluster`
Type: String
Length Constraints: Maximum length of 2147483647.
Required: Yes

 ** LogDestinationType **
The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. When set to `s3table`, stops system table publishing. When omitted, the operation disables audit logging.
Type: String
Valid Values: `s3 | cloudwatch | s3table`
Required: No

 **LogExports.member.N**
The collection of log types to stop exporting. When `LogDestinationType` is `s3table`, the values are the names of the system tables to stop publishing. Omitting this parameter or passing `all` stops publishing all system tables.
Type: Array of strings
Length Constraints: Maximum length of 2147483647.
Required: No

## Response Elements
<a name="API_DisableLogging_ResponseElements"></a>

The following elements are returned by the service.

 ** BucketName **
The name of the S3 bucket where the log files are stored.
Type: String
Length Constraints: Maximum length of 2147483647.

 ** LastFailureMessage **
The message indicating that logs failed to be delivered.
Type: String
Length Constraints: Maximum length of 2147483647.

 ** LastFailureTime **
The last time when logs failed to be delivered.
Type: Timestamp

 ** LastSuccessfulDeliveryTime **
The last time that logs were delivered.
Type: Timestamp

 ** LogDestinationType **
The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`.
Type: String
Valid Values: `s3 | cloudwatch | s3table`

 **LogExports.member.N**
The collection of exported log types. When `LogDestinationType` is `s3` or `cloudwatch`, possible values are `connectionlog`, `useractivitylog`, and `userlog`. When `LogDestinationType` is `s3table`, the values are the names of the system tables being published.
Type: Array of strings
Length Constraints: Maximum length of 2147483647.

 ** LoggingEnabled **
 `true` if logging is on, `false` if logging is off.
Type: Boolean

 ** S3KeyPrefix **
The prefix applied to the log file names.
Type: String
Length Constraints: Maximum length of 256.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`

 ** S3Tables **
The status of system table publishing to S3 Tables. This field is populated only when system table publishing is active.
Type: [S3TablePublishStatus](API_S3TablePublishStatus.md) object

## Errors
<a name="API_DisableLogging_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** ClusterNotFound **
The `ClusterIdentifier` parameter does not refer to an existing cluster.
HTTP Status Code: 404

 ** InvalidClusterState **
The specified cluster is not in the `available` state.
HTTP Status Code: 400

 ** UnsupportedOperation **
The requested operation isn't supported.
HTTP Status Code: 400

## See Also
<a name="API_DisableLogging_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-2012-12-01/DisableLogging)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/DisableLogging)
