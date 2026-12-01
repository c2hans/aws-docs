---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_GetNode.html
---

# GetNode

Returns information about the specified appliance node.

## Request Syntax
<a name="API_BKE_GetNode_RequestSyntax"></a>

```
GET /appliances/appliance/{{ApplianceArn}}/node/{{NodeArn}} HTTP/1.1
```

## URI Request Parameters
<a name="API_BKE_GetNode_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_GetNode_RequestSyntax) **   <a name="Backup-BKE_GetNode-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** [NodeArn](#API_BKE_GetNode_RequestSyntax) **   <a name="Backup-BKE_GetNode-request-uri-NodeArn"></a>
The Amazon Resource Name (ARN) of the appliance node.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}`
Required: Yes

## Request Body
<a name="API_BKE_GetNode_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_BKE_GetNode_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApplianceArn": "string",
   "CreatedAt": number,
   "DeletedAt": number,
   "EnvironmentType": "string",
   "HealthStatus": "string",
   "IpAddress": "string",
   "NodeArn": "string",
   "NodeManagementStatus": "string",
   "Notifications": [
      {
         "Message": "string"
      }
   ],
   "SoftwareVersion": "string",
   "Tags": {
      "string" : "string"
   }
}
```

## Response Elements
<a name="API_BKE_GetNode_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApplianceArn](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`

 ** [CreatedAt](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-CreatedAt"></a>
The date and time that the appliance node was created.
Type: Timestamp

 ** [DeletedAt](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-DeletedAt"></a>
The date and time that the appliance node was deleted.
Type: Timestamp

 ** [EnvironmentType](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-EnvironmentType"></a>
The environment in which the appliance runs.
Type: String
Valid Values: `EC2 | VMWARE`

 ** [HealthStatus](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-HealthStatus"></a>
The health status of the appliance node.
Type: String
Valid Values: `UNKNOWN | HEALTHY | WARNING | CRITICAL`

 ** [IpAddress](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-IpAddress"></a>
The IP address of the appliance node.
Type: String

 ** [NodeArn](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-NodeArn"></a>
The Amazon Resource Name (ARN) of the appliance node.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}`

 ** [NodeManagementStatus](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-NodeManagementStatus"></a>
The management status of the appliance node.
Type: String
Valid Values: `PENDING_VERIFICATION | PENDING_NODE_ADDITION | AVAILABLE | FAILED | UPDATING | DELETING | DELETED`

 ** [Notifications](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-Notifications"></a>
The notifications for the appliance node.
Type: Array of [Notification](API_BKE_Notification.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [SoftwareVersion](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-SoftwareVersion"></a>
The software version of the appliance node.
Type: String

 ** [Tags](#API_BKE_GetNode_ResponseSyntax) **   <a name="Backup-BKE_GetNode-response-Tags"></a>
The tags associated with the resource.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`

## Errors
<a name="API_BKE_GetNode_Errors"></a>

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
<a name="API_BKE_GetNode_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/GetNode)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/GetNode)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/GetNode)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/GetNode)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/GetNode)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/GetNode)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/GetNode)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/GetNode)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/GetNode)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/GetNode)
