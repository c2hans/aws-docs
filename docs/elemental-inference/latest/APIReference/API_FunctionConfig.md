---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FunctionConfig.html
---

# FunctionConfig

The output configuration settings for a function. Use this structure to run a function on this feed. The name of the output is the name that you pass to GetMetadata to read the results.

Include the settings that the function's media context and trigger require. Elemental Inference ignores settings that neither uses. It also rejects settings whose frames are estimated to exceed the size of a single model request.

A feed that has an enabled function output must also have an enabled cropping, clipping, subtitling, or contextual metadata output. A feed that runs a function with a Bedrock target must specify an accessRoleArn.

## Contents
<a name="API_FunctionConfig_Contents"></a>

 ** functionArn **   <a name="elementalinference-Type-FunctionConfig-functionArn"></a>
The ARN of the function to run. The function must exist in the same account and the same Region as the feed.
Type: String
Required: Yes

 ** trigger **   <a name="elementalinference-Type-FunctionConfig-trigger"></a>
Determines when the function runs.
Type: [Trigger](API_Trigger.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** clippingSettings **   <a name="elementalinference-Type-FunctionConfig-clippingSettings"></a>
The event clipping output on this feed to read clips from. Required for a perClip trigger, and for a function that references media.clip.
Type: [ClippingSettings](API_ClippingSettings.md) object
Required: No

 ** contextualMetadataSettings **   <a name="elementalinference-Type-FunctionConfig-contextualMetadataSettings"></a>
The contextual metadata output on this feed to read scenes and classifications from. Required for a perScene trigger, and for a function that references media.contextual on a perShot trigger.
Type: [ContextualMetadataSettings](API_ContextualMetadataSettings.md) object
Required: No

 ** frameSettings **   <a name="elementalinference-Type-FunctionConfig-frameSettings"></a>
The frames to send on each run: how many, which ones, and at what size. Applies to a function that references media.frames. If you omit this structure, Elemental Inference sends the first frame of the window, at its source size.
Type: [FrameSettings](API_FrameSettings.md) object
Required: No

 ** subtitlingSettings **   <a name="elementalinference-Type-FunctionConfig-subtitlingSettings"></a>
The smart subtitles output on this feed to read the transcript from. Required for a function that references media.transcript.
Type: [SubtitlingSettings](API_SubtitlingSettings.md) object
Required: No

## See Also
<a name="API_FunctionConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FunctionConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FunctionConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FunctionConfig)
