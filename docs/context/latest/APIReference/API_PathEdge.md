---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_PathEdge.html
---

# PathEdge

An edge on the path from the seed node to a neighbor node, with the edge's properties.

## Contents
<a name="API_PathEdge_Contents"></a>

 ** edgeId **   <a name="context-Type-PathEdge-edgeId"></a>
Edge identity: the (from, to) node pair. Edges have no standalone ID. The edge type, `edgeType`, is carried in properties.
Type: [EdgeIdentifier](API_EdgeIdentifier.md) object
Required: Yes

 ** properties **   <a name="context-Type-PathEdge-properties"></a>
Arbitrary key-value properties stored on this edge.
Type: String to [AnyValue](API_AnyValue.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

## See Also
<a name="API_PathEdge_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/PathEdge)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/PathEdge)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/PathEdge)
