---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_TaskOutput.html
---

# TaskOutput

One thing a task created: exactly one member.

## Contents
<a name="API_TaskOutput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** changeSet **   <a name="context-Type-TaskOutput-changeSet"></a>
A change set that the task created. Pass its `changeSetId` to GetChangeSet to read it.
Type: [ChangeSetReference](API_ChangeSetReference.md) object
Required: No

## See Also
<a name="API_TaskOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/TaskOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/TaskOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/TaskOutput)
