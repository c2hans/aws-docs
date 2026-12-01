---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_UpdateLookup.html
---

# UpdateLookup

Replaces a lookup table's content, its description, or both.

Only the fields you provide are changed. Replacing the content replaces every row: there is no partial row update.

## Request Parameters
<a name="API_UpdateLookup_RequestParameters"></a>

 ** body **
The replacement CSV content of the lookup table. Omit to leave the content unchanged. At most one of body and queryId may be specified.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10485760.
Required: No

 ** description **
The new description of the lookup table. Omit to leave the description unchanged, or supply an empty string to remove it, leaving the table with no description.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** identifier **
The id of the lookup table to update.
Type: String
Length Constraints: Fixed length of 25.
Required: Yes

 ** kmsKeyArn **
The ARN of a customer managed KMS key used to encrypt the lookup table's content.
Type: String
Pattern: `arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+`
Required: No

 ** queryId **
The identifier of a query whose results become the lookup table's content.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## Response Elements
<a name="API_UpdateLookup_ResponseElements"></a>

The following elements are returned by the service.

 ** arn **
The ARN of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`

 ** updatedAt **
The timestamp when the lookup table's content was last written.
Type: Timestamp

## Errors
<a name="API_UpdateLookup_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** ConflictException **
The operation could not be completed because of a conflict with the current state of the resource.
 ** conflictType **
The type of conflict that caused the request to fail. Not always present.
 ** errorCode **
The error code associated with the conflict. Not always present.
 ** message **
A human-readable description of the conflict.
 ** resourceId **
The identifier of the resource that is in conflict. Not always present.
 ** resourceType **
The type of the resource that is in conflict. Not always present.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource does not exist.
 ** errorCode **
The error code associated with the failure.
 ** resourceId **
The identifier of the resource that could not be found. Not always present.
 ** resourceType **
The type of the resource that could not be found. Not always present.
HTTP Status Code: 404

 ** ThrottlingException **
The request was throttled due to exceeding the allowed request rate.
 ** retryAfterSeconds **
The number of seconds to wait before retrying the request. Not always present.
HTTP Status Code: 429

 ** ValidationException **
A parameter is specified incorrectly.
 ** errorCode **
The error code associated with the validation failure.
HTTP Status Code: 400

## Examples
<a name="API_UpdateLookup_Examples"></a>

### Replace a lookup table's content
<a name="API_UpdateLookup_Example_1"></a>

The following example replaces every row of a lookup table. The omitted description is left unchanged. Call GetLookup to read the table's metadata after the update. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_UpdateLookup_Example_1_Request"></a>

```
{
  "body": "service,team
checkout,payments
search,discovery
catalog,retail
",
  "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz"
}
```

#### Sample Response
<a name="API_UpdateLookup_Example_1_Response"></a>

```
{
  "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
  "updatedAt": "2026-10-20T16:04:09Z"
}
```

## See Also
<a name="API_UpdateLookup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/UpdateLookup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/UpdateLookup)
