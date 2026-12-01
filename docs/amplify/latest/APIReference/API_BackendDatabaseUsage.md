---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BackendDatabaseUsage.html
---

# BackendDatabaseUsage

The usage across all of a backend's branch databases, including branches that were deleted.

## Contents
<a name="API_BackendDatabaseUsage_Contents"></a>

 ** LastUsedAt **   <a name="amplifygen3-Type-BackendDatabaseUsage-LastUsedAt"></a>
The time at which any of the backend's databases was last used, either by a new connection or by load on an existing connection. An open idle connection doesn't count as use. The value lags by a few minutes and is in ISO-8601 format. Absent when it isn't reported.
Type: Timestamp
Required: No

 ** MonthlyBackendCapacityUnitHours **   <a name="amplifygen3-Type-BackendDatabaseUsage-MonthlyBackendCapacityUnitHours"></a>
The backend capacity unit hours (BCU-hours) that the backend's databases used in the current calendar month (UTC), across all branches. The value is 0 when the databases used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. Only the Basic plan has a per-backend allowance that this value is compared with.
Type: Double
Required: No

## See Also
<a name="API_BackendDatabaseUsage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BackendDatabaseUsage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BackendDatabaseUsage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BackendDatabaseUsage)
