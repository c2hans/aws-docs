---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GetAssessmentReportContent.html
---

# GetAssessmentReportContent

Returns an assessment report. The export must have the status `COMPLETED`.

A completed report stays available for at least 12 hours after the export starts. If the report is no longer available, start a new export.

## Request Parameters
<a name="API_GetAssessmentReportContent_RequestParameters"></a>

 ** environmentArn **
The ARN of the environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** exportId **
The identifier of an export that has the status `COMPLETED`.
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
<a name="API_GetAssessmentReportContent_ResponseElements"></a>

The following elements are returned by the service.

 ** content **
The report file.
Type: Base64-encoded binary data object
Length Constraints: Minimum length of 1. Maximum length of 10485760.

 ** contentType **
The media type of the report. The only value is `PDF`.
Type: String
Valid Values: `application/pdf`

## Errors
<a name="API_GetAssessmentReportContent_Errors"></a>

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
<a name="API_GetAssessmentReportContent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/GetAssessmentReportContent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GetAssessmentReportContent)
