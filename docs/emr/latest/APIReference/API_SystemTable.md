---
source_url: https://docs.aws.amazon.com/emr/latest/APIReference/API_SystemTable.html
---

# SystemTable

A system table and its status for a platform.

## Contents
<a name="API_SystemTable_Contents"></a>

 ** Status **   <a name="EMR-Type-SystemTable-Status"></a>
The status of the system table for the platform.
Type: String
Valid Values: `DISABLED | PROVISIONING | ACTIVE | FAILED`
Required: Yes

 ** TableType **   <a name="EMR-Type-SystemTable-TableType"></a>
The type of the system table.
Type: String
Valid Values: `JOB_RUNS | JOB_LIFECYCLE | SESSIONS | SESSION_LIFECYCLE`
Required: Yes

 ** StatusReason **   <a name="EMR-Type-SystemTable-StatusReason"></a>
Why the table is `FAILED`. Present only when `Status` is `FAILED`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_SystemTable_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticmapreduce-2009-03-31/SystemTable)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticmapreduce-2009-03-31/SystemTable)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticmapreduce-2009-03-31/SystemTable)
