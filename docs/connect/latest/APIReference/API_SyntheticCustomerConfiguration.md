---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_SyntheticCustomerConfiguration.html
---

# SyntheticCustomerConfiguration

Contains the configuration of an AI-driven synthetic customer that you use to simulate the customer side of a test case.

## Contents
<a name="API_SyntheticCustomerConfiguration_Contents"></a>

 ** Enabled **   <a name="connect-Type-SyntheticCustomerConfiguration-Enabled"></a>
Specifies whether the test case runs with the AI-driven synthetic customer. If you set this to `true`, the synthetic customer interacts with your flow, and you must include a `Persona` with a `Name`, and a `Scenario` with a `Name`, `Goal`, and `ExpectedOutcome`, before you publish the test case. If you set this to `false`, the test case runs from its observations. Your `Persona` and `Scenario` remain part of the test case, so you can turn the synthetic customer back on later, but they aren't used in the test.
Type: Boolean
Required: Yes

 ** Persona **   <a name="connect-Type-SyntheticCustomerConfiguration-Persona"></a>
Who the synthetic customer is.
Type: [SyntheticCustomerPersona](API_SyntheticCustomerPersona.md) object
Required: No

 ** Scenario **   <a name="connect-Type-SyntheticCustomerConfiguration-Scenario"></a>
The situation and goal of the synthetic customer.
Type: [SyntheticCustomerScenario](API_SyntheticCustomerScenario.md) object
Required: No

## See Also
<a name="API_SyntheticCustomerConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/SyntheticCustomerConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/SyntheticCustomerConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/SyntheticCustomerConfiguration)
