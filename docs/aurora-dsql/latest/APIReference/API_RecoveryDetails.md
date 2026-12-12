---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_RecoveryDetails.html
---

# RecoveryDetails

Contains a cluster's point-in-time recovery settings and recovery window. You can recover a cluster to any point from `earliestRecoverableTime` to the current time. For a `DELETING` or `DELETED` cluster, that range ends at `deletionTime`. After you delete a cluster, you can recover it until `recoverableUntil`.

## Contents
<a name="API_RecoveryDetails_Contents"></a>

 ** recoveryPeriodInDays **   <a name="auroradsql-Type-RecoveryDetails-recoveryPeriodInDays"></a>
The number of days that you can recover the cluster to an earlier point in time. A value of 0 means that the cluster is opted out of point-in-time recovery.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 35.
Required: Yes

 ** earliestRecoverableTime **   <a name="auroradsql-Type-RecoveryDetails-earliestRecoverableTime"></a>
The earliest point in time that you can recover the cluster to. Absent when `recoveryPeriodInDays` is 0, and absent until the cluster first becomes `ACTIVE`.
Type: Timestamp
Required: No

 ** recoverableUntil **   <a name="auroradsql-Type-RecoveryDetails-recoverableUntil"></a>
The time until which you can restore a deleted cluster: its deletion time plus its recovery period. After this time, Aurora DSQL permanently deletes the cluster. Present only when the status is `DELETING` or `DELETED` and the cluster can still be recovered.
Type: Timestamp
Required: No

## See Also
<a name="API_RecoveryDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/RecoveryDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/RecoveryDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/RecoveryDetails)
