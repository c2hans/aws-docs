---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_MandatoryBaselineEvidence.html
---

# MandatoryBaselineEvidence

Evidence that the service-managed malicious-package baseline matched the package.

## Contents
<a name="API_MandatoryBaselineEvidence_Contents"></a>

 ** baselineArn **   <a name="continuum-Type-MandatoryBaselineEvidence-baselineArn"></a>
The ARN of the service-managed policy that matched.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}`
Required: Yes

 ** vulnerabilityIds **   <a name="continuum-Type-MandatoryBaselineEvidence-vulnerabilityIds"></a>
The vulnerability IDs that Amazon Inspector associated with the package at evaluation time, returned unchanged. The list doesn't say which ID caused the malicious verdict. Pass any of them to GetVulnerability.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 1024 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

## See Also
<a name="API_MandatoryBaselineEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/MandatoryBaselineEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/MandatoryBaselineEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/MandatoryBaselineEvidence)
