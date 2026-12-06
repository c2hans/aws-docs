---
source_url: https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_GraphSessionConfiguration.html
---

# GraphSessionConfiguration

The compute configuration for a graph session.

## Contents
<a name="API_GraphSessionConfiguration_Contents"></a>

 ** minMemory **   <a name="neptunegraph-Type-GraphSessionConfiguration-minMemory"></a>
The minimum Session Neptune Capacity Units (s-NCUs) available to the graph session.
A graph session can burst up to 2x the configured min memory. For example, a `minMemory` of 4 can burst up to 8 s-NCUs, and a `minMemory` of 8 can burst up to 16 s-NCUs.
Type: Integer
Valid Range: Minimum value of 4. Maximum value of 8.
Required: No

## See Also
<a name="API_GraphSessionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/neptune-graph-2023-11-29/GraphSessionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/neptune-graph-2023-11-29/GraphSessionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/neptune-graph-2023-11-29/GraphSessionConfiguration)
