---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_OutputConfig.html
---

# OutputConfig

Contains one typed output. It is used in the CreateOutput, GetOutput, and Update Output structures.

## Contents
<a name="API_OutputConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** clipping **   <a name="elementalinference-Type-OutputConfig-clipping"></a>
The output config type that applies to the clipping feature. A feed can have only one clipping output.
Type: [ClippingConfig](API_ClippingConfig.md) object
Required: No

 ** contextualMetadata **   <a name="elementalinference-Type-OutputConfig-contextualMetadata"></a>
The output config type that applies to the contextual metadata feature. A feed can have only one contextual metadata output.
Type: [ContextualMetadataConfig](API_ContextualMetadataConfig.md) object
Required: No

 ** cropping **   <a name="elementalinference-Type-OutputConfig-cropping"></a>
The output config type that applies to the cropping feature. A feed can have only one cropping output.
Type: [CroppingConfig](API_CroppingConfig.md) object
Required: No

 ** function **   <a name="elementalinference-Type-OutputConfig-function"></a>
The output config type that applies to a function.
Type: [FunctionConfig](API_FunctionConfig.md) object
Required: No

 ** subtitling **   <a name="elementalinference-Type-OutputConfig-subtitling"></a>
The output config type that applies to the smart subtitling feature.
Subtitling outputs that transcribe the same audio must specify the same language, because the language of a subtitling output is the language of that audio. They must also either all specify the same dictionary or all omit the dictionary, and no two of them can have identical settings.
For example, a request with two subtitling outputs for the same audio fails with ValidationException in each of these cases:
+ One output is eng and the other is fra.
+ The outputs specify different dictionaries, even if they also differ in aspect ratio.
+ Only one of the outputs specifies a dictionary.
+ The outputs have identical settings.
Two eng outputs that use the same dictionary and differ in aspect ratio can be in the same feed. So can two eng outputs without a dictionary that differ in aspect ratio or in profanity filter.
Type: [SubtitlingConfig](API_SubtitlingConfig.md) object
Required: No

## See Also
<a name="API_OutputConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/OutputConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/OutputConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/OutputConfig)
