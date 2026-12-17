---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_AccessGroupDetail.html
---

# AccessGroupDetail

An access group. The resource policy of an access group controls which principals can call the IssueGrantContext operation of IAM CODA Access for the capability grants associated with it. To get the resource policy, call GetAccessGroupPolicy.

## Contents
<a name="API_AccessGroupDetail_Contents"></a>

 ** AccessGroupArn **   <a name="CODA-Type-AccessGroupDetail-AccessGroupArn"></a>
The ARN of the access group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-AccessGroupDetail-CreatedAt"></a>
The date and time when the access group was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="CODA-Type-AccessGroupDetail-Name"></a>
The name of the access group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-AccessGroupDetail-UpdatedAt"></a>
The date and time when the access group was last updated.
Type: Timestamp
Required: Yes

 ** Description **   <a name="CODA-Type-AccessGroupDetail-Description"></a>
A description of the access group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** Tags **   <a name="CODA-Type-AccessGroupDetail-Tags"></a>
The tags attached to the access group.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## See Also
<a name="API_AccessGroupDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/AccessGroupDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/AccessGroupDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/AccessGroupDetail)
