---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_NetworkConnectorSummary.html
---

# NetworkConnectorSummary

Summary information for a network connector.

## Contents
<a name="API_NetworkConnectorSummary_Contents"></a>

 ** NetworkConnectorArn **   <a name="amplifygen3-Type-NetworkConnectorSummary-NetworkConnectorArn"></a>
The Amazon Resource Name (ARN) of the network connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

 ** NetworkConnectorName **   <a name="amplifygen3-Type-NetworkConnectorSummary-NetworkConnectorName"></a>
The name of the network connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

 ** Status **   <a name="amplifygen3-Type-NetworkConnectorSummary-Status"></a>
The status of the network connector.
Type: String
Valid Values: `CREATING | ACTIVE | CREATE_FAILED | UPDATING | UPDATE_FAILED | DELETING | DELETE_FAILED`
Required: Yes

 ** StatusReason **   <a name="amplifygen3-Type-NetworkConnectorSummary-StatusReason"></a>
The reason for the status.
Type: String
Required: No

## See Also
<a name="API_NetworkConnectorSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/NetworkConnectorSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/NetworkConnectorSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/NetworkConnectorSummary)
