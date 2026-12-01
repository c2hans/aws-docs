---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AliasSummary.html
---

# AliasSummary

Summary information for an alias.

## Contents
<a name="API_AliasSummary_Contents"></a>

 ** AliasArn **   <a name="amplifygen3-Type-AliasSummary-AliasArn"></a>
The Amazon Resource Name (ARN) of the alias.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** AliasName **   <a name="amplifygen3-Type-AliasSummary-AliasName"></a>
The name of the alias.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 128.
Pattern: `[a-z0-9][a-z0-9-]*[a-z0-9]`
Required: Yes

 ** CreatedAt **   <a name="amplifygen3-Type-AliasSummary-CreatedAt"></a>
The time at which the alias was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** Type **   <a name="amplifygen3-Type-AliasSummary-Type"></a>
The type of the alias.
Type: String
Valid Values: `ENVIRONMENT | BRANCH | PULL_REQUEST`
Required: Yes

 ** RoutingConfig **   <a name="amplifygen3-Type-AliasSummary-RoutingConfig"></a>
The traffic routing configuration.
Type: Array of [RoutingConfigEntry](API_RoutingConfigEntry.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** UpdatedAt **   <a name="amplifygen3-Type-AliasSummary-UpdatedAt"></a>
The time at which the alias was last updated. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** Url **   <a name="amplifygen3-Type-AliasSummary-Url"></a>
The URL of the alias.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_AliasSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AliasSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AliasSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AliasSummary)
