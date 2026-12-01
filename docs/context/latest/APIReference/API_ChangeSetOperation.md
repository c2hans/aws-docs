---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_ChangeSetOperation.html
---

# ChangeSetOperation

One operation of a change set. Exactly one member is set. `CreateChangeSet` takes it as the operation to write, `ListChangeSetOperations` returns it, and `UpdateChangeSet` takes it to name an operation to remove. Operation values are customer content. A member set beside an unknown one is used and the unknown one is ignored, as an `authorization` member is ignored. An item with no member set, or two, is refused with `ValidationException`. A client built from an older model receives a member it does not know as an unknown member.

## Contents
<a name="API_ChangeSetOperation_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** delete **   <a name="context-Type-ChangeSetOperation-delete"></a>
Removes a node or edge. A deleted node takes its unowned edges.
Type: [DeleteOperation](API_DeleteOperation.md) object
Required: No

 ** put **   <a name="context-Type-ChangeSetOperation-put"></a>
Writes a node or edge in full. Creates it if it does not exist.
Type: [PutOperation](API_PutOperation.md) object
Required: No

 ** update **   <a name="context-Type-ChangeSetOperation-update"></a>
Changes the properties of a node or edge. Like `put`, it creates a node that doesn't exist, and every reader of the agent context can read the node unless the request specifies `accessControlConfig`.
Type: [UpdateOperation](API_UpdateOperation.md) object
Required: No

## See Also
<a name="API_ChangeSetOperation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/ChangeSetOperation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/ChangeSetOperation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/ChangeSetOperation)
