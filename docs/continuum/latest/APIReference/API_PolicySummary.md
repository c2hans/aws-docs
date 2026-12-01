---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_PolicySummary.html
---

# PolicySummary

Metadata returned by ListSupplyChainPolicies. Use GetSupplyChainPolicy to retrieve rules and description.

## Contents
<a name="API_PolicySummary_Contents"></a>

 ** arn **   <a name="continuum-Type-PolicySummary-arn"></a>
The ARN of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}`
Required: Yes

 ** createdAt **   <a name="continuum-Type-PolicySummary-createdAt"></a>
The time the policy was created.
Type: Timestamp
Required: Yes

 ** id **   <a name="continuum-Type-PolicySummary-id"></a>
The ID of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** name **   <a name="continuum-Type-PolicySummary-name"></a>
The display name of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_.-]*`
Required: Yes

 ** policyType **   <a name="continuum-Type-PolicySummary-policyType"></a>
Identifies this entry as a customer-managed policy.
Type: String
Valid Values: `CUSTOMER_MANAGED | SERVICE_MANAGED`
Required: Yes

 ** updatedAt **   <a name="continuum-Type-PolicySummary-updatedAt"></a>
The time the policy was last updated.
Type: Timestamp
Required: Yes

## See Also
<a name="API_PolicySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/PolicySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/PolicySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/PolicySummary)
