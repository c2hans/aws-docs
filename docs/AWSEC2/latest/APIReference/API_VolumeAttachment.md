---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VolumeAttachment.html
---

# VolumeAttachment

Describes volume attachment details.

## Contents
<a name="API_VolumeAttachment_Contents"></a>

 ** associatedResource **
The ARN of the AWS-managed resource to which the volume is attached.
Type: String
Required: No

 ** attachTime **
The time stamp when the attachment initiated.
Type: Timestamp
Required: No

 ** availabilityZone **
The name of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZone` (the active Availability Zone) and the standby Availability Zone in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZoneId` (the active Availability Zone) and the standby Availability Zone ID in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone.
Type: String
Required: No

 ** deleteOnTermination **
Indicates whether the EBS volume is deleted on instance termination.
Type: Boolean
Required: No

 ** device **
The device name.
If the volume is attached to an AWS-managed resource, this parameter returns `null`.
Type: String
Required: No

 ** ebsCardIndex **
The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0.
Type: Integer
Required: No

 ** instanceId **
The ID of the instance.
If the volume is attached to an AWS-managed resource, this parameter returns `null`.
Type: String
Required: No

 ** instanceOwningService **
The service principal of the AWS service that owns the underlying resource to which the volume is attached.
This parameter is returned only for volumes that are attached to AWS-managed resources.
Type: String
Required: No

 ** status **
The attachment state of the volume.
Type: String
Valid Values: `attaching | attached | detaching | detached | busy`
Required: No

 ** trimState **
A read-only value that indicates whether the volume is reporting TRIM support to the operating system for this attachment. Amazon EBS sets this value from the volume's `TrimOnAttach` setting when the volume attaches, and the value doesn't change for the life of the attachment. You can't set `TrimState` directly. To change it, modify `TrimOnAttach`, then detach and reattach the volume. For volumes with Multi-Attach enabled, each attachment has its own `TrimState`. This value isn't returned for unattached volumes.
Valid values:
+  `enabled`: The volume reports TRIM support to the operating system.
+  `disabled`: The volume does not report TRIM support to the operating system.
Type: String
Valid Values: `enabled | disabled`
Required: No

 ** volumeId **
The ID of the volume.
Type: String
Required: No

## See Also
<a name="API_VolumeAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VolumeAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VolumeAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VolumeAttachment)
