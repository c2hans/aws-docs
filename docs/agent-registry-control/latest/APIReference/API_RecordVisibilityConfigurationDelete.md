---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_RecordVisibilityConfigurationDelete.html
---

# RecordVisibilityConfigurationDelete

Removes a registry's record visibility configuration.

## Contents
<a name="API_RecordVisibilityConfigurationDelete_Contents"></a>

 ** revision **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationDelete-revision"></a>
The `recordVisibilityConfigurationState.current.revision` value from your last read of the registry. If it doesn't match the configuration in force, the request fails with a `ConflictException`. `NO_CONFIG` on a delete fails with a `ValidationException`. Omit the revision to remove the configuration unconditionally.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `([0-9]+|NO_CONFIG)`
Required: No

## See Also
<a name="API_RecordVisibilityConfigurationDelete_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/RecordVisibilityConfigurationDelete)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/RecordVisibilityConfigurationDelete)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/RecordVisibilityConfigurationDelete)
