---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_MultiAvailabilityZoneVolumeConfigurationModifyRequest.html
---

# MultiAvailabilityZoneVolumeConfigurationModifyRequest

The Multi-Availability Zone configuration to apply when modifying a volume.

## Contents
<a name="API_MultiAvailabilityZoneVolumeConfigurationModifyRequest_Contents"></a>

 ** ConfigurationType **
The type of Multi-Availability Zone configuration for the volume. To change the standby Availability Zone, you do not need to specify this parameter, only `StandbyAvailabilityZones`.
Valid values: `multi-az-1`
Type: String
Valid Values: `multi-az-1`
Required: No

 ** ForceDetachStandby **
Specifies whether to force-detach the volume from any instance in the current standby Availability Zone as part of relocating the standby replica. Before EBS can relocate the standby replica, the volume must be detached from the current standby Availability Zone. Set this parameter to `true` to have EBS detach it for you instead of detaching it yourself first. If the volume is attached and you do not set this parameter, the request fails. Setting it to `true` is highly recommended when the standby Availability Zone is unavailable, because a normal detach might not complete.
Type: Boolean
Required: No

 ** StandbyAvailabilityZone.N **
The Availability Zone to move the standby replica to. You must specify exactly one.
Type: Array of [StandbyVolumeAvailabilityZoneRequest](API_StandbyVolumeAvailabilityZoneRequest.md) objects
Required: No

## See Also
<a name="API_MultiAvailabilityZoneVolumeConfigurationModifyRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationModifyRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationModifyRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationModifyRequest)
