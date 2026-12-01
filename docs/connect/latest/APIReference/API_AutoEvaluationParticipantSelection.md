---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_AutoEvaluationParticipantSelection.html
---

# AutoEvaluationParticipantSelection

Specifies which automated participants in a contact to evaluate with an automated evaluation.

## Contents
<a name="API_AutoEvaluationParticipantSelection_Contents"></a>

 ** ParticipantType **   <a name="connect-Type-AutoEvaluationParticipantSelection-ParticipantType"></a>
The type of automated participant to evaluate. If the evaluation form specifies an automated participant role, this value must match it.
Type: String
Valid Values: `AI_AGENT | LEX_BOT`
Required: Yes

 ** SelectionMode **   <a name="connect-Type-AutoEvaluationParticipantSelection-SelectionMode"></a>
Whether to evaluate all participants of the specified type in the contact (`ALL`) or only the participants listed in `ParticipantIdentifiers` (`SPECIFIC`).
Type: String
Valid Values: `ALL | SPECIFIC`
Required: Yes

 ** ParticipantIdentifiers **   <a name="connect-Type-AutoEvaluationParticipantSelection-ParticipantIdentifiers"></a>
The identifiers of the participants to evaluate. Each entry can be a resource ID or an ARN of an AI agent or an Amazon Lex bot alias; version qualifiers are ignored. This field is required when `SelectionMode` is `SPECIFIC`, and is not supported when `SelectionMode` is `ALL`.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

## See Also
<a name="API_AutoEvaluationParticipantSelection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/AutoEvaluationParticipantSelection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/AutoEvaluationParticipantSelection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/AutoEvaluationParticipantSelection)
