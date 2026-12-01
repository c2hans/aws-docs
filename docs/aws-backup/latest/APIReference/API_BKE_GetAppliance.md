---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_GetAppliance.html
---

# GetAppliance

Returns the configuration and status of the specified appliance. To retrieve the nodes belonging to the appliance, use ListNodes.

## Request Syntax
<a name="API_BKE_GetAppliance_RequestSyntax"></a>

```
GET /appliances/appliance/{{ApplianceArn}} HTTP/1.1
```

## URI Request Parameters
<a name="API_BKE_GetAppliance_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_GetAppliance_RequestSyntax) **   <a name="Backup-BKE_GetAppliance-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

## Request Body
<a name="API_BKE_GetAppliance_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_BKE_GetAppliance_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApplianceArn": "string",
   "ApplianceIamRoleArn": "string",
   "ApplianceManagementStatus": "string",
   "ApplianceName": "string",
   "ApplianceOperationMode": "string",
   "CreatedAt": number,
   "DeletedAt": number,
   "EnvironmentType": "string",
   "HealthStatus": "string",
   "NetworkConfiguration": {
      "DnsServers": [ "string" ],
      "DomainName": "string",
      "NtpServers": [ "string" ],
      "SearchDomains": [ "string" ],
      "SubnetGateway": "string",
      "SubnetMask": "string"
   },
   "NodeFaultTolerance": number,
   "Notifications": [
      {
         "Message": "string"
      }
   ],
   "PatchedAt": number,
   "SoftwareVersion": "string",
   "Tags": {
      "string" : "string"
   }
}
```

## Response Elements
<a name="API_BKE_GetAppliance_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApplianceArn](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`

 ** [ApplianceIamRoleArn](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-ApplianceIamRoleArn"></a>
The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+`

 ** [ApplianceManagementStatus](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-ApplianceManagementStatus"></a>
The management status of the appliance.
Type: String
Valid Values: `PENDING | AVAILABLE | DELETING | DELETED | UPDATING | DELETE_FAILED | DISCONNECTED | SUSPENDED`

 ** [ApplianceName](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-ApplianceName"></a>
The name of the appliance.
Type: String

 ** [ApplianceOperationMode](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-ApplianceOperationMode"></a>
The operation mode of the appliance.
Type: String
Valid Values: `PENDING | RUNNING | PAUSED`

 ** [CreatedAt](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-CreatedAt"></a>
The date and time that the appliance was created.
Type: Timestamp

 ** [DeletedAt](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-DeletedAt"></a>
The date and time that the appliance was deleted.
Type: Timestamp

 ** [EnvironmentType](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-EnvironmentType"></a>
The environment in which the appliance runs.
Type: String
Valid Values: `EC2 | VMWARE`

 ** [HealthStatus](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-HealthStatus"></a>
The health status of the appliance.
Type: String
Valid Values: `UNKNOWN | HEALTHY | WARNING | CRITICAL`

 ** [NetworkConfiguration](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-NetworkConfiguration"></a>
The network configuration of the appliance.
Type: [ApplianceNetworkConfigurationForGetAppliance](API_BKE_ApplianceNetworkConfigurationForGetAppliance.md) object

 ** [NodeFaultTolerance](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-NodeFaultTolerance"></a>
The number of node failures that the appliance can tolerate.
Type: Integer

 ** [Notifications](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-Notifications"></a>
The notifications for the appliance.
Type: Array of [Notification](API_BKE_Notification.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [PatchedAt](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-PatchedAt"></a>
The date and time that the appliance was last patched.
Type: Timestamp

 ** [SoftwareVersion](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-SoftwareVersion"></a>
The software version of the appliance.
Type: String

 ** [Tags](#API_BKE_GetAppliance_ResponseSyntax) **   <a name="Backup-BKE_GetAppliance-response-Tags"></a>
The tags associated with the resource.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`

## Errors
<a name="API_BKE_GetAppliance_Errors"></a>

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
<a name="API_BKE_GetAppliance_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/GetAppliance)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/GetAppliance)
