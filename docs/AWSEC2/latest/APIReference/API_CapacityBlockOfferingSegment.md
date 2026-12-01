---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CapacityBlockOfferingSegment.html
---

# CapacityBlockOfferingSegment

Describes an individual segment within a Capacity Block offering. Each segment represents a distinct block of capacity with its own Availability Zone, instance type, duration, pricing, and schedule.

## Contents
<a name="API_CapacityBlockOfferingSegment_Contents"></a>

 ** availabilityZone **
The Availability Zone of the Capacity Block offering segment.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone for the Capacity Block offering segment.
Type: String
Required: No

 ** capacityBlockDurationHours **
The number of hours for the duration of the Capacity Block offering segment.
Type: Integer
Required: No

 ** capacityBlockDurationMinutes **
The number of minutes for the duration of the Capacity Block offering segment.
Type: Integer
Required: No

 ** currencyCode **
The currency of the payment for the Capacity Block offering segment.
Type: String
Required: No

 ** endDate **
The end date of the Capacity Block offering segment.
Type: Timestamp
Required: No

 ** instanceCount **
The number of instances in the Capacity Block offering segment.
Type: Integer
Required: No

 ** instanceType **
The instance type of the Capacity Block offering segment.
Type: String
Required: No

 ** startDate **
The start date of the Capacity Block offering segment.
Type: Timestamp
Required: No

 ** upfrontFee **
The total price to be paid up front for the Capacity Block offering segment.
Type: String
Required: No

 ** zoneType **
The type of zone where the Capacity Block offering segment is available.
Type: String
Required: No

## See Also
<a name="API_CapacityBlockOfferingSegment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CapacityBlockOfferingSegment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CapacityBlockOfferingSegment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CapacityBlockOfferingSegment)
