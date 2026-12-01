---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_GetAgentDownload.html
---

# GetAgentDownload

Returns the agent installer download URL and version for the specified appliance and platform.

## Request Syntax
<a name="API_BKE_GetAgentDownload_RequestSyntax"></a>

```
GET /appliances/appliance/{{ApplianceArn}}/agent?platform={{Platform}} HTTP/1.1
```

## URI Request Parameters
<a name="API_BKE_GetAgentDownload_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_GetAgentDownload_RequestSyntax) **   <a name="Backup-BKE_GetAgentDownload-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** [Platform](#API_BKE_GetAgentDownload_RequestSyntax) **   <a name="Backup-BKE_GetAgentDownload-request-uri-Platform"></a>
The platform and installation format for the agent download.
Valid Values: `WINDOWS | LINUX_RPM | LINUX_SUSE_RPM | LINUX_DEB | LINUX_SCRIPT`
Required: Yes

## Request Body
<a name="API_BKE_GetAgentDownload_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_BKE_GetAgentDownload_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AgentCertificateBundleDownloadUrl": "string",
   "AgentDownloadUrl": "string",
   "AgentVersion": "string",
   "SigningCertificateDownloadUrl": "string"
}
```

## Response Elements
<a name="API_BKE_GetAgentDownload_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgentCertificateBundleDownloadUrl](#API_BKE_GetAgentDownload_ResponseSyntax) **   <a name="Backup-BKE_GetAgentDownload-response-AgentCertificateBundleDownloadUrl"></a>
Presigned URL for this appliance's agent certificate bundle, passed to the agent installer. Valid for 15 minutes.
Type: String

 ** [AgentDownloadUrl](#API_BKE_GetAgentDownload_ResponseSyntax) **   <a name="Backup-BKE_GetAgentDownload-response-AgentDownloadUrl"></a>
The URL to download the agent installer.
Type: String

 ** [AgentVersion](#API_BKE_GetAgentDownload_ResponseSyntax) **   <a name="Backup-BKE_GetAgentDownload-response-AgentVersion"></a>
The version of the agent available for download.
Type: String

 ** [SigningCertificateDownloadUrl](#API_BKE_GetAgentDownload_ResponseSyntax) **   <a name="Backup-BKE_GetAgentDownload-response-SigningCertificateDownloadUrl"></a>
Public URL of the certificate that signed the installer.
Type: String

## Errors
<a name="API_BKE_GetAgentDownload_Errors"></a>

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
<a name="API_BKE_GetAgentDownload_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/GetAgentDownload)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/GetAgentDownload)
