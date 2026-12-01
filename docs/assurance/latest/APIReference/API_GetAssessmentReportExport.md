---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GetAssessmentReportExport.html
---

# GetAssessmentReportExport

Gets the status of an assessment report export.

## Request Parameters
<a name="API_GetAssessmentReportExport_RequestParameters"></a>

 ** environmentArn **
The ARN of the environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** exportId **
The identifier of the export.
Type: String
Length Constraints: Minimum length of 26. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** project **
The project the export belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## Response Elements
<a name="API_GetAssessmentReportExport_ResponseElements"></a>

The following elements are returned by the service.

 ** controlIds **
The control that the report covers. This field is absent when the report covers the whole framework.
Type: Array of strings
Array Members: Fixed number of 1 item.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`

 ** createdAt **
The time when the export started.
Type: Timestamp

 ** exportId **
The identifier of the export.
Type: String
Length Constraints: Minimum length of 26. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** failureMessage **
A description of the failure. This field is present only when `status` is `FAILED`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.

 ** failureReason **
The reason that the export failed. This field is present only when `status` is `FAILED`. The reason is one of the following values:
+  `ENCRYPTED_CONTENT_UNREADABLE` – AWS Assurance couldn't decrypt content that the report needs. Restore access to the environment's AWS KMS key, and then start a new export.
+  `SYSTEM_ERROR` – AWS Assurance couldn't prepare the report. Start a new export to try again.
Type: String
Valid Values: `SYSTEM_ERROR | ENCRYPTED_CONTENT_UNREADABLE`

 ** framework **
The name of the framework the report covers.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`

 ** frameworkVersion **
The version of the framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`

 ** status **
The status of the export. The status is one of the following values:
+  `QUEUED` – The export is waiting to start.
+  `IN_PROGRESS` – AWS Assurance is preparing the report.
+  `COMPLETED` – The report is ready. Call `GetAssessmentReportContent` to get it.
+  `FAILED` – AWS Assurance couldn't prepare the report. `failureReason` and `failureMessage` describe the failure.
Type: String
Valid Values: `QUEUED | IN_PROGRESS | COMPLETED | FAILED`

 ** updatedAt **
The time when the export status last changed.
Type: Timestamp

## Errors
<a name="API_GetAssessmentReportExport_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.
HTTP Status Code: 403

 ** InternalServerException **
An internal server error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was throttled.
HTTP Status Code: 429

 ** ValidationException **
The request failed validation.
HTTP Status Code: 400

## See Also
<a name="API_GetAssessmentReportExport_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/GetAssessmentReportExport)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GetAssessmentReportExport)
