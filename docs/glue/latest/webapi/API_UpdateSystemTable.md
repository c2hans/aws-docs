---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_UpdateSystemTable.html
---

# UpdateSystemTable

Updates the status of a single AWS Glue system table for the account in the current Region. Provisioning happens asynchronously; use `GetSystemTable` to retrieve the resulting state of the table.

## Request Syntax
<a name="API_UpdateSystemTable_RequestSyntax"></a>

```
{
   "Action": "{{string}}",
   "AdditionalConfiguration": {
      "{{string}}" : "{{string}}"
   },
   "EncryptionConfiguration": {
      "EncryptionType": "{{string}}",
      "KmsKeyArn": "{{string}}"
   },
   "SystemTableType": "{{string}}"
}
```

## Request Parameters
<a name="API_UpdateSystemTable_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Action](#API_UpdateSystemTable_RequestSyntax) **   <a name="Glue-UpdateSystemTable-request-Action"></a>
The action to perform on the system table. Valid values are `ENABLE` and `DISABLE`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** [AdditionalConfiguration](#API_UpdateSystemTable_RequestSyntax) **   <a name="Glue-UpdateSystemTable-request-AdditionalConfiguration"></a>
A map of additional configuration properties to apply to the system table.
Type: String to string map
Map Entries: Maximum number of 100 items.
Key Length Constraints: Minimum length of 1. Maximum length of 1024.
Value Length Constraints: Minimum length of 1. Maximum length of 16384.
Required: No

 ** [EncryptionConfiguration](#API_UpdateSystemTable_RequestSyntax) **   <a name="Glue-UpdateSystemTable-request-EncryptionConfiguration"></a>
The encryption configuration to apply to the system table. This field is valid only when `Action` is `ENABLE`. If you don't specify it, the table is encrypted using `SSE_S3`.
Type: [SystemTableEncryptionConfiguration](API_SystemTableEncryptionConfiguration.md) object
Required: No

 ** [SystemTableType](#API_UpdateSystemTable_RequestSyntax) **   <a name="Glue-UpdateSystemTable-request-SystemTableType"></a>
The type of the system table to update. Valid values are `GLUE_JOB_RUNS` and `GLUE_SESSIONS`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## Response Elements
<a name="API_UpdateSystemTable_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateSystemTable_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ConcurrentModificationException **
Two processes are trying to modify a resource simultaneously.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** InternalServiceException **
An internal service error occurred.
 ** Message **
A message describing the problem.
HTTP Status Code: 500

 ** InvalidInputException **
The input provided was not valid.
 ** FromFederationSource **
Indicates whether or not the exception relates to a federated source.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** OperationNotSupportedException **
The operation is not available in the region.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** OperationTimeoutException **
The operation timed out.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ResourceNumberLimitExceededException **
A resource numerical limit was exceeded.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ThrottlingException **
The throttling threshhold was exceeded.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

## See Also
<a name="API_UpdateSystemTable_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/UpdateSystemTable)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/UpdateSystemTable)
