---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListLookups.html
---

# ListLookups

Lists the lookup tables in the caller's account and Region.

Returns a summary for each table. Content is not included.

## Request Parameters
<a name="API_ListLookups_RequestParameters"></a>

 ** maxResults **
The maximum number of lookup tables to return per page.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
A token to retrieve the next page of results.
Type: String
Required: No

## Response Elements
<a name="API_ListLookups_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The list of lookup table summaries.
Type: Array of [LookupSummary](API_LookupSummary.md) objects

 ** nextToken **
A token to retrieve the next page of results, or null if there are no more results.
Type: String

## Errors
<a name="API_ListLookups_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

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
<a name="API_ListLookups_Examples"></a>

### List the lookup tables in an account and Region
<a name="API_ListLookups_Example_1"></a>

The following example returns a page of lookup table summaries. Content is not included. A nextToken is returned when more results are available. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListLookups_Example_1_Request"></a>

```
{
  "maxResults": 10
}
```

#### Sample Response
<a name="API_ListLookups_Example_1_Response"></a>

```
{
  "items": [
    {
      "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
      "columns": [
        "service",
        "team",
        "oncall"
      ],
      "createdAt": "2026-09-16T14:22:31Z",
      "description": "Owning team per service",
      "name": "service_owners",
      "rowCount": 42,
      "sizeBytes": 2048,
      "updatedAt": "2026-10-20T14:22:31Z"
    }
  ],
  "nextToken": "eyJvZmZzZXQiOjEwfQ=="
}
```

## See Also
<a name="API_ListLookups_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListLookups)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListLookups)
