---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_CreateAppliance.html
---

# CreateAppliance

Creates an appliance with the specified network configuration and returns its activation information.

## Request Syntax
<a name="API_BKE_CreateAppliance_RequestSyntax"></a>

```
POST /appliances/appliance HTTP/1.1
Content-type: application/json

{
   "ApplianceIamRoleArn": "{{string}}",
   "ApplianceName": "{{string}}",
   "ClientToken": "{{string}}",
   "EnvironmentType": "{{string}}",
   "NetworkConfiguration": {
      "DnsServers": [ "{{string}}" ],
      "DomainName": "{{string}}",
      "NtpServers": [ "{{string}}" ],
      "SearchDomains": [ "{{string}}" ],
      "SubnetGateway": "{{string}}",
      "SubnetMask": "{{string}}"
   },
   "NodeFaultTolerance": {{number}},
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_BKE_CreateAppliance_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_BKE_CreateAppliance_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ApplianceIamRoleArn](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-ApplianceIamRoleArn"></a>
The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+`
Required: Yes

 ** [ApplianceName](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-ApplianceName"></a>
The name of the appliance.
Type: String
Required: Yes

 ** [ClientToken](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure that the request is idempotent.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** [EnvironmentType](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-EnvironmentType"></a>
The environment in which the appliance runs.
Type: String
Valid Values: `EC2 | VMWARE`
Required: Yes

 ** [NetworkConfiguration](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-NetworkConfiguration"></a>
The network configuration of the appliance.
Type: [ApplianceNetworkConfigurationForCreate](API_BKE_ApplianceNetworkConfigurationForCreate.md) object
Required: Yes

 ** [NodeFaultTolerance](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-NodeFaultTolerance"></a>
The number of node failures that the appliance can tolerate.
Type: Integer
Required: Yes

 ** [Tags](#API_BKE_CreateAppliance_RequestSyntax) **   <a name="Backup-BKE_CreateAppliance-request-Tags"></a>
The tags to associate with the appliance.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 200 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

## Response Syntax
<a name="API_BKE_CreateAppliance_ResponseSyntax"></a>

```
HTTP/1.1 201
Content-type: application/json

{
   "ActivationToken": "string",
   "ActivationTokenExpiresAt": number,
   "ApplianceArn": "string",
   "AwsOvaImageRootCertificateDownloadUrl": "string",
   "CreatedAt": number,
   "Image": "string"
}
```

## Response Elements
<a name="API_BKE_CreateAppliance_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [ActivationToken](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-ActivationToken"></a>
The token used to activate the appliance.
Type: String

 ** [ActivationTokenExpiresAt](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-ActivationTokenExpiresAt"></a>
The date and time that the activation token expires.
Type: Timestamp

 ** [ApplianceArn](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`

 ** [AwsOvaImageRootCertificateDownloadUrl](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-AwsOvaImageRootCertificateDownloadUrl"></a>
The URL to download the root certificate for the appliance's Open Virtual Appliance (OVA) image.
Type: String

 ** [CreatedAt](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-CreatedAt"></a>
The date and time that the appliance was created.
Type: Timestamp

 ** [Image](#API_BKE_CreateAppliance_ResponseSyntax) **   <a name="Backup-BKE_CreateAppliance-response-Image"></a>
The appliance image to deploy: the Amazon Machine Image (AMI) ID for an `EC2` appliance, or the URL to download the Open Virtual Appliance (OVA) image for a `VMWARE` appliance.
Type: String

## Errors
<a name="API_BKE_CreateAppliance_Errors"></a>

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

 ** ServiceQuotaExceededException **
The request would exceed a service quota.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied because the request rate is too high.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters.
HTTP Status Code: 400

## See Also
<a name="API_BKE_CreateAppliance_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/CreateAppliance)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/CreateAppliance)
