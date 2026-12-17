---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_AccessGroupSummary.html
---

# AccessGroupSummary

An access group as returned by ListAccessGroups. For full detail, call GetAccessGroup.

## Contents
<a name="API_AccessGroupSummary_Contents"></a>

 ** AccessGroupArn **   <a name="CODA-Type-AccessGroupSummary-AccessGroupArn"></a>
The ARN of the access group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-AccessGroupSummary-CreatedAt"></a>
The date and time when the access group was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="CODA-Type-AccessGroupSummary-Name"></a>
The name of the access group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-AccessGroupSummary-UpdatedAt"></a>
The date and time when the access group was last updated.
Type: Timestamp
Required: Yes

## See Also
<a name="API_AccessGroupSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/AccessGroupSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/AccessGroupSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/AccessGroupSummary)
