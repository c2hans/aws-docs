---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ProfileSummary.html
---

# ProfileSummary

A summary of a profile, returned in list operations.

## Contents
<a name="API_ProfileSummary_Contents"></a>

 ** arn **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-arn"></a>
The Amazon Resource Name (ARN) of the profile.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:cloudextensions:[a-z0-9-]*:([0-9]{0,12}|aws):[a-z]+/[a-zA-Z0-9/_:-]+`
Required: Yes

 ** createdAt **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-createdAt"></a>
The date and time when the profile was created.
Type: Timestamp
Required: Yes

 ** entryCount **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-entryCount"></a>
The number of entries in the profile.
Type: Integer
Required: Yes

 ** id **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-id"></a>
The ID of the profile, which the service generates.
Type: String
Pattern: `[a-z0-9]{10,63}`
Required: Yes

 ** name **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-name"></a>
The name of the profile.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32.
Pattern: `[a-z][a-z0-9]+([_-][a-z0-9]+)*`
Required: Yes

 ** updatedAt **   <a name="systemsmanagercloudextensions-Type-ProfileSummary-updatedAt"></a>
The date and time when the profile was last updated. This value is the same as `createdAt` until the first update.
Type: Timestamp
Required: Yes

## See Also
<a name="API_ProfileSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ProfileSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ProfileSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ProfileSummary)
