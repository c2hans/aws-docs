---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GetEvidence.html
---

# GetEvidence

Retrieves metadata for an evidence item.

## Request Parameters
<a name="API_GetEvidence_RequestParameters"></a>

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** evidenceId **
The unique identifier of the evidence item.
Type: String
Required: Yes

 ** evidenceVersion **
Specifies the version. Omit to get the latest version.
Type: Integer
Required: No

 ** project **
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## Response Elements
<a name="API_GetEvidence_ResponseElements"></a>

The following elements are returned by the service.

 ** checksum **
The checksum of the evidence content. Uploaded and Amazon S3 evidence use SHA-256. GitHub evidence uses SHA-1, because GitHub reports content hashes only in SHA-1.
Type: String

 ** createdAt **
The timestamp when the evidence was created.
Type: Timestamp

 ** description **
The optional description of the evidence.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.

 ** evidenceId **
The unique identifier of the evidence item.
Type: String

 ** lastAutoAnalysisStartedAt **
The time when the most recent automatic linking analysis of this evidence version started. For the result, see `status`. This field is absent if no analysis of this version has started.
Type: Timestamp

 ** linkedControls **
The controls this evidence is linked to.
Type: Array of [ControlReferenceDetail](API_ControlReferenceDetail.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** linkMode **
The auto-linking mode in effect for the evidence. AWS Assurance sets it when you add the evidence, or sets it to `AUTO` when you start a new analysis with `UpdateEvidence`.
Type: String
Valid Values: `AUTO | MANUAL | DISABLED`

 ** purpose **
What the evidence is for. AWS Assurance sets the purpose when you add the evidence.
Type: String
Valid Values: `CONTROL_EVIDENCE | SCAN_EVIDENCE | FRAMEWORK_SOURCE`

 ** reference **
The external reference URI if this is reference-based evidence.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** status **
The lifecycle status of the evidence.
Type: String
Valid Values: `VALID | SCANNING | QUARANTINED | SCAN_FAILED | NOT_AUTO_ANALYZED | VALID_AUTO_ANALYZED`

 ** title **
The human-readable title of the evidence.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.

 ** updatedAt **
The timestamp when the evidence was last updated.
Type: Timestamp

 ** uploadedBy **
The principal that supplied this evidence.
Type: String

 ** version **
The version number of the evidence.
Type: Integer

## Errors
<a name="API_GetEvidence_Errors"></a>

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
<a name="API_GetEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/GetEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GetEvidence)
