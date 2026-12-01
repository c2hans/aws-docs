---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_DeleteOperation.html
---

# DeleteOperation

The operation `delete` of a `ChangeSetOperation`.

## Contents
<a name="API_DeleteOperation_Contents"></a>

 ** entity **   <a name="context-Type-DeleteOperation-entity"></a>
The node or edge to remove.
Type: [Entity](API_Entity.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** properties **   <a name="context-Type-DeleteOperation-properties"></a>
An edge delete requires `edgeType`, which with the two node IDs names the edge. A node delete ignores `properties` on input, so a listed delete can be sent back. A property value over the `Metadata` input limit (a long list property of the deleted node) is refused before it is ignored. `ListChangeSetOperations` returns the properties the entity had when the change was made: a node's `nodeType` and `nodeName`, an edge's `edgeType`.
Type: String to [AnyValue](API_AnyValue.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

## See Also
<a name="API_DeleteOperation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/DeleteOperation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/DeleteOperation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/DeleteOperation)
