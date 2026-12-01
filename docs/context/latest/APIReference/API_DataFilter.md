---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_DataFilter.html
---

# DataFilter

The filters for a connection mapping. An asset matches if it matches any filter in the list.

## Contents
<a name="API_DataFilter_Contents"></a>

 ** filters **   <a name="context-Type-DataFilter-filters"></a>
The filters. An asset matches if it matches at least one filter in the list. If the list is absent or empty, every asset matches.
Type: Array of [Filter](API_Filter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_DataFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/DataFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/DataFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/DataFilter)
