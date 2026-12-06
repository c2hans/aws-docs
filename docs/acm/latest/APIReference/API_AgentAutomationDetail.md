---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AgentAutomationDetail.html
---

# AgentAutomationDetail

What the AWS Workload Credentials Provider reported about a certificate that it keeps renewed.

## Contents
<a name="API_AgentAutomationDetail_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CertificateArn **   <a name="ACM-Type-AgentAutomationDetail-CertificateArn"></a>
The ACM certificate ARN the provider keeps renewed.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]{12}:certificate/.+`
Required: Yes

## See Also
<a name="API_AgentAutomationDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AgentAutomationDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AgentAutomationDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AgentAutomationDetail)
