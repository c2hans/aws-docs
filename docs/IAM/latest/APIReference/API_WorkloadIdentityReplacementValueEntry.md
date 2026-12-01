---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityReplacementValueEntry.html
---

# WorkloadIdentityReplacementValueEntry

Contains one entry of the `ReplacementValues` map of a [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html) object.

## Contents
<a name="API_WorkloadIdentityReplacementValueEntry_Contents"></a>

 ** Values.member.N **
The values this entry supplies to the template definition.
The value is a list rather than a single string because a policy condition routinely takes several values.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

## See Also
<a name="API_WorkloadIdentityReplacementValueEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityReplacementValueEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityReplacementValueEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityReplacementValueEntry)
