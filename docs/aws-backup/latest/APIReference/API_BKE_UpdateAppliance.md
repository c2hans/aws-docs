---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_UpdateAppliance.html
---

# UpdateAppliance

Updates the name, configuration, or operation mode of the specified appliance.

## Request Syntax
<a name="API_BKE_UpdateAppliance_RequestSyntax"></a>

```
PATCH /appliances/appliance/{{ApplianceArn}} HTTP/1.1
Content-type: application/json

{
   "ApplianceIamRoleArn": "{{string}}",
   "ApplianceName": "{{string}}",
   "ApplianceOperationMode": "{{string}}",
   "NetworkConfiguration": {
      "DnsServers": [ "{{string}}" ],
      "DomainName": "{{string}}",
      "NtpServers": [ "{{string}}" ],
      "SearchDomains": [ "{{string}}" ]
   },
   "NodeFaultTolerance": {{number}}
}
```

## URI Request Parameters
<a name="API_BKE_UpdateAppliance_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

## Request Body
<a name="API_BKE_UpdateAppliance_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ApplianceIamRoleArn](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-ApplianceIamRoleArn"></a>
The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+`
Required: No

 ** [ApplianceName](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-ApplianceName"></a>
The name of the appliance.
Type: String
Required: No

 ** [ApplianceOperationMode](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-ApplianceOperationMode"></a>
The operation mode of the appliance.
Type: String
Valid Values: `RUNNING | PAUSED`
Required: No

 ** [NetworkConfiguration](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-NetworkConfiguration"></a>
The network configuration of the appliance.
Type: [ApplianceNetworkConfigurationForUpdate](API_BKE_ApplianceNetworkConfigurationForUpdate.md) object
Required: No

 ** [NodeFaultTolerance](#API_BKE_UpdateAppliance_RequestSyntax) **   <a name="Backup-BKE_UpdateAppliance-request-NodeFaultTolerance"></a>
The number of node failures that the appliance can tolerate.
Type: Integer
Required: No

## Response Syntax
<a name="API_BKE_UpdateAppliance_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApplianceArn": "string",
   "ApplianceName": "string",
   "ApplianceOperationMode": "string"
}
```

## Response Elements
<a name="API_BKE_UpdateAppliance_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApplianceArn](#API_BKE_UpdateAppliance_ResponseSyntax) **   <a name="Backup-BKE_UpdateAppliance-response-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`

 ** [ApplianceName](#API_BKE_UpdateAppliance_ResponseSyntax) **   <a name="Backup-BKE_UpdateAppliance-response-ApplianceName"></a>
The name of the appliance.
Type: String

 ** [ApplianceOperationMode](#API_BKE_UpdateAppliance_ResponseSyntax) **   <a name="Backup-BKE_UpdateAppliance-response-ApplianceOperationMode"></a>
The operation mode of the appliance.
Type: String
Valid Values: `PENDING | RUNNING | PAUSED`

## Errors
<a name="API_BKE_UpdateAppliance_Errors"></a>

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
<a name="API_BKE_UpdateAppliance_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/UpdateAppliance)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/UpdateAppliance)
