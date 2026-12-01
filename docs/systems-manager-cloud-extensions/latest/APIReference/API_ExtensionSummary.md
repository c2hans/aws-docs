---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ExtensionSummary.html
---

# ExtensionSummary

A summary of a released extension, returned in list operations.

## Contents
<a name="API_ExtensionSummary_Contents"></a>

 ** arn **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-arn"></a>
The Amazon Resource Name (ARN) of the extension.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:cloudextensions:[a-z0-9-]*:([0-9]{0,12}|aws):[a-z]+/[a-zA-Z0-9/_:-]+`
Required: Yes

 ** displayName **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-displayName"></a>
The display name of the extension.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\s\p{Cc}]([^\p{Cc}]*[^\s\p{Cc}])?`
Required: Yes

 ** id **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-id"></a>
The ID of the extension, in the form `namespace:name`, such as `aws:secretsmanager`.
Type: String
Length Constraints: Minimum length of 6. Maximum length of 49.
Pattern: `[a-z0-9]{3,16}:[a-z][a-z0-9]+([_-][a-z0-9]+)*`
Required: Yes

 ** releasedAt **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-releasedAt"></a>
The date and time when this version was released.
Type: Timestamp
Required: Yes

 ** version **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-version"></a>
The semantic version of this release.
Type: String
Pattern: `(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})\.(0|[1-9]\d{0,7})`
Required: Yes

 ** documentationLink **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-documentationLink"></a>
A link to external documentation for this extension.
Type: String
Length Constraints: Minimum length of 12. Maximum length of 256.
Pattern: `https://([a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}(/[a-zA-Z0-9._~-]+)*/?`
Required: No

 ** overview **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-overview"></a>
A short summary of what the extension does, suitable for a catalog listing.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^ \p{Cc}][^\p{Cc}]*`
Required: No

 ** releaseNotes **   <a name="systemsmanagercloudextensions-Type-ExtensionSummary-releaseNotes"></a>
The notes from the author that describe what changed in this release.
Type: String
Length Constraints: Minimum length of 12. Maximum length of 512.
Required: No

## See Also
<a name="API_ExtensionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ExtensionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ExtensionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ExtensionSummary)
