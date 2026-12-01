---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_PutOperation.html
---

# PutOperation

The `put` operation of a `ChangeSetOperation`, which writes a node or an edge. A put of a node replaces the stored node: properties that you don't include are removed. To change only some properties, use `UpdateOperation`. On `CreateChangeSet`, the reserved `properties` keys work as follows:
+ An edge names its endpoints in `entity.edgeId` and its type in `properties.edgeType`, which is required and isn't stored as a property. The type is up to 128 characters in one or more segments separated by `::`. Each segment starts with an uppercase letter and contains only uppercase letters, digits, and underscores, for example `HAS_COLUMN`. AWS Context refuses `nodeType` and `nodeName` on an edge.
+ An edge carries at most 49 customer properties, because `edgeType` counts toward the limit of 50 `properties` entries.
+  `edgeType` can't be `MAPPED_TO`, which is reserved for the ontology links that AWS Context writes. `CreateChangeSet` refuses it with `ValidationException`.
+ A node needs no `entity`, and AWS Context refuses `edgeType` on a node. AWS Context builds a node's ID from its `nodeType` and identity properties, using the ID rules of the node type's ontology, and ignores any `entity.nodeId` that you send. An edge names its endpoints by these built IDs.
+ An `authorization` member in the item is unknown and ignored, so no access control is applied from it.

## Contents
<a name="API_PutOperation_Contents"></a>

 ** properties **   <a name="context-Type-PutOperation-properties"></a>
Up to 50 properties. `{}` when there are none. A node requires `nodeType`. An edge requires `edgeType`. `ListChangeSetOperations` returns the operation's properties as stored, plus `edgeType` on an edge and the recorded `nodeType` / `nodeName` on a node (a written `nodeType`, or a name under `nodeName`, `name`, `title` or `displayName`, wins), in key order after those. AWS Context doesn't list stored keys that aren't customer content (`aws:*`, `~*`, and an edge's identity keys), or a property cut by the 50-entry cap. `UpdateChangeSet` cannot remove such an item.
Type: String to [AnyValue](API_AnyValue.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

 ** entity **   <a name="context-Type-PutOperation-entity"></a>
Names the edge to write in `entity.edgeId`. Required for an edge. Omit it to write a node: a node's ID comes from its properties, so AWS Context ignores `entity.nodeId`. `ListChangeSetOperations` returns a node put's `entity.nodeId` as a placeholder of the form `~operations/<index>`, which isn't the node's ID in the agent context.
Type: [Entity](API_Entity.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_PutOperation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/PutOperation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/PutOperation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/PutOperation)
