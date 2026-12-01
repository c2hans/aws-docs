---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_PolicyExceptionSummary.html
---

# PolicyExceptionSummary

Metadata returned by ListSupplyChainPolicyExceptions. Use GetSupplyChainPolicyException to retrieve package scope and justification.

## Contents
<a name="API_PolicyExceptionSummary_Contents"></a>

 ** arn **   <a name="continuum-Type-PolicyExceptionSummary-arn"></a>
The ARN of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}`
Required: Yes

 ** createdAt **   <a name="continuum-Type-PolicyExceptionSummary-createdAt"></a>
The time the policy exception was created.
Type: Timestamp
Required: Yes

 ** expiresAt **   <a name="continuum-Type-PolicyExceptionSummary-expiresAt"></a>
The time the policy exception expires.
Type: Timestamp
Required: Yes

 ** id **   <a name="continuum-Type-PolicyExceptionSummary-id"></a>
The ID of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** name **   <a name="continuum-Type-PolicyExceptionSummary-name"></a>
The display name of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_.-]*`
Required: Yes

 ** policyArn **   <a name="continuum-Type-PolicyExceptionSummary-policyArn"></a>
The ARN of the policy that the exception applies to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy|supply-chain-managed-policy)/[a-z0-9]{1,64}`
Required: Yes

 ** ruleIds **   <a name="continuum-Type-PolicyExceptionSummary-ruleIds"></a>
The IDs of the rules that the exception suppresses.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

 ** status **   <a name="continuum-Type-PolicyExceptionSummary-status"></a>
Computed from expiresAt at read time.
Type: String
Valid Values: `ACTIVE | EXPIRED`
Required: Yes

 ** updatedAt **   <a name="continuum-Type-PolicyExceptionSummary-updatedAt"></a>
The time the policy exception was last updated.
Type: Timestamp
Required: Yes

## See Also
<a name="API_PolicyExceptionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/PolicyExceptionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/PolicyExceptionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/PolicyExceptionSummary)
