---
source_url: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_HttpAuthentication.html
---

# HttpAuthentication

The credential that CloudWatch Logs sends to an OTLP endpoint. Specify exactly one of `apiKey`, `bearerToken`, and `httpBasic`.

Each method references a secret in AWS Secrets Manager in the same account and Region as the subscription filter. The entire secret string is sent as the credential, so store it as plain text, not as a JSON key-value pair.

You must have `secretsmanager:GetSecretValue` permission on the secret and `kms:Decrypt` permission on its key. The secret's resource policy must allow the `logs.amazonaws.com` service principal to call `secretsmanager:GetSecretValue`. The key policy of the customer managed AWS KMS key that encrypts the secret must allow the same principal to call `kms:Decrypt`. You can't use the AWS managed key `aws/secretsmanager`. When you update the secret value, CloudWatch Logs uses the new value without any change to the subscription filter.

## Contents
<a name="API_HttpAuthentication_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** apiKey **   <a name="CWL-Type-HttpAuthentication-apiKey"></a>
Sends the secret value in a header that you name.
Type: [ApiKeyAuthentication](API_ApiKeyAuthentication.md) object
Required: No

 ** bearerToken **   <a name="CWL-Type-HttpAuthentication-bearerToken"></a>
Sends the secret value as a bearer token in the `Authorization` header.
Type: [BearerTokenAuthentication](API_BearerTokenAuthentication.md) object
Required: No

 ** httpBasic **   <a name="CWL-Type-HttpAuthentication-httpBasic"></a>
Sends HTTP Basic authentication, with a user name that you specify and the secret value as the password.
Type: [HttpBasicAuthentication](API_HttpBasicAuthentication.md) object
Required: No

## See Also
<a name="API_HttpAuthentication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/logs-2014-03-28/HttpAuthentication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/logs-2014-03-28/HttpAuthentication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/logs-2014-03-28/HttpAuthentication)
