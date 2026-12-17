---
source_url: https://docs.aws.amazon.com/deadline-cloud/latest/APIReference/API_RegionSelectionConfiguration.html
---

# RegionSelectionConfiguration

Configures multi-Region selection using an explicit list of additional AWS Regions, beyond the Region of the fleet's farm.

## Contents
<a name="API_RegionSelectionConfiguration_Contents"></a>

 ** regions **   <a name="deadlinecloud-Type-RegionSelectionConfiguration-regions"></a>
The list of additional AWS Regions in which the fleet can launch workers. Each entry identifies one Region. To make the fleet single-Region, omit `multiRegionConfiguration`.
Type: Array of [RegionConfiguration](API_RegionConfiguration.md) objects
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: Yes

## See Also
<a name="API_RegionSelectionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/deadline-2023-10-12/RegionSelectionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/deadline-2023-10-12/RegionSelectionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/deadline-2023-10-12/RegionSelectionConfiguration)
