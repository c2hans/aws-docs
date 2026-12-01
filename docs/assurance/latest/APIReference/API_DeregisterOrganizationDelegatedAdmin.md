---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_DeregisterOrganizationDelegatedAdmin.html
---

# DeregisterOrganizationDelegatedAdmin

Removes the delegated administrator for AWS Assurance from your organization. The account that was the delegated administrator can no longer manage organization-scoped environments. The management account keeps ownership of any resources that the delegated administrator created.

Only the management account of the organization can call this operation.

## Request Parameters
<a name="API_DeregisterOrganizationDelegatedAdmin_RequestParameters"></a>

 ** accountId **
The 12-digit AWS account ID of the delegated administrator to deregister. Must currently be registered as a delegated administrator for AWS Assurance in the caller's organization.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

## Response Elements
<a name="API_DeregisterOrganizationDelegatedAdmin_ResponseElements"></a>

The following elements are returned by the service.

 ** accountId **
The account ID that was deregistered.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`

 ** organizationId **
The ID of the organization that AWS Assurance removed the delegated administrator from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 34.
Pattern: `o-[a-z0-9]{10,32}`

## Errors
<a name="API_DeregisterOrganizationDelegatedAdmin_Errors"></a>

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
<a name="API_DeregisterOrganizationDelegatedAdmin_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/DeregisterOrganizationDelegatedAdmin)
