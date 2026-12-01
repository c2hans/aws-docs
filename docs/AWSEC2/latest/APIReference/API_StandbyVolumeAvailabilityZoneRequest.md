---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_StandbyVolumeAvailabilityZoneRequest.html
---

# StandbyVolumeAvailabilityZoneRequest

A standby Availability Zone for a Multi-Availability Zone volume.

## Contents
<a name="API_StandbyVolumeAvailabilityZoneRequest_Contents"></a>

 ** AvailabilityZone **
The name of the standby Availability Zone. For example, `us-east-1a`.
Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both.
Type: String
Required: No

 ** AvailabilityZoneId **
The ID of the standby Availability Zone. For example, `use1-az1`.
Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both.
Type: String
Required: No

## See Also
<a name="API_StandbyVolumeAvailabilityZoneRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/StandbyVolumeAvailabilityZoneRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/StandbyVolumeAvailabilityZoneRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/StandbyVolumeAvailabilityZoneRequest)
