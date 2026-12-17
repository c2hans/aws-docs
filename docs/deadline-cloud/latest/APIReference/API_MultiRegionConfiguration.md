---
source_url: https://docs.aws.amazon.com/deadline-cloud/latest/APIReference/API_MultiRegionConfiguration.html
---

# MultiRegionConfiguration

Defines how a multi-Region service managed Amazon EC2 fleet selects the AWS Regions in which it launches workers.

## Contents
<a name="API_MultiRegionConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** regionSelection **   <a name="deadlinecloud-Type-MultiRegionConfiguration-regionSelection"></a>
Specifies the AWS Regions in which the fleet can launch workers in addition to the Region of the fleet's farm.
Type: [RegionSelectionConfiguration](API_RegionSelectionConfiguration.md) object
Required: No

## See Also
<a name="API_MultiRegionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/deadline-2023-10-12/MultiRegionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/deadline-2023-10-12/MultiRegionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/deadline-2023-10-12/MultiRegionConfiguration)
