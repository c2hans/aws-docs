---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_PendingRecordVisibilityConfiguration.html
---

# PendingRecordVisibilityConfiguration

A record visibility configuration change that hasn't taken effect yet.

## Contents
<a name="API_PendingRecordVisibilityConfiguration_Contents"></a>

 ** change **   <a name="agentregistrycontrol-Type-PendingRecordVisibilityConfiguration-change"></a>
The type of change.
Type: String
Valid Values: `PUT | DELETE`
Required: Yes

 ** document **   <a name="agentregistrycontrol-Type-PendingRecordVisibilityConfiguration-document"></a>
The configuration document to apply, as a stringified JSON object. Present only for a `PUT` change.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 20480.
Required: No

## See Also
<a name="API_PendingRecordVisibilityConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/PendingRecordVisibilityConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/PendingRecordVisibilityConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/PendingRecordVisibilityConfiguration)
