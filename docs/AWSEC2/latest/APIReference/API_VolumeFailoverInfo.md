---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VolumeFailoverInfo.html
---

# VolumeFailoverInfo

Describes a single volume that was failed over, including its active and standby Availability Zones before and after the failover.

## Contents
<a name="API_VolumeFailoverInfo_Contents"></a>

 ** sourceActiveAvailabilityZone **
The name of the Availability Zone that was active before the failover.
Type: String
Required: No

 ** sourceActiveAvailabilityZoneId **
The ID of the Availability Zone that was active before the failover.
Type: String
Required: No

 ** SourceStandbyAvailabilityZoneSet.N **
The Availability Zone that was standby before the failover. Each entry includes the Availability Zone name and ID.
Type: Array of [FailoverAvailabilityZone](API_FailoverAvailabilityZone.md) objects
Required: No

 ** targetActiveAvailabilityZone **
The name of the Availability Zone that will become active after the failover.
Type: String
Required: No

 ** targetActiveAvailabilityZoneId **
The ID of the Availability Zone that will become active after the failover.
Type: String
Required: No

 ** TargetStandbyAvailabilityZoneSet.N **
The Availability Zone that will become standby after the failover. Each entry includes the Availability Zone name and ID.
Type: Array of [FailoverAvailabilityZone](API_FailoverAvailabilityZone.md) objects
Required: No

 ** volumeId **
The ID of the volume.
Type: String
Required: No

## See Also
<a name="API_VolumeFailoverInfo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VolumeFailoverInfo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VolumeFailoverInfo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VolumeFailoverInfo)
