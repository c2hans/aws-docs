---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateLookup.html
---

# CreateLookup

Creates a lookup table from CSV content.

A lookup table is a named set of rows that telemetry queries can join against. Every column is stored as a string. Lookup table names must be unique within the account and Region.

## Request Parameters
<a name="API_CreateLookup_RequestParameters"></a>

 ** body **
The CSV content of the lookup table. Exactly one of body and queryId must be specified.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10485760.
Required: No

 ** clientToken **
Idempotency token for safe retries. Retrying with the same token returns the original lookup table instead of creating a duplicate.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** description **
A description of the lookup table. An empty string is equivalent to omitting this field: the table is created with no description.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** kmsKeyArn **
The ARN of a customer managed KMS key used to encrypt the lookup table's content.
Type: String
Pattern: `arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+`
Required: No

 ** name **
The name of the lookup table. Lookup table names must be unique within the account and Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z_][a-z0-9_]*`
Required: Yes

 ** queryId **
The identifier of a query whose results become the lookup table's content.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** tags **
Resource tags.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

## Response Elements
<a name="API_CreateLookup_ResponseElements"></a>

The following elements are returned by the service.

 ** arn **
The ARN of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`

 ** createdAt **
The timestamp when the lookup table was created.
Type: Timestamp

## Errors
<a name="API_CreateLookup_Errors"></a>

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

 ** ServiceQuotaExceededException **
A service quota was exceeded.
HTTP Status Code: 402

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
<a name="API_CreateLookup_Examples"></a>

### Create a lookup table
<a name="API_CreateLookup_Example_1"></a>

The following example creates a lookup table from CSV content. The first CSV record is the header and supplies the column names. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CreateLookup_Example_1_Request"></a>

```
{
  "body": "service,team
checkout,payments
search,discovery
",
  "clientToken": "3f2a9c1e-7b04-4d8a-9e15-6c2b8d0f4a73",
  "description": "Owning team per service",
  "name": "service_owners",
  "tags": {
    "Team": "observability"
  }
}
```

#### Sample Response
<a name="API_CreateLookup_Example_1_Response"></a>

```
{
  "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
  "createdAt": "2026-10-20T14:22:31Z"
}
```

## See Also
<a name="API_CreateLookup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/CreateLookup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CreateLookup)
