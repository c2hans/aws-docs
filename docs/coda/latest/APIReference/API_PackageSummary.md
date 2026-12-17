---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_PackageSummary.html
---

# PackageSummary

A package as returned by ListPackages. For full detail, call GetPackage.

## Contents
<a name="API_PackageSummary_Contents"></a>

 ** CapabilityArns **   <a name="CODA-Type-PackageSummary-CapabilityArns"></a>
The ARNs of the capabilities bundled in the package.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-PackageSummary-CreatedAt"></a>
The date and time when the package was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="CODA-Type-PackageSummary-Name"></a>
The name of the package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** OwnerType **   <a name="CODA-Type-PackageSummary-OwnerType"></a>
The type of owner of the package.
Type: String
Valid Values: `SERVICE_PROVIDER | AWS_MANAGED`
Required: Yes

 ** PackageArn **   <a name="CODA-Type-PackageSummary-PackageArn"></a>
The ARN of the package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):package/[a-z0-9]{1,64}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-PackageSummary-UpdatedAt"></a>
The date and time when the package was last updated.
Type: Timestamp
Required: Yes

 ** Description **   <a name="CODA-Type-PackageSummary-Description"></a>
A description of the package.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_PackageSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/PackageSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/PackageSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/PackageSummary)
