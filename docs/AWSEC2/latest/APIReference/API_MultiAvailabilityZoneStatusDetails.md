---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_MultiAvailabilityZoneStatusDetails.html
---

# MultiAvailabilityZoneStatusDetails

The status information related to a Multi-Availability Zone volume.

## Contents
<a name="API_MultiAvailabilityZoneStatusDetails_Contents"></a>

 ** catchupProgress **
When `replicationDataState` is `catching-up`, the data that was written to the active replica while the volume was out-of-sync is being replicated to the standby replica. This value is the percentage of that data that has been replicated, from 0 to 100.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

 ** catchupTotalBytes **
When `replicationDataState` is `catching-up`, the total number of bytes that were written to the active replica while the volume was out-of-sync and must be replicated to the standby replica. This value does not change during the catch-up. Use `catchupProgress` to monitor how much has been replicated.
Type: Long
Required: No

 ** failoverReadiness **
The readiness of the volume to fail over to its standby Availability Zone. Failover readiness reflects both the health of the standby Availability Zone infrastructure and the data replication state. This value is based on the most recent metric view and might not reflect the real-time state. If you need to fail over, call `FailoverVolumes`, which performs a real-time readiness check.
Valid values:
+  `ready`: The volume can fail over to its standby Availability Zone.
+  `not-ready`: The volume cannot fail over at this time.
+  `insufficient-data`: There is not enough data to determine failover readiness.
Type: String
Valid Values: `ready | not-ready | insufficient-data`
Required: No

 ** replicationDataState **
The state of data replication between the active and standby replicas of the volume.
Valid values:
+  `in-sync`: The standby replica maintains the same data as the active replica.
+  `catching-up`: Replication has resumed and is catching up on data that was written to the active replica while the volume was out-of-sync.
+  `out-of-sync`: Replication has stopped and the volume was out-of-sync.
+  `insufficient-data`: There is not enough data to determine the replication data state.
Type: String
Valid Values: `in-sync | out-of-sync | catching-up | insufficient-data`
Required: No

## See Also
<a name="API_MultiAvailabilityZoneStatusDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/MultiAvailabilityZoneStatusDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/MultiAvailabilityZoneStatusDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/MultiAvailabilityZoneStatusDetails)
