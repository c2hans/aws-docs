---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_MultiAvailabilityZoneVolumeConfigurationRequest.html
---

# MultiAvailabilityZoneVolumeConfigurationRequest

The Multi-Availability Zone configuration to apply to a volume.

## Contents
<a name="API_MultiAvailabilityZoneVolumeConfigurationRequest_Contents"></a>

 ** ConfigurationType **
The type of Multi-Availability Zone configuration for the volume.
Valid values: `multi-az-1`. For this configuration, the volume is synchronously replicated to a standby replica in a second Availability Zone.
Type: String
Valid Values: `multi-az-1`
Required: No

 ** StandbyAvailabilityZone.N **
The standby Availability Zone for the Multi-Availability Zone volume. You must specify exactly one.
Type: Array of [StandbyVolumeAvailabilityZoneRequest](API_StandbyVolumeAvailabilityZoneRequest.md) objects
Required: No

## See Also
<a name="API_MultiAvailabilityZoneVolumeConfigurationRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/MultiAvailabilityZoneVolumeConfigurationRequest)
