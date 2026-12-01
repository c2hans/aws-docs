---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_ChangeSetReference.html
---

# ChangeSetReference

A reference to a change set that the task created. Read it with GetChangeSet.

## Contents
<a name="API_ChangeSetReference_Contents"></a>

 ** changeSetId **   <a name="context-Type-ChangeSetReference-changeSetId"></a>
The ID of a change set that the task created. Pass it to GetChangeSet to read the change set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

## See Also
<a name="API_ChangeSetReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/ChangeSetReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/ChangeSetReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/ChangeSetReference)
