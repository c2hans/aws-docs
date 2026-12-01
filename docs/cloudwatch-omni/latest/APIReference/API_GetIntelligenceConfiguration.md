---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetIntelligenceConfiguration.html
---

# GetIntelligenceConfiguration

Retrieves the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. If the account has no configuration yet, the response is the default configuration, with intelligenceEnabled set to false.

## Response Elements
<a name="API_GetIntelligenceConfiguration_ResponseElements"></a>

The following elements are returned by the service.

 ** accountId **
The AWS account ID this configuration applies to.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`

 ** autoInvestigations **
The automatic-investigation entries for the account in this Region. Absent or empty means automatic investigations are off.
Observations is in preview release and is subject to change.
Type: Array of [AutoInvestigationEntry](API_AutoInvestigationEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1 item.

 ** createdAt **
ISO-8601 timestamp of initial creation.
Type: Timestamp

 ** intelligenceEnabled **
Whether Observations, which detects anomalies and correlates them into observations, is enabled for the account. It is false when the account has not enabled it.
Observations is in preview release and is subject to change.
Type: Boolean

 ** kmsKeyArn **
The currently active KMS key ARN for customer-managed encryption, if configured.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):kms:[a-z0-9-]+:[0-9]{12}:key/(?:(?:mrk-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|mrk-[0-9a-f]{32})`

 ** notificationTargets **
The destinations Intelligence notifications are sent to. Every entry carries its service-assigned targetId.
Observations is in preview release and is subject to change.
Type: Array of [IntelligenceNotificationTargetEntry](API_IntelligenceNotificationTargetEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** updatedAt **
ISO-8601 timestamp of the last update.
Type: Timestamp

## Errors
<a name="API_GetIntelligenceConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

 ** ThrottlingException **
The request was throttled due to exceeding the allowed request rate.
 ** retryAfterSeconds **
The number of seconds to wait before retrying the request. Not always present.
HTTP Status Code: 429

 ** ValidationException **
A parameter is specified incorrectly.
 ** errorCode **
The error code associated with the validation failure.
HTTP Status Code: 400

## Examples
<a name="API_GetIntelligenceConfiguration_Examples"></a>

### Retrieve the intelligence configuration
<a name="API_GetIntelligenceConfiguration_Example_1"></a>

The following example retrieves the intelligence configuration for the calling account. The request carries no parameters; the account is taken from the caller identity. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_GetIntelligenceConfiguration_Example_1_Request"></a>

```
{}
```

#### Sample Response
<a name="API_GetIntelligenceConfiguration_Example_1_Response"></a>

```
{
  "accountId": "123456789012",
  "autoInvestigations": [
    {
      "integrationArn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/f0e1d2c3-b4a5-4968-8776-655443322110",
      "minimumSeverity": "HIGH"
    }
  ],
  "createdAt": "2026-01-15T08:30:00Z",
  "intelligenceEnabled": true,
  "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
  "notificationTargets": [
    {
      "filter": {
        "minimumSeverity": "HIGH",
        "services": [
          "checkout-service"
        ]
      },
      "target": {
        "arn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
        "metadata": {
          "channel": "checkout-oncall",
          "channelId": "C0123456789"
        },
        "type": "slack"
      },
      "targetId": "k3m9q2x7v1"
    },
    {
      "target": {
        "arn": "arn:aws:sns:us-east-1:123456789012:checkout-oncall",
        "type": "sns"
      },
      "targetId": "p8w4t6z0n5"
    }
  ],
  "updatedAt": "2026-09-16T12:05:00Z"
}
```

## See Also
<a name="API_GetIntelligenceConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GetIntelligenceConfiguration)
