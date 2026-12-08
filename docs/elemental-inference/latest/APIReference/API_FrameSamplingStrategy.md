---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FrameSamplingStrategy.html
---

# FrameSamplingStrategy

Specifies how Elemental Inference chooses frames from the media of each run, and how many frames it chooses. The media of a run is the interval, shot, scene, or clips that the run covers.

## Contents
<a name="API_FrameSamplingStrategy_Contents"></a>

 ** mode **   <a name="elementalinference-Type-FrameSamplingStrategy-mode"></a>
Which frames of the window to send: FIRST (the first frames), UNIFORM (frames spread evenly across the window), or LAST (the last frames).
Type: String
Valid Values: `FIRST | UNIFORM | LAST`
Required: Yes

 ** count **   <a name="elementalinference-Type-FrameSamplingStrategy-count"></a>
The number of frames to send on each run. Valid range: 1 to 64. The default is 1. Each frame adds to the size of the model request and to what the model charges for it.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 64.
Required: No

## See Also
<a name="API_FrameSamplingStrategy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FrameSamplingStrategy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FrameSamplingStrategy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FrameSamplingStrategy)
