---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentUpdateNetworkConfigRequest.html
---

# EnvironmentUpdateNetworkConfigRequest

The VPC network configuration to update for an environment.

## Contents
<a name="API_EnvironmentUpdateNetworkConfigRequest_Contents"></a>

 ** BuildNetworkConnectorArn **   <a name="amplifygen3-Type-EnvironmentUpdateNetworkConfigRequest-BuildNetworkConnectorArn"></a>
The Amazon Resource Name (ARN) of the network connector used for VPC access during builds. Set an empty value to remove it.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?)?`
Required: No

 ** ComputeNetworkConnectorArn **   <a name="amplifygen3-Type-EnvironmentUpdateNetworkConfigRequest-ComputeNetworkConnectorArn"></a>
The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime. Set an empty value to remove it.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?)?`
Required: No

## See Also
<a name="API_EnvironmentUpdateNetworkConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentUpdateNetworkConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentUpdateNetworkConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentUpdateNetworkConfigRequest)
