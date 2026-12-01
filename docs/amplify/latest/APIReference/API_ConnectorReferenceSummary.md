---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ConnectorReferenceSummary.html
---

# ConnectorReferenceSummary

Summary information for an environment that uses a network connector.

## Contents
<a name="API_ConnectorReferenceSummary_Contents"></a>

 ** AppArn **   <a name="amplifygen3-Type-ConnectorReferenceSummary-AppArn"></a>
The Amazon Resource Name (ARN) of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** AppName **   <a name="amplifygen3-Type-ConnectorReferenceSummary-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** ConnectionTypes **   <a name="amplifygen3-Type-ConnectorReferenceSummary-ConnectionTypes"></a>
The connection types used by the environment.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 2 items.
Valid Values: `BUILD | COMPUTE`
Required: Yes

 ** EnvironmentArn **   <a name="amplifygen3-Type-ConnectorReferenceSummary-EnvironmentArn"></a>
The Amazon Resource Name (ARN) of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** EnvironmentName **   <a name="amplifygen3-Type-ConnectorReferenceSummary-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## See Also
<a name="API_ConnectorReferenceSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ConnectorReferenceSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ConnectorReferenceSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ConnectorReferenceSummary)
