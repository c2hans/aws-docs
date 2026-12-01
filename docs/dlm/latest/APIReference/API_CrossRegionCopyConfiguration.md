---
source_url: https://docs.aws.amazon.com/dlm/latest/APIReference/API_CrossRegionCopyConfiguration.html
---

# CrossRegionCopyConfiguration

 **[MultiAvailabilityZone policies only]** Specifies the cross-Region copy settings for a MultiAvailabilityZone policy, including the copy interval and destination Regions.

## Contents
<a name="API_CrossRegionCopyConfiguration_Contents"></a>

 ** CopyInterval **   <a name="dlm-Type-CrossRegionCopyConfiguration-CopyInterval"></a>
Specifies how often the policy copies snapshots to the destination Regions. The first cross-Region copy is created after the first snapshot of the volume completes in-region. After that, the policy copies cross-Region at the specified interval, each time copying the most recent completed snapshot of the volume.
Type: [CopyInterval](API_CopyInterval.md) object
Required: No

 ** Destinations **   <a name="dlm-Type-CrossRegionCopyConfiguration-Destinations"></a>
The destination Regions for the snapshot copies, specified as a list of `CrossRegionCopyTarget`. You can specify up to 3 destinations. You can specify each Region only once, and you can't specify the Region in which the policy is created.
Type: Array of [CrossRegionCopyTarget](API_CrossRegionCopyTarget.md) objects
Array Members: Minimum number of 1 item. Maximum number of 3 items.
Required: No

## See Also
<a name="API_CrossRegionCopyConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dlm-2018-01-12/CrossRegionCopyConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dlm-2018-01-12/CrossRegionCopyConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dlm-2018-01-12/CrossRegionCopyConfiguration)
