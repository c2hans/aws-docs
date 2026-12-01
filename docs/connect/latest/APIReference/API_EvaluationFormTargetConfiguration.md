---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_EvaluationFormTargetConfiguration.html
---

# EvaluationFormTargetConfiguration

Configuration that specifies the target for an evaluation form.

## Contents
<a name="API_EvaluationFormTargetConfiguration_Contents"></a>

 ** ContactInteractionType **   <a name="connect-Type-EvaluationFormTargetConfiguration-ContactInteractionType"></a>
The contact interaction type for this evaluation form.
Type: String
Valid Values: `AGENT | AUTOMATED | CUSTOMER`
Required: Yes

 ** AutomatedParticipantRole **   <a name="connect-Type-EvaluationFormTargetConfiguration-AutomatedParticipantRole"></a>
The role of the automated participant that this evaluation form targets. This applies when the `ContactInteractionType` is `AUTOMATED`, and identifies which automated participant the evaluation is for, such as an Amazon Lex bot (`LEX_BOT`), an AI agent (`AI_AGENT`), or the system (`SYSTEM`).
Type: String
Valid Values: `LEX_BOT | AI_AGENT | SYSTEM`
Required: No

## See Also
<a name="API_EvaluationFormTargetConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/EvaluationFormTargetConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/EvaluationFormTargetConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/EvaluationFormTargetConfiguration)
