---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseConfigRequest.html
---

# DatabaseConfigRequest

The database settings to apply to an environment. A member that you omit uses the plan's default. A value above your plan's limit causes the next deployment to fail.

## Contents
<a name="API_DatabaseConfigRequest_Contents"></a>

 ** BackupRetentionDays **   <a name="amplifygen3-Type-DatabaseConfigRequest-BackupRetentionDays"></a>
The number of days to keep automated backups. This is also how far back the environment's database can be restored.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 35.
Required: No

 ** MaxBackendCapacityUnits **   <a name="amplifygen3-Type-DatabaseConfigRequest-MaxBackendCapacityUnits"></a>
The maximum number of backend capacity units that the environment's database can scale to.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 256.
Required: No

## See Also
<a name="API_DatabaseConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseConfigRequest)
