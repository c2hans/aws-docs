---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityProviderListEntry.html
---

# WorkloadIdentityProviderListEntry

Contains information about one workload identity provider. This data type is used as a response element in the [ListWorkloadIdentityProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviders.html) operation.

The entry is trimmed for enumeration, so a principal that is granted the list operation does not thereby read every provider's full configuration. To read a provider whole, call [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html).

## Contents
<a name="API_WorkloadIdentityProviderListEntry_Contents"></a>

 ** Arn **
The Amazon Resource Name (ARN) specifying the provider. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the * AWS General Reference*.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

 ** CreateDate **
The date and time, in ISO 8601 date-time format, when the provider was created.
Type: Timestamp
Required: Yes

 ** ProviderId **
The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with `AWPA` for an account-scoped provider and `AWPO` for an organization-scoped provider.
Type: String
Length Constraints: Minimum length of 16. Maximum length of 128.
Pattern: `[\w]+`
Required: Yes

 ** ProviderName **
The friendly name that identifies the provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[A-Za-z0-9_.-]+$`
Required: Yes

 ** ResourceScope **
The scope the provider was created at.
Type: String
Valid Values: `ACCOUNT | ORGANIZATION`
Required: Yes

 ** Scheme **
The naming scheme of the identifiers minted under the provider. `SPIFFE` roots every identifier at the provider's domain, and `NONE` renders the path alone.
Type: String
Valid Values: `NONE | SPIFFE`
Required: Yes

 ** Description **
The description of the provider. Present only when the provider carries one.
Type: String
Length Constraints: Maximum length of 255.
Pattern: `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$`
Required: No

 ** WorkloadIdentityDomain **
The rendered naming root of the provider. Present only when a domain is claimed.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$`
Required: No

## See Also
<a name="API_WorkloadIdentityProviderListEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityProviderListEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityProviderListEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityProviderListEntry)
