---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_UpdateEvidence.html
---

# UpdateEvidence

Updates evidence metadata and manages control links (add or remove) and re-analysis without creating a new evidence version.

## Request Parameters
<a name="API_UpdateEvidence_RequestParameters"></a>

 ** addControlReferenceLinks **
The control links to add.
Type: Array of [ControlReference](API_ControlReference.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** description **
The optional new description.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Required: No

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** evidenceId **
The unique identifier of the evidence item.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** linkMode **
Controls whether AWS Assurance analyzes the latest version of the evidence again and suggests new control links. Specify one of the following values:
+  `AUTO` – Starts an analysis. The analysis only adds links. It keeps existing links, and it doesn't suggest links that you removed.
+  `MANUAL` – Doesn't run an analysis. This is the default if you omit this parameter.
You can't specify `DISABLED`. If an analysis that started less than 10 minutes ago is still running, AWS Assurance returns a `ConflictException`. Other changes in the same request might already be applied, so it's safe to retry.
Type: String
Valid Values: `AUTO | MANUAL | DISABLED`
Required: No

 ** project **
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** removeControlReferenceLinks **
The control links to remove. AWS Assurance doesn't suggest removed links again.
Type: Array of [ControlReference](API_ControlReference.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** title **
The optional new title.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## Errors
<a name="API_UpdateEvidence_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.
HTTP Status Code: 403

 ** ConflictException **
A conflict occurred (for example, resource already exists).
HTTP Status Code: 409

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
<a name="API_UpdateEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/UpdateEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/UpdateEvidence)
