---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BranchBackend.html
---

# BranchBackend

The backend of a branch. Every member except Url is read from the backend each time you call GetBranch. If the backend can't be read, GetBranch fails with a ThrottlingException when the request is throttled, or with a server error otherwise.

## Contents
<a name="API_BranchBackend_Contents"></a>

 ** Auth **   <a name="amplifygen3-Type-BranchBackend-Auth"></a>
The authentication settings of the branch's live deployment, as a JSON document. These can differ from the environment's Backend.Auth settings, which take effect at the next deployment. Absent when the live deployment's configuration has no authentication settings, or when no deployment with backend settings has gone live.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32768.
Required: No

 ** DatabaseConfig **   <a name="amplifygen3-Type-BranchBackend-DatabaseConfig"></a>
The database settings that are in effect on the branch's database cluster. These are the settings that the most recent deployment applied, or the cluster's defaults if no deployment has set any. A deployment that changes them completes only after they are applied. They can differ from the environment's Backend.Database settings, which take effect at the next deployment. Absent before the branch has its own database cluster.
Type: [BranchDatabaseConfiguration](API_BranchDatabaseConfiguration.md) object
Required: No

 ** DatabaseConnection **   <a name="amplifygen3-Type-BranchBackend-DatabaseConnection"></a>
The connection details for the branch's database. Absent when connections aren't available for the branch, or before the branch has a database.
Type: [BranchDatabaseConnection](API_BranchDatabaseConnection.md) object
Required: No

 ** DatabaseUsage **   <a name="amplifygen3-Type-BranchBackend-DatabaseUsage"></a>
The latest usage sample of the branch's database, and the backend capacity unit hours that the database used this month. Absent before the first sample, or for a branch that was created by RestoreBranch.
Type: [BranchDatabaseUsage](API_BranchDatabaseUsage.md) object
Required: No

 ** Status **   <a name="amplifygen3-Type-BranchBackend-Status"></a>
The lifecycle status of the branch. Absent only when the status isn't one that this API recognizes.
Type: String
Valid Values: `READY | CREATING | DELETING | FAILED_TO_CREATE | PAUSING | PAUSED | RESUMING`
Required: No

 ** Url **   <a name="amplifygen3-Type-BranchBackend-Url"></a>
The URL of the branch's backend.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_BranchBackend_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BranchBackend)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BranchBackend)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BranchBackend)
