---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilityDetail.html
---

# CapabilityDetail

A permission template that a service provider can delegate to a customer's accounts. A `DELEGATION_AND_ACCESS` capability provisions an IAM role; a `DELEGATION_ONLY` capability does not. A capability cannot be changed after creation.

## Contents
<a name="API_CapabilityDetail_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-CapabilityDetail-CapabilityArn"></a>
The ARN of the capability.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-CapabilityDetail-CreatedAt"></a>
The date and time when the capability was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="CODA-Type-CapabilityDetail-Name"></a>
The name of the capability.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** OwnerType **   <a name="CODA-Type-CapabilityDetail-OwnerType"></a>
The type of owner of the capability.
Type: String
Valid Values: `SERVICE_PROVIDER | AWS_MANAGED`
Required: Yes

 ** Type **   <a name="CODA-Type-CapabilityDetail-Type"></a>
The type of the capability.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-CapabilityDetail-UpdatedAt"></a>
The date and time when the capability was last updated.
Type: Timestamp
Required: Yes

 ** DefaultRoleName **   <a name="CODA-Type-CapabilityDetail-DefaultRoleName"></a>
The default name for the IAM role provisioned in linked accounts.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\w+=,.@-]+`
Required: No

 ** Description **   <a name="CODA-Type-CapabilityDetail-Description"></a>
A description of the capability.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** ManagedPolicyArns **   <a name="CODA-Type-CapabilityDetail-ManagedPolicyArns"></a>
The ARNs of the AWS managed policies attached to the role.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::aws:policy/([A-Za-z0-9.,+@=_-]+/)*[A-Za-z0-9.,+@=_-]+`
Required: No

 ** ParameterDefinitions **   <a name="CODA-Type-CapabilityDetail-ParameterDefinitions"></a>
The parameters that the capability accepts.
Type: Array of [CapabilityParameterDefinition](API_CapabilityParameterDefinition.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** PolicyDocument **   <a name="CODA-Type-CapabilityDetail-PolicyDocument"></a>
The inline IAM policy template of a `DELEGATION_AND_ACCESS` capability. String values can use `{{AccountId}}`, which resolves to the account that each role is created in, and `{{params.<name>}}`, where `<name>` is a parameter declared in `ParameterDefinitions`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 20480.
Pattern: `[\u0009\u000A\u000D\u0020-\u00FF]*`
Required: No

 ** Tags **   <a name="CODA-Type-CapabilityDetail-Tags"></a>
The tags attached to the capability.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## See Also
<a name="API_CapabilityDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilityDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilityDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilityDetail)
