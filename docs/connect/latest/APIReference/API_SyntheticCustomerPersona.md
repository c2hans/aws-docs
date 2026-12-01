---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_SyntheticCustomerPersona.html
---

# SyntheticCustomerPersona

Defines who the synthetic customer is, including how they communicate, what they know, and how they behave.

## Contents
<a name="API_SyntheticCustomerPersona_Contents"></a>

 ** CommunicationStyle **   <a name="connect-Type-SyntheticCustomerPersona-CommunicationStyle"></a>
How the synthetic customer communicates.
Type: String
Valid Values: `STANDARD | VERBOSE | CONCISE | TERSE`
Required: No

 ** Cooperativeness **   <a name="connect-Type-SyntheticCustomerPersona-Cooperativeness"></a>
How cooperative the synthetic customer is.
Type: String
Valid Values: `NEUTRAL | COOPERATIVE | UNCOOPERATIVE`
Required: No

 ** DomainKnowledge **   <a name="connect-Type-SyntheticCustomerPersona-DomainKnowledge"></a>
The background knowledge that the synthetic customer brings to the conversation.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** EmotionalState **   <a name="connect-Type-SyntheticCustomerPersona-EmotionalState"></a>
How the synthetic customer feels during the conversation.
Type: String
Valid Values: `NEUTRAL | FRUSTRATED | ANGRY | ANXIOUS | HAPPY | CONFUSED`
Required: No

 ** Language **   <a name="connect-Type-SyntheticCustomerPersona-Language"></a>
The language that the synthetic customer uses, for example `en-US`.
Type: String
Length Constraints: Maximum length of 256.
Required: No

 ** Name **   <a name="connect-Type-SyntheticCustomerPersona-Name"></a>
The name of the persona.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** Voice **   <a name="connect-Type-SyntheticCustomerPersona-Voice"></a>
The Amazon Polly voice for the synthetic customer, for example `Joanna`.
Type: String
Length Constraints: Maximum length of 256.
Required: No

 ** VoiceEngine **   <a name="connect-Type-SyntheticCustomerPersona-VoiceEngine"></a>
The Amazon Polly engine that synthesizes the speech of the synthetic customer. Choose an engine that the selected `Voice` supports. If you don't specify an engine, Amazon Polly uses the standard engine.
Type: String
Valid Values: `STANDARD | NEURAL | GENERATIVE`
Required: No

## See Also
<a name="API_SyntheticCustomerPersona_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/SyntheticCustomerPersona)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/SyntheticCustomerPersona)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/SyntheticCustomerPersona)
