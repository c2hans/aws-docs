---
source_url: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ApiKeyAuthentication.html
---

# ApiKeyAuthentication

Sends the secret value in the header named by `headerName`, for example `x-api-key: secret-value`.

## Contents
<a name="API_ApiKeyAuthentication_Contents"></a>

 ** headerName **   <a name="CWL-Type-ApiKeyAuthentication-headerName"></a>
The name of the HTTP header that carries the API key. The name can't start with `x-amz-` or `proxy-`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[!#$%&'*+.^_`|~0-9A-Za-z\-]+$`
Required: Yes

 ** secretArn **   <a name="CWL-Type-ApiKeyAuthentication-secretArn"></a>
The ARN of the AWS Secrets Manager secret whose value is the API key, exactly as the endpoint expects it.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]+:[0-9]{12}:secret:.+$`
Required: Yes

## See Also
<a name="API_ApiKeyAuthentication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/logs-2014-03-28/ApiKeyAuthentication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/logs-2014-03-28/ApiKeyAuthentication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/logs-2014-03-28/ApiKeyAuthentication)
