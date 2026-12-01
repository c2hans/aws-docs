---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_CurrentRecordVisibilityConfiguration.html
---

# CurrentRecordVisibilityConfiguration

The record visibility configuration in force for a registry.

## Contents
<a name="API_CurrentRecordVisibilityConfiguration_Contents"></a>

 ** document **   <a name="agentregistrycontrol-Type-CurrentRecordVisibilityConfiguration-document"></a>
The configuration document, as a stringified JSON object.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 20480.
Required: Yes

 ** revision **   <a name="agentregistrycontrol-Type-CurrentRecordVisibilityConfiguration-revision"></a>
The revision of the configuration. Pass it as `revision` in a `put` or `delete` to apply the change only if the configuration hasn't changed since you read it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `([0-9]+|NO_CONFIG)`
Required: Yes

## See Also
<a name="API_CurrentRecordVisibilityConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/CurrentRecordVisibilityConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/CurrentRecordVisibilityConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/CurrentRecordVisibilityConfiguration)
