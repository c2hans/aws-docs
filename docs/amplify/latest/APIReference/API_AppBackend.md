---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppBackend.html
---

# AppBackend

The backend settings for an app, with defaults applied.

## Contents
<a name="API_AppBackend_Contents"></a>

 ** DatabaseUsage **   <a name="amplifygen3-Type-AppBackend-DatabaseUsage"></a>
The usage of the backend's databases. Absent when the usage can't be read.
Type: [BackendDatabaseUsage](API_BackendDatabaseUsage.md) object
Required: No

 ** MigrationsDirectory **   <a name="amplifygen3-Type-AppBackend-MigrationsDirectory"></a>
The directory that contains the migration files, relative to the root of the source.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** Status **   <a name="amplifygen3-Type-AppBackend-Status"></a>
The status of the app's backend. The backend is created asynchronously, so wait until the status is READY before you deploy. Absent when the status can't be read. An absent status doesn't indicate a failure.
Type: String
Valid Values: `READY | CREATING | DELETING | PAUSING | PAUSED | RESUMING`
Required: No

## See Also
<a name="API_AppBackend_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppBackend)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppBackend)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppBackend)
