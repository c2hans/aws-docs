---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_SubmitAutoEvaluationActionDefinition.html
---

# SubmitAutoEvaluationActionDefinition

Information about the submit automated evaluation action.

## Contents
<a name="API_SubmitAutoEvaluationActionDefinition_Contents"></a>

 ** EvaluationFormId **   <a name="connect-Type-SubmitAutoEvaluationActionDefinition-EvaluationFormId"></a>
The identifier of the auto-evaluation enabled form.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** ParticipantSelection **   <a name="connect-Type-SubmitAutoEvaluationActionDefinition-ParticipantSelection"></a>
The automated participants in the contact to evaluate. Amazon Connect submits one evaluation for each selected participant. This field is required when `TriggerEventSource` is `OnAIAgentLogAvailable`, and is not supported for any other event source.
Type: [AutoEvaluationParticipantSelection](API_AutoEvaluationParticipantSelection.md) object
Required: No

## See Also
<a name="API_SubmitAutoEvaluationActionDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/SubmitAutoEvaluationActionDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/SubmitAutoEvaluationActionDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/SubmitAutoEvaluationActionDefinition)
