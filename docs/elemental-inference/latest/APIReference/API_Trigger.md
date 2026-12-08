---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_Trigger.html
---

# Trigger

Determines when a function runs. Specify exactly one member.

## Contents
<a name="API_Trigger_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** fixedInterval **   <a name="elementalinference-Type-Trigger-fixedInterval"></a>
Run the function at a fixed interval of content. This is the only trigger for a function that references media.transcript. Can't be used with a function that references media.contextual.
Type: [FixedIntervalTrigger](API_FixedIntervalTrigger.md) object
Required: No

 ** perClip **   <a name="elementalinference-Type-Trigger-perClip"></a>
Run the function once for each clip that an event clipping output detects. Requires clippingSettings. Can't be used with a function that references media.transcript or media.contextual.
Type: [ClipTrigger](API_ClipTrigger.md) object
Required: No

 ** perScene **   <a name="elementalinference-Type-Trigger-perScene"></a>
Run the function once for each scene boundary that a contextual metadata output reports. Requires contextualMetadataSettings. Can't be used with a function that references media.transcript or media.clip.
Type: [SceneTrigger](API_SceneTrigger.md) object
Required: No

 ** perShot **   <a name="elementalinference-Type-Trigger-perShot"></a>
Run the function once for each shot that Elemental Inference detects. Can't be used with a function that references media.transcript or media.clip.
Type: [ShotTrigger](API_ShotTrigger.md) object
Required: No

## See Also
<a name="API_Trigger_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/Trigger)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/Trigger)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/Trigger)
