---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_MigrationStep.html
---

# MigrationStep

The database migration step of a deployment. A step with no migrations to apply succeeds with an empty list of applied migrations.

## Contents
<a name="API_MigrationStep_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-MigrationStep-Status"></a>
The status of the step.
Type: String
Valid Values: `NOT_STARTED | IN_PROGRESS | SUCCEEDED | FAILED`
Required: Yes

 ** AppliedMigrationNames **   <a name="amplifygen3-Type-MigrationStep-AppliedMigrationNames"></a>
The names of the migrations that the step applied.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 200 items.
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: No

 ** EndedAt **   <a name="amplifygen3-Type-MigrationStep-EndedAt"></a>
The time at which the step ended.
Type: Timestamp
Required: No

 ** SkippedMigrationNames **   <a name="amplifygen3-Type-MigrationStep-SkippedMigrationNames"></a>
The names of the migrations that the step skipped.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 200 items.
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: No

 ** StartedAt **   <a name="amplifygen3-Type-MigrationStep-StartedAt"></a>
The time at which the step started.
Type: Timestamp
Required: No

## See Also
<a name="API_MigrationStep_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/MigrationStep)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/MigrationStep)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/MigrationStep)
