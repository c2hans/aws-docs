---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ProfileEntrySummary.html
---

# ProfileEntrySummary

A summary of a profile entry.

## Contents
<a name="API_ProfileEntrySummary_Contents"></a>

 ** arn **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-arn"></a>
The Amazon Resource Name (ARN) of the profile entry.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:cloudextensions:[a-z0-9-]*:([0-9]{0,12}|aws):[a-z]+/[a-zA-Z0-9/_:-]+`
Required: Yes

 ** createdAt **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-createdAt"></a>
The date and time when the profile entry was created.
Type: Timestamp
Required: Yes

 ** extensionDisplayName **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-extensionDisplayName"></a>
The display name of the extension that this entry references.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\s\p{Cc}]([^\p{Cc}]*[^\s\p{Cc}])?`
Required: Yes

 ** extensionId **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-extensionId"></a>
The ID of the extension that this entry references, such as `aws:secretsmanager`.
Type: String
Length Constraints: Minimum length of 6. Maximum length of 49.
Pattern: `[a-z0-9]{3,16}:[a-z][a-z0-9]+([_-][a-z0-9]+)*`
Required: Yes

 ** id **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-id"></a>
The ID of the profile entry, which the service generates.
Type: String
Pattern: `[a-z0-9]{10,63}`
Required: Yes

 ** name **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-name"></a>
The name of the profile entry, which is unique within the profile. The default is the name part of the extension ID.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32.
Pattern: `[a-z][a-z0-9]+([_-][a-z0-9]+)*`
Required: Yes

 ** profileId **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-profileId"></a>
The ID of the profile that this entry belongs to.
Type: String
Pattern: `[a-z0-9]{10,63}`
Required: Yes

 ** profileName **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-profileName"></a>
The name of the profile that this entry belongs to.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32.
Pattern: `[a-z][a-z0-9]+([_-][a-z0-9]+)*`
Required: Yes

 ** updatedAt **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-updatedAt"></a>
The date and time when the profile entry was last updated. This value is the same as `createdAt` until the first update.
Type: Timestamp
Required: Yes

 ** latestVersion **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-latestVersion"></a>
The latest released version of the extension, whether or not the version policy of the entry selects it.
Type: String
Pattern: `(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})`
Required: No

 ** resolvedVersion **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-resolvedVersion"></a>
The extension version that the version policy of the entry selects. The Cloud Extensions orchestrator runs this version.
Type: String
Pattern: `(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})`
Required: No

 ** versionPolicy **   <a name="systemsmanagercloudextensions-Type-ProfileEntrySummary-versionPolicy"></a>
The policy that controls which extension version this entry tracks, and how the entry adopts new releases.
Type: [VersionPolicy](API_VersionPolicy.md) object
Required: No

## See Also
<a name="API_ProfileEntrySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ProfileEntrySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ProfileEntrySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ProfileEntrySummary)
