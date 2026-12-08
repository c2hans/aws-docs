---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FrameSize.html
---

# FrameSize

The dimensions, in pixels, of each frame that a function sends. Elemental Inference resizes each frame to exactly this width and height.

## Contents
<a name="API_FrameSize_Contents"></a>

 ** heightPixels **   <a name="elementalinference-Type-FrameSize-heightPixels"></a>
The height of each frame, in pixels. Valid range: 1 to 720.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 720.
Required: Yes

 ** widthPixels **   <a name="elementalinference-Type-FrameSize-widthPixels"></a>
The width of each frame, in pixels. Valid range: 1 to 1280.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1280.
Required: Yes

## See Also
<a name="API_FrameSize_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FrameSize)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FrameSize)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FrameSize)
