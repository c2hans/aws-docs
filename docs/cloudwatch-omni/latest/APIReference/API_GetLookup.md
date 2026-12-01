---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetLookup.html
---

# GetLookup

Returns the metadata of the specified lookup table.

## Request Parameters
<a name="API_GetLookup_RequestParameters"></a>

 ** identifier **
The id of the lookup table to return.
Type: String
Length Constraints: Fixed length of 25.
Required: Yes

## Response Elements
<a name="API_GetLookup_ResponseElements"></a>

The following elements are returned by the service.

 ** arn **
The ARN of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`

 ** columns **
The column names, in header order.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z_][a-z0-9_]*`

 ** createdAt **
The timestamp when the lookup table was created.
Type: Timestamp

 ** description **
The description of the lookup table.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.

 ** kmsKeyArn **
The ARN of the customer managed KMS key the lookup table's content is encrypted with, if one was supplied when the table was created.
Type: String
Pattern: `arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+`

 ** name **
The name of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z_][a-z0-9_]*`

 ** rowCount **
The number of data rows, excluding the CSV header record.
Type: Long

 ** sizeBytes **
The size in bytes of the CSV content the table was last written from.
Type: Long

 ** updatedAt **
The timestamp when the lookup table's content was last written.
Type: Timestamp

## Errors
<a name="API_GetLookup_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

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
<a name="API_GetLookup_Examples"></a>

### Get a lookup table
<a name="API_GetLookup_Example_1"></a>

The following example returns a lookup table's metadata. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_GetLookup_Example_1_Request"></a>

```
{
  "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz"
}
```

#### Sample Response
<a name="API_GetLookup_Example_1_Response"></a>

```
{
  "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
  "columns": [
    "service",
    "team"
  ],
  "createdAt": "2026-10-18T09:05:12Z",
  "description": "Owning team per service",
  "name": "service_owners",
  "rowCount": 2,
  "sizeBytes": 48,
  "updatedAt": "2026-10-20T14:22:31Z"
}
```

## See Also
<a name="API_GetLookup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/GetLookup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GetLookup)
