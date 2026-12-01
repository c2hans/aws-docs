---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_RequirementStatus.html
---

# RequirementStatus

The effective status of a single requirement of a control in a project.

## Contents
<a name="API_RequirementStatus_Contents"></a>

 ** description **   <a name="assurance-Type-RequirementStatus-description"></a>
A description of the requirement.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** requirementId **   <a name="assurance-Type-RequirementStatus-requirementId"></a>
The unique identifier of the requirement.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** status **   <a name="assurance-Type-RequirementStatus-status"></a>
The effective outcome of the requirement. The outcome is `not_applicable` when the requirement or its control is declared not applicable, or when the most recent assessment determined that the requirement doesn't apply. It's `unable_to_assess` when no assessment produced an outcome for the requirement.
Type: String
Valid Values: `met | partial | not_met | not_applicable | unable_to_assess`
Required: Yes

 ** rationale **   <a name="assurance-Type-RequirementStatus-rationale"></a>
The evaluator's explanation of the outcome from the most recent assessment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 65536.
Required: No

 ** statusOverride **   <a name="assurance-Type-RequirementStatus-statusOverride"></a>
The decision declared directly on this requirement. Absent when no decision is declared on the requirement, including when the requirement is not applicable only because its control is declared not applicable.
Type: [StatusOverride](API_StatusOverride.md) object
Required: No

 ** taskId **   <a name="assurance-Type-RequirementStatus-taskId"></a>
The identifier of the remediation task for this requirement in the project, when one exists. The task can be in any state, including `CANCELLED`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: No

## See Also
<a name="API_RequirementStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/RequirementStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/RequirementStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/RequirementStatus)
