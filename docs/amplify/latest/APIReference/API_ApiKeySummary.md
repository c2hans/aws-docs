---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ApiKeySummary.html
---

# ApiKeySummary

Summary information about an API key. The summary doesn't include the key value.

## Contents
<a name="API_ApiKeySummary_Contents"></a>

 ** ApiKeyId **   <a name="amplifygen3-Type-ApiKeySummary-ApiKeyId"></a>
The ID of the API key.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** CreatedAt **   <a name="amplifygen3-Type-ApiKeySummary-CreatedAt"></a>
The time at which the API key was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** Status **   <a name="amplifygen3-Type-ApiKeySummary-Status"></a>
The status of the API key.
Type: String
Valid Values: `ACTIVE | INACTIVE`
Required: Yes

 ** UpdatedAt **   <a name="amplifygen3-Type-ApiKeySummary-UpdatedAt"></a>
The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time.
Type: Timestamp
Required: Yes

## See Also
<a name="API_ApiKeySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ApiKeySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ApiKeySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ApiKeySummary)
