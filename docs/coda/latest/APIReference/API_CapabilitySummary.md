---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilitySummary.html
---

# CapabilitySummary

A capability as returned by ListCapabilities. For full detail, call GetCapability.

## Contents
<a name="API_CapabilitySummary_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-CapabilitySummary-CapabilityArn"></a>
The ARN of the capability.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-CapabilitySummary-CreatedAt"></a>
The date and time when the capability was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="CODA-Type-CapabilitySummary-Name"></a>
The name of the capability.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** OwnerType **   <a name="CODA-Type-CapabilitySummary-OwnerType"></a>
The type of owner of the capability.
Type: String
Valid Values: `SERVICE_PROVIDER | AWS_MANAGED`
Required: Yes

 ** Type **   <a name="CODA-Type-CapabilitySummary-Type"></a>
The type of the capability.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-CapabilitySummary-UpdatedAt"></a>
The date and time when the capability was last updated.
Type: Timestamp
Required: Yes

 ** DefaultRoleName **   <a name="CODA-Type-CapabilitySummary-DefaultRoleName"></a>
The default name for the IAM role provisioned in linked accounts.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\w+=,.@-]+`
Required: No

 ** Description **   <a name="CODA-Type-CapabilitySummary-Description"></a>
A description of the capability.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_CapabilitySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilitySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilitySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilitySummary)
