---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ManagedPolicySummary.html
---

# ManagedPolicySummary

Metadata for a read-only policy managed by an AWS service.

## Contents
<a name="API_ManagedPolicySummary_Contents"></a>

 ** arn **   <a name="continuum-Type-ManagedPolicySummary-arn"></a>
The ARN of the service-managed policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}`
Required: Yes

 ** id **   <a name="continuum-Type-ManagedPolicySummary-id"></a>
The ID of the service-managed policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** managedBy **   <a name="continuum-Type-ManagedPolicySummary-managedBy"></a>
The AWS service that manages the policy, as a service principal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9-]+(\.[a-z0-9-]+)*\.amazonaws\.com`
Required: Yes

 ** name **   <a name="continuum-Type-ManagedPolicySummary-name"></a>
The display name of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_.-]*`
Required: Yes

 ** policyType **   <a name="continuum-Type-ManagedPolicySummary-policyType"></a>
Identifies this entry as a service-managed policy.
Type: String
Valid Values: `CUSTOMER_MANAGED | SERVICE_MANAGED`
Required: Yes

## See Also
<a name="API_ManagedPolicySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ManagedPolicySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ManagedPolicySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ManagedPolicySummary)
