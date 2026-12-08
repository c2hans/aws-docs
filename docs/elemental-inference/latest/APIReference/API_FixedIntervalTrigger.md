---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FixedIntervalTrigger.html
---

# FixedIntervalTrigger

The settings of the fixedInterval trigger, which runs the function once for every intervalSeconds of content. A function that references media.transcript must use this trigger. You can't use this trigger with a function that references media.contextual.

If the function references media.transcript, specify subtitlingSettings. If the function references media.clip, specify clippingSettings. Each run then receives the events that the event clipping output reported during the interval, in media.clip.events.

## Contents
<a name="API_FixedIntervalTrigger_Contents"></a>

 ** intervalSeconds **   <a name="elementalinference-Type-FixedIntervalTrigger-intervalSeconds"></a>
The amount of content, in seconds, between runs of the function. Valid range: 1 to 60. For a function with eventBridgeDelivery set to ENABLED, the minimum is 4.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 60.
Required: Yes

## See Also
<a name="API_FixedIntervalTrigger_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FixedIntervalTrigger)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FixedIntervalTrigger)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FixedIntervalTrigger)
