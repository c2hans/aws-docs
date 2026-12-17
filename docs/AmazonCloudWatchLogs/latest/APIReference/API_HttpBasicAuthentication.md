---
source_url: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_HttpBasicAuthentication.html
---

# HttpBasicAuthentication

Sends `Authorization: Basic` followed by the Base64 encoding of `username:secret-value`.

## Contents
<a name="API_HttpBasicAuthentication_Contents"></a>

 ** secretArn **   <a name="CWL-Type-HttpBasicAuthentication-secretArn"></a>
The ARN of the AWS Secrets Manager secret whose value is the password.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]+:[0-9]{12}:secret:.+$`
Required: Yes

 ** username **   <a name="CWL-Type-HttpBasicAuthentication-username"></a>
The user name for HTTP basic authentication. The user name can't contain a colon (`:`).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `^[^:\x00-\x1F\x7F\x80-\x9F\u2028\u2029]+$`
Required: Yes

## See Also
<a name="API_HttpBasicAuthentication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/logs-2014-03-28/HttpBasicAuthentication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/logs-2014-03-28/HttpBasicAuthentication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/logs-2014-03-28/HttpBasicAuthentication)
