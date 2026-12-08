---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_ContextualMetadataSettings.html
---

# ContextualMetadataSettings

The contextual metadata output on this feed that provides scenes for a perScene trigger and media.contextual for a function. Specify this structure for a perScene trigger, and for a function that references media.contextual on a perShot trigger.

If the function output is ENABLED, the output that you name must also be ENABLED.

## Contents
<a name="API_ContextualMetadataSettings_Contents"></a>

 ** outputName **   <a name="elementalinference-Type-ContextualMetadataSettings-outputName"></a>
The name of an ENABLED contextual metadata output on this feed.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: Yes

## See Also
<a name="API_ContextualMetadataSettings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/ContextualMetadataSettings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/ContextualMetadataSettings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/ContextualMetadataSettings)
