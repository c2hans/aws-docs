---
source_url: https://docs.aws.amazon.com/appstream2/latest/APIReference/API_NetworkOptimizerConfiguration.html
---

# NetworkOptimizerConfiguration

Describes the network optimization configuration for a stack. When network optimization is enabled, WorkSpaces Applications automatically routes streaming traffic over the AWS global network if the connection can benefit. Traffic may be routed through other AWS Regions, including commercial and opt-in Regions.

If you don't specify a network optimization configuration for a stack, the AWS default applies. The AWS default is currently disabled.

## Contents
<a name="API_NetworkOptimizerConfiguration_Contents"></a>

 ** Status **   <a name="WorkSpacesApplications-Type-NetworkOptimizerConfiguration-Status"></a>
Specifies whether network optimization is enabled for the stack. ENABLED corresponds to Always on in the console, and DISABLED corresponds to Always off.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

## See Also
<a name="API_NetworkOptimizerConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appstream-2016-12-01/NetworkOptimizerConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appstream-2016-12-01/NetworkOptimizerConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appstream-2016-12-01/NetworkOptimizerConfiguration)
