---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_UpdateOperation.html
---

# UpdateOperation

The operation `update` of a `ChangeSetOperation`. Its `properties` keys mean what they mean on `PutOperation`. An update of a node merges into the stored node: only the properties that you include change, and the others are kept.

## Contents
<a name="API_UpdateOperation_Contents"></a>

 ** entity **   <a name="context-Type-UpdateOperation-entity"></a>
The node or edge to change. A node's ID is built from its `nodeType` and identity properties, so `entity.nodeId` is a placeholder that must differ for each node in one write.
Type: [Entity](API_Entity.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** properties **   <a name="context-Type-UpdateOperation-properties"></a>
The properties to set, up to 50. `{}` when there are none. `ListChangeSetOperations` lists them as it lists those of `PutOperation`.
Type: String to [AnyValue](API_AnyValue.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_UpdateOperation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/UpdateOperation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/UpdateOperation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/UpdateOperation)
