---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_RecordVisibilityConfigurationState.html
---

# RecordVisibilityConfigurationState

A registry's record visibility configuration: the configuration in force and any change that hasn't taken effect yet.

## Contents
<a name="API_RecordVisibilityConfigurationState_Contents"></a>

 ** current **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationState-current"></a>
The configuration in force. Absent when the registry has no configuration.
Type: [CurrentRecordVisibilityConfiguration](API_CurrentRecordVisibilityConfiguration.md) object
Required: No

 ** pending **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationState-pending"></a>
The change that hasn't taken effect yet. While the registry is `UPDATE_FAILED` with this change pending, an `UpdateRegistry` request without `recordVisibilityConfiguration` fails with a `ConflictException`.
Type: [PendingRecordVisibilityConfiguration](API_PendingRecordVisibilityConfiguration.md) object
Required: No

## See Also
<a name="API_RecordVisibilityConfigurationState_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/RecordVisibilityConfigurationState)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/RecordVisibilityConfigurationState)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/RecordVisibilityConfigurationState)
