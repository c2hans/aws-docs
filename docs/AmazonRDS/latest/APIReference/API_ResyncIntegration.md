---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_ResyncIntegration.html
---

# ResyncIntegration

Resynchronizes the data in an integration with an Amazon S3 Tables target. You can resynchronize all tables in the integration, or specify individual tables to resynchronize.

## Request Parameters
<a name="API_ResyncIntegration_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** IntegrationIdentifier **
The unique identifier of the integration to resynchronize.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_:\-\/]+`
Required: Yes

 ** FullResync **
Specifies whether to resynchronize all tables in the integration. Specify either `FullResync` or `Tables`, but not both.
Type: Boolean
Required: No

 **Tables.member.N**
The tables to resynchronize. Each entry is `database.schema.table`, `database.schema.*`, or `database.*.*`. You can specify up to 99 entries. Specify either `Tables` or `FullResync`, but not both.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `([a-zA-Z0-9_-]+|[*])([.]([a-zA-Z0-9_-]+|[*]))*`
Required: No

## Response Elements
<a name="API_ResyncIntegration_ResponseElements"></a>

The following elements are returned by the service.

 **AdditionalEncryptionContext** AdditionalEncryptionContext.entry.N.key (key)AdditionalEncryptionContext.entry.N.value (value)
The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the * AWS Key Management Service Developer Guide*.
Type: String to string map

 ** CreateTime **
The time when the integration was created, in Universal Coordinated Time (UTC).
Type: Timestamp

 ** DataFilter **
Data filters for the integration. These filters determine which tables from the source database are sent to the target Amazon Redshift data warehouse.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 25600.
Pattern: `[a-zA-Z0-9_ "\\\-$,*.:?+\/]*`

 ** DataRules **
Data rules for the integration, provided as a JSON string.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2097152.

 ** Description **
A description of the integration.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1000.
Pattern: `.*`

 ** ErrorMessage **
A message describing any error that occurred for the integration.
Type: String

 **Errors.IntegrationError.N**
Any errors associated with the integration.
Type: Array of [IntegrationError](API_IntegrationError.md) objects

 ** IntegrationArn **
The ARN of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`

 ** IntegrationCreateTime **
The time when the integration was created, in Universal Coordinated Time (UTC).
Type: Timestamp

 ** IntegrationName **
The name of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`

 ** KMSKeyId **
The AWS Key Management System (AWS KMS) key identifier for the key used to to encrypt the integration.
Type: String

 ** SourceArn **
The Amazon Resource Name (ARN) of the database used as the source for replication.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:(cluster|db):[a-z][a-z0-9]*(-[a-z0-9]+)*`

 ** Statistics **
Replication statistics for the integration. The service returns this field only for integrations with an Amazon S3 Tables target, and only when you describe a single integration.
Type: [IntegrationStatistics](API_IntegrationStatistics.md) object

 ** Status **
The current status of the integration.
Type: String
Valid Values: `creating | active | modifying | failed | deleting | syncing | needs_attention`

 **Tags.Tag.N**
A list of tags.
For more information, see [Tagging Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the *Amazon RDS User Guide* or [Tagging Amazon Aurora and Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html) in the *Amazon Aurora User Guide*.
Type: Array of [Tag](API_Tag.md) objects

 ** TargetArn **
The ARN of the Redshift data warehouse used as the target for replication.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.

## Errors
<a name="API_ResyncIntegration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** IntegrationConflictOperationFault **
A conflicting conditional operation is currently in progress against this resource. Typically occurs when there are multiple requests being made to the same resource at the same time, and these requests conflict with each other.
HTTP Status Code: 400

 ** IntegrationNotFoundFault **
The specified integration could not be found.
HTTP Status Code: 404

 ** InvalidIntegrationStateFault **
The integration is in an invalid state and can't perform the requested operation.
HTTP Status Code: 400

## See Also
<a name="API_ResyncIntegration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/ResyncIntegration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/ResyncIntegration)
