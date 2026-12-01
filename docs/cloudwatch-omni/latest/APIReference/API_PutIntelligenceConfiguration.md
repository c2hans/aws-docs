---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_PutIntelligenceConfiguration.html
---

# PutIntelligenceConfiguration

Creates or updates the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. Set intelligenceEnabled to true to enable Observations, or to false to disable it. A request that sets no setting fails with ValidationException. Each setting that the request sends replaces the stored value, and each setting that it omits stays unchanged. An automatic-investigation entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity.

The service does not check whether the configuration changed after the caller last read it. The request carries no version, so a request based on an earlier GetIntelligenceConfiguration response replaces any change saved after that read, and no error is returned. One exception is a notification target sent with a targetId that is no longer stored, for example because another save removed it, which fails with ValidationException. ConflictException means only that another update was saved while this request was being processed, after the service read the configuration for this request and before it saved the result. The service checks for such a change to the notification targets when the request carries notificationTargets, to the automatic-investigation entries when it carries autoInvestigations, and to the KMS key when it sets a new key or removes the key. A request that adds a notification target or changes its filter also fails with ConflictException if Observations is turned off while the request is being processed. Other updates saved while the request is being processed can also cause ConflictException. When the request fails with ConflictException, nothing is saved. To lower the chance of replacing another caller's change, call GetIntelligenceConfiguration right before saving, and omit each setting that you do not mean to change.

The service does not use clientToken to recognize a retry, so a retried request is processed again like a new one (see clientToken).

## Request Parameters
<a name="API_PutIntelligenceConfiguration_RequestParameters"></a>

 ** autoInvestigations **
The automatic-investigation entries for the account in this Region. Omit it to leave the stored entries unchanged, send an empty list to turn automatic investigations off, and send any other list to replace the stored entries in full. An entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity.
Each entry names the ARN of an active AWS DevOps Agent integration in the account and Region. For each entry that the request adds, or whose integration or effective minimumSeverity it changes, the caller needs permission to view and to invoke that integration. At most one entry is accepted, and it covers the entire account. If any check fails, the request fails and nothing is stored. If the stored entries change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for these entries: the service compares against the entries it read for this request.
Observations is in preview release and is subject to change.
Type: Array of [AutoInvestigationEntry](API_AutoInvestigationEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1 item.
Required: No

 ** clientToken **
A token that identifies the request: 1 to 64 printable ASCII characters, with no spaces. For this operation, the token does not make a retry safe: the service checks only its format, and does not store the token or compare it with earlier requests, so a request sent again with the same token is processed again as a new request, not answered with the first result. Sending the same settings again saves them again, and a notification target sent without a targetId is added again with a new targetId. A retry fails with ConflictException only if another update of the configuration is saved while the retry is being processed. To find out whether an earlier attempt was saved, call GetIntelligenceConfiguration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** intelligenceEnabled **
Whether to enable Observations, which detects anomalies and correlates them into observations, for the calling account. Set it to true to enable and to false to disable.
Observations is in preview release and is subject to change.
Type: Boolean
Required: No

 ** kmsKeyArn **
Optional KMS key ARN to configure customer-managed encryption for anomaly data. The key must be in the calling account and in the current Region. A key in another account or another Region fails with ValidationException and nothing is saved.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):kms:[a-z0-9-]+:[0-9]{12}:key/(?:(?:mrk-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|mrk-[0-9a-f]{32})`
Required: No

 ** notificationTargets **
The destinations Intelligence notifications are sent to. Omit it to leave the stored targets unchanged, send an empty list to remove all targets, and send any other list to replace the stored list in full.
Send a new entry without a targetId; the service assigns one. For an existing entry, echo its targetId and its target, including metadata, unchanged; its filter may change. Every write that changes the list re-validates all of its targets, and if any target fails, the request fails with ValidationException and nothing is stored.
A save that adds a target, or changes the filter of a stored target, needs Intelligence already enabled on the account and not turned off by the same request, permission to view observations (cloudwatch:ListObservations), and kms:Decrypt on the configuration's customer managed key when one is set. A save that adds a slack or pagerduty target, or changes its filter, also needs cloudwatch:InvokeIntegration on its integration. A save that adds an sns target also needs sns:GetTopicAttributes on its topic. Removing targets and sending an empty list need none of these.
The list replaces the targets stored when the service reads the configuration for this request, so of two requests that change the targets one after the other, the later one replaces the list the earlier one saved. If the stored targets change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for the targets: the service compares against the targets it read for this request.
Observations is in preview release and is subject to change.
Type: Array of [IntelligenceNotificationTargetEntry](API_IntelligenceNotificationTargetEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** removeKmsKey **
Set to true to disassociate the configured KMS key. Mutually exclusive with kmsKeyArn; the service returns ValidationException if both are provided.
Type: Boolean
Required: No

## Response Elements
<a name="API_PutIntelligenceConfiguration_ResponseElements"></a>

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
<a name="API_PutIntelligenceConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** ConflictException **
The operation could not be completed because of a conflict with the current state of the resource.
 ** conflictType **
The type of conflict that caused the request to fail. Not always present.
 ** errorCode **
The error code associated with the conflict. Not always present.
 ** message **
A human-readable description of the conflict.
 ** resourceId **
The identifier of the resource that is in conflict. Not always present.
 ** resourceType **
The type of the resource that is in conflict. Not always present.
HTTP Status Code: 409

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
<a name="API_PutIntelligenceConfiguration_Examples"></a>

### Configure a customer-managed KMS key
<a name="API_PutIntelligenceConfiguration_Example_1"></a>

The following example sets the customer-managed KMS key used to encrypt the account's intelligence data. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_PutIntelligenceConfiguration_Example_1_Request"></a>

```
{
  "clientToken": "b3f8c7d6-5b4a-4c3d-9e2f-1a0b2c3d4e5f",
  "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
}
```

#### Sample Response
<a name="API_PutIntelligenceConfiguration_Example_1_Response"></a>

```
{
  "accountId": "123456789012",
  "createdAt": "2026-01-15T08:30:00Z",
  "intelligenceEnabled": true,
  "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
  "updatedAt": "2026-09-16T12:00:00Z"
}
```

### Add notification targets and turn on automatic investigations
<a name="API_PutIntelligenceConfiguration_Example_2"></a>

The following example, for an account that already has Observations enabled, adds a Slack target for HIGH observations of one service and an Amazon SNS target for every observation, and starts automatic investigations for HIGH observations. The service assigns each new target its targetId. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_PutIntelligenceConfiguration_Example_2_Request"></a>

```
{
  "autoInvestigations": [
    {
      "integrationArn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/f0e1d2c3-b4a5-4968-8776-655443322110",
      "minimumSeverity": "HIGH"
    }
  ],
  "clientToken": "c4a9d8e7-6c5b-4d4e-8f3a-2b1c0d9e8f7a",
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
          "channel": "checkout-oncall"
        },
        "type": "slack"
      }
    },
    {
      "target": {
        "arn": "arn:aws:sns:us-east-1:123456789012:checkout-oncall",
        "type": "sns"
      }
    }
  ]
}
```

#### Sample Response
<a name="API_PutIntelligenceConfiguration_Example_2_Response"></a>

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
<a name="API_PutIntelligenceConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/PutIntelligenceConfiguration)
