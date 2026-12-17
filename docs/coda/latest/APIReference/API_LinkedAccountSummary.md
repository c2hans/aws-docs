---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_LinkedAccountSummary.html
---

# LinkedAccountSummary

A linked account as returned by ListLinkedAccounts. For full detail, call GetLinkedAccount.

## Contents
<a name="API_LinkedAccountSummary_Contents"></a>

 ** CreatedAt **   <a name="CODA-Type-LinkedAccountSummary-CreatedAt"></a>
The date and time when the linked account was created.
Type: Timestamp
Required: Yes

 ** LinkedAccountArn **   <a name="CODA-Type-LinkedAccountSummary-LinkedAccountArn"></a>
The ARN of the linked account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-LinkedAccountSummary-UpdatedAt"></a>
The date and time when the linked account was last updated.
Type: Timestamp
Required: Yes

 ** DisplayName **   <a name="CODA-Type-LinkedAccountSummary-DisplayName"></a>
The display name that the service provider set for the linked account.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_LinkedAccountSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/LinkedAccountSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/LinkedAccountSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/LinkedAccountSummary)
