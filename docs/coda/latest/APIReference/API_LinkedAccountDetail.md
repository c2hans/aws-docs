---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_LinkedAccountDetail.html
---

# LinkedAccountDetail

A customer AWS account for which the service provider has at least one capability grant. IAM CODA creates the linked account when it first creates a grant for the account and deletes it when the service provider's last grant for the account ends. The display name and tags are set by the service provider; a linked account that is created again later starts without them.

## Contents
<a name="API_LinkedAccountDetail_Contents"></a>

 ** CreatedAt **   <a name="CODA-Type-LinkedAccountDetail-CreatedAt"></a>
The date and time when the linked account was created.
Type: Timestamp
Required: Yes

 ** LinkedAccountArn **   <a name="CODA-Type-LinkedAccountDetail-LinkedAccountArn"></a>
The ARN of the linked account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-LinkedAccountDetail-UpdatedAt"></a>
The date and time when the linked account was last updated.
Type: Timestamp
Required: Yes

 ** DisplayName **   <a name="CODA-Type-LinkedAccountDetail-DisplayName"></a>
The display name that the service provider set for the linked account.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

 ** Tags **   <a name="CODA-Type-LinkedAccountDetail-Tags"></a>
The tags attached to the linked account.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## See Also
<a name="API_LinkedAccountDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/LinkedAccountDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/LinkedAccountDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/LinkedAccountDetail)
