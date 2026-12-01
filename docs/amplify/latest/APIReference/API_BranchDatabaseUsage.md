---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BranchDatabaseUsage.html
---

# BranchDatabaseUsage

The usage of a branch's database, sampled once per sampling window of a few minutes. Sampling stops while the backend is paused. A member is absent when its value isn't reported.

## Contents
<a name="API_BranchDatabaseUsage_Contents"></a>

 ** Connections **   <a name="amplifygen3-Type-BranchDatabaseUsage-Connections"></a>
The number of sessions, including idle sessions, that were connected to the database at the time of SampledAt.
Type: Integer
Required: No

 ** LastUsedAt **   <a name="amplifygen3-Type-BranchDatabaseUsage-LastUsedAt"></a>
The end of the most recent sampling window in which the database was used, either by a new connection or by load on an existing connection. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** MonthlyBackendCapacityUnitHours **   <a name="amplifygen3-Type-BranchDatabaseUsage-MonthlyBackendCapacityUnitHours"></a>
The backend capacity unit hours (BCU-hours) that the branch's database used in the current calendar month (UTC). This value is the branch's share of the backend's MonthlyBackendCapacityUnitHours and is counted the same way. The value is 0 when the database used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. It is absent when the value can't be read.
Type: Double
Required: No

 ** SampledAt **   <a name="amplifygen3-Type-BranchDatabaseUsage-SampledAt"></a>
The end of the most recent sampling window in which one of these values changed. For a branch with steady usage, this time can be old even though the values are current. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** StorageBytes **   <a name="amplifygen3-Type-BranchDatabaseUsage-StorageBytes"></a>
The size of the database, in bytes. The database's storage limit applies to this size.
Type: Long
Required: No

## See Also
<a name="API_BranchDatabaseUsage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BranchDatabaseUsage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BranchDatabaseUsage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BranchDatabaseUsage)
