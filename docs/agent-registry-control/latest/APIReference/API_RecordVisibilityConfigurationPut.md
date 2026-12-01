---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_RecordVisibilityConfigurationPut.html
---

# RecordVisibilityConfigurationPut

Adds a record visibility configuration or replaces the whole existing configuration.

## Contents
<a name="API_RecordVisibilityConfigurationPut_Contents"></a>

 ** document **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationPut-document"></a>
The configuration document, as a stringified JSON object.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 20480.
Required: Yes

 ** revision **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationPut-revision"></a>
The `recordVisibilityConfigurationState.current.revision` value from your last read of the registry, or `NO_CONFIG` to put the configuration only if the registry has none. If the precondition isn't met, the request fails with a `ConflictException`. Omit the revision to put the configuration unconditionally.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `([0-9]+|NO_CONFIG)`
Required: No

## See Also
<a name="API_RecordVisibilityConfigurationPut_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/RecordVisibilityConfigurationPut)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/RecordVisibilityConfigurationPut)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/RecordVisibilityConfigurationPut)
