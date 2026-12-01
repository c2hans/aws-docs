---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_DecisionEvidence.html
---

# DecisionEvidence

One item of evidence recorded for a decision. Exactly one member is set.

## Contents
<a name="API_DecisionEvidence_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** mandatoryBaseline **   <a name="continuum-Type-DecisionEvidence-mandatoryBaseline"></a>
The service-managed malicious-package baseline matched the package.
Type: [MandatoryBaselineEvidence](API_MandatoryBaselineEvidence.md) object
Required: No

 ** policyException **   <a name="continuum-Type-DecisionEvidence-policyException"></a>
A policy exception suppressed one or more matching rules.
Type: [PolicyExceptionEvidence](API_PolicyExceptionEvidence.md) object
Required: No

 ** policyRuleMatch **   <a name="continuum-Type-DecisionEvidence-policyRuleMatch"></a>
A rule in one of your policies matched the package.
Type: [PolicyRuleMatchEvidence](API_PolicyRuleMatchEvidence.md) object
Required: No

## See Also
<a name="API_DecisionEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/DecisionEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/DecisionEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/DecisionEvidence)
