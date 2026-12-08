---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FrameSettings.html
---

# FrameSettings

The frames that a function receives in media.frames on each run: which frames, how many, and at what size. Elemental Inference applies these settings only to a function that references media.frames.

When you add or change the function output, Elemental Inference estimates the size of the frames and rejects settings whose frames won't fit in one model request. To send more frames in each request, specify a smaller frameSize.

## Contents
<a name="API_FrameSettings_Contents"></a>

 ** frameSampling **   <a name="elementalinference-Type-FrameSettings-frameSampling"></a>
The method for choosing which frames to send.
Type: [FrameSamplingStrategy](API_FrameSamplingStrategy.md) object
Required: Yes

 ** frameSize **   <a name="elementalinference-Type-FrameSettings-frameSize"></a>
The size to resize each frame to. If you omit this structure, frames keep their source size. Smaller frames reduce the size of the model request.
Type: [FrameSize](API_FrameSize.md) object
Required: No

## See Also
<a name="API_FrameSettings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FrameSettings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FrameSettings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FrameSettings)
