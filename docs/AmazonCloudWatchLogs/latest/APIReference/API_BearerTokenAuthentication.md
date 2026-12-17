---
source_url: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_BearerTokenAuthentication.html
---

# BearerTokenAuthentication

Sends `Authorization: Bearer secret-value`.

## Contents
<a name="API_BearerTokenAuthentication_Contents"></a>

 ** secretArn **   <a name="CWL-Type-BearerTokenAuthentication-secretArn"></a>
The ARN of the AWS Secrets Manager secret whose value is the bearer token.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]+:[0-9]{12}:secret:.+$`
Required: Yes

## See Also
<a name="API_BearerTokenAuthentication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/logs-2014-03-28/BearerTokenAuthentication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/logs-2014-03-28/BearerTokenAuthentication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/logs-2014-03-28/BearerTokenAuthentication)
