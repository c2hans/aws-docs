---
source_url: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_OtlpDestinationConfiguration.html
---

# OtlpDestinationConfiguration

The configuration for delivering log events to an HTTPS endpoint that accepts OpenTelemetry Protocol (OTLP) data over HTTP. CloudWatch Logs sends gzip-compressed protobuf payloads.

Each signal that the subscription filter delivers needs a URL. Spans, which are log events whose `@data_format` is `AWS-OTEL-TRACE-V1`, go to `tracesEndpoint`, or to `endpoint` with `/v1/traces` appended. All other log events go to `logsEndpoint`, or to `endpoint` with `/v1/logs` appended. Unless `fieldSelectionCriteria` limits `@data_format`, the filter delivers both signals, so specify `endpoint` or both `logsEndpoint` and `tracesEndpoint`.

Each URL must use HTTPS on port 443 or 4318, and must name a DNS host that resolves only to public IP addresses. A URL can't be an IP address, and can't contain user information, a query string, or a fragment. URLs can't point to CloudWatch Logs or X-Ray endpoints. CloudWatch Logs doesn't follow HTTP redirects.

## Contents
<a name="API_OtlpDestinationConfiguration_Contents"></a>

 ** authentication **   <a name="CWL-Type-OtlpDestinationConfiguration-authentication"></a>
How CloudWatch Logs authenticates to the endpoint. The credential is stored in AWS Secrets Manager, and the subscription filter stores only the ARN of the secret.
Type: [HttpAuthentication](API_HttpAuthentication.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** endpoint **   <a name="CWL-Type-OtlpDestinationConfiguration-endpoint"></a>
The base HTTPS URL of the OTLP endpoint. CloudWatch Logs appends `/v1/logs` for logs and `/v1/traces` for traces. If you also specify `logsEndpoint` or `tracesEndpoint`, that URL is used for its signal instead.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2048.
Pattern: `^https://[^\x00-\x20\x7F\x80-\x9F\xA0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]+$`
Required: No

 ** headers **   <a name="CWL-Type-OtlpDestinationConfiguration-headers"></a>
Up to 20 additional HTTP headers to send with every request, for example vendor-specific settings. Header names can't be standard HTTP header names, can't start with `x-amz-` or `proxy-`, and can't be the header that `authentication` sets. Don't use headers for credentials. Use `authentication` instead.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `^[!#$%&'*+.^_`|~0-9A-Za-z\-]+$`
Value Length Constraints: Minimum length of 1. Maximum length of 1024.
Value Pattern: `^[\t\x20-\x7E]+$`
Required: No

 ** logsEndpoint **   <a name="CWL-Type-OtlpDestinationConfiguration-logsEndpoint"></a>
The full HTTPS URL to send logs to. CloudWatch Logs uses this URL exactly as given. If you specify both `endpoint` and `logsEndpoint`, logs are sent to `logsEndpoint`.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2048.
Pattern: `^https://[^\x00-\x20\x7F\x80-\x9F\xA0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]+$`
Required: No

 ** maxPayloadSizeInBytes **   <a name="CWL-Type-OtlpDestinationConfiguration-maxPayloadSizeInBytes"></a>
The maximum uncompressed size, in bytes, of the body of one request to the endpoint. Valid values are from 65,536 to 4,194,304. The default is 1,048,576.
Type: Integer
Valid Range: Minimum value of 65536. Maximum value of 4194304.
Required: No

 ** tracesEndpoint **   <a name="CWL-Type-OtlpDestinationConfiguration-tracesEndpoint"></a>
The full HTTPS URL to send traces to. CloudWatch Logs uses this URL exactly as given. If you specify both `endpoint` and `tracesEndpoint`, traces are sent to `tracesEndpoint`.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2048.
Pattern: `^https://[^\x00-\x20\x7F\x80-\x9F\xA0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]+$`
Required: No

## See Also
<a name="API_OtlpDestinationConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/logs-2014-03-28/OtlpDestinationConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/logs-2014-03-28/OtlpDestinationConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/logs-2014-03-28/OtlpDestinationConfiguration)
