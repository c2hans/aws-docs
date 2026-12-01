---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_PutAgentUpgradeSettings.html
---

# PutAgentUpgradeSettings

Configures daily automatic agent upgrade settings for an appliance.

When `EnableAutoUpgrade` is `true`, you must specify both `StartHourUtc` and `EndHourUtc`. These values define the daily UTC window during which the appliance can be upgraded automatically. The upgrade starts once a day at a random time within this window.
+ If `EnableAutoUpgrade` is `false`, `StartHourUtc` and `EndHourUtc` are ignored.
+ The window can span midnight. For example, a `StartHourUtc` of 22 and an `EndHourUtc` of 4 sets a window from 10:00 PM to 4:00 AM UTC.
+ The window must be at least 1 hour long, so `StartHourUtc` and `EndHourUtc` can't be the same.

## Request Syntax
<a name="API_BKE_PutAgentUpgradeSettings_RequestSyntax"></a>

```
PUT /appliances/appliance/{{ApplianceArn}}/agent-upgrade-settings HTTP/1.1
Content-type: application/json

{
   "EnableAutoUpgrade": {{boolean}},
   "EndHourUtc": {{number}},
   "StartHourUtc": {{number}}
}
```

## URI Request Parameters
<a name="API_BKE_PutAgentUpgradeSettings_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_PutAgentUpgradeSettings_RequestSyntax) **   <a name="Backup-BKE_PutAgentUpgradeSettings-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

## Request Body
<a name="API_BKE_PutAgentUpgradeSettings_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [EnableAutoUpgrade](#API_BKE_PutAgentUpgradeSettings_RequestSyntax) **   <a name="Backup-BKE_PutAgentUpgradeSettings-request-EnableAutoUpgrade"></a>
Specifies whether automatic agent upgrades are enabled for the appliance.
Type: Boolean
Required: Yes

 ** [EndHourUtc](#API_BKE_PutAgentUpgradeSettings_RequestSyntax) **   <a name="Backup-BKE_PutAgentUpgradeSettings-request-EndHourUtc"></a>
Hour of day in UTC (0-23 inclusive).
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 23.
Required: No

 ** [StartHourUtc](#API_BKE_PutAgentUpgradeSettings_RequestSyntax) **   <a name="Backup-BKE_PutAgentUpgradeSettings-request-StartHourUtc"></a>
Hour of day in UTC (0-23 inclusive).
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 23.
Required: No

## Response Syntax
<a name="API_BKE_PutAgentUpgradeSettings_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_BKE_PutAgentUpgradeSettings_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_BKE_PutAgentUpgradeSettings_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The request was denied because you do not have permission to perform the requested operation.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the specified resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal server error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate is too high.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters.
HTTP Status Code: 400

## See Also
<a name="API_BKE_PutAgentUpgradeSettings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/PutAgentUpgradeSettings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/PutAgentUpgradeSettings)
