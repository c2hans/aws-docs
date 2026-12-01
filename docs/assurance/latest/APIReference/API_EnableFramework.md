---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_EnableFramework.html
---

# EnableFramework

Enables a compliance framework for a project in a governance environment. AWS Assurance then assesses the project's resources against the framework's controls.

## Request Parameters
<a name="API_EnableFramework_RequestParameters"></a>

 ** assessmentMode **
The way that assessments run for the framework. The default is `SCHEDULED`.
+  `CONTINUOUS` – Runs assessments when a relevant change occurs.
+  `SCHEDULED` – Runs assessments on a recurring schedule.
Type: String
Valid Values: `SCHEDULED | CONTINUOUS`
Required: No

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** framework **
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** project **
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## Response Elements
<a name="API_EnableFramework_ResponseElements"></a>

The following elements are returned by the service.

 ** assessmentMode **
The way that assessments run for the framework. This field is empty if assessment modes aren't available for your account.
Type: String
Valid Values: `SCHEDULED | CONTINUOUS`

 ** environment **
The name of the governance environment the framework belongs to.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`

 ** framework **
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`

 ** frameworkVersion **
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`

 ** project **
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`

 ** type **
The type of the compliance framework.
Type: String
Valid Values: `MANAGED | CUSTOM`

## Errors
<a name="API_EnableFramework_Errors"></a>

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
<a name="API_EnableFramework_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/EnableFramework)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/EnableFramework)
