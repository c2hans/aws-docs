---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListObservations.html
---

# ListObservations

This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Lists observations matching the given filters.

## Request Parameters
<a name="API_ListObservations_RequestParameters"></a>

 ** filters **
Criteria restricting which observations are returned.
Type: [ObservationFilters](API_ObservationFilters.md) object
Required: No

 ** maxResults **
The maximum number of observations to return in a single page. Valid range is 1 to 100. When omitted, the service defaults to 50.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** nextToken **
Pagination token from a previous response, to retrieve the next page.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** observationIds **
Optional batch-get filter. When set, observations are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned observations per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them.
observationIds is mutually exclusive with filters: passing filters alongside observationIds returns a ValidationException. Use a follow-up ListObservations call without observationIds for filtered queries.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: No

## Response Elements
<a name="API_ListObservations_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The observations matching the request, most recently updated first.
Type: Array of [Observation](API_Observation.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** nextToken **
Pagination token for the next page; absent when there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListObservations_Errors"></a>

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
<a name="API_ListObservations_Examples"></a>

### List the most severe open observations
<a name="API_ListObservations_Example_1"></a>

The following example lists observations, filtered to the HIGH severity in the ACTIVE status, most recently updated first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_ListObservations_Example_1_Request"></a>

```
{
  "filters": {
    "severity": [
      "HIGH"
    ],
    "status": [
      "ACTIVE"
    ]
  },
  "maxResults": 50
}
```

#### Sample Response
<a name="API_ListObservations_Example_1_Response"></a>

```
{
  "items": [
    {
      "accountId": "123456789012",
      "affectedNodes": [
        {
          "accountId": "123456789012",
          "cloudProvider": "aws",
          "name": "checkout-service",
          "nodeType": "SERVICE",
          "region": "us-east-1"
        },
        {
          "accountId": "123456789012",
          "cloudProvider": "aws",
          "name": "payments-service",
          "nodeType": "SERVICE",
          "region": "us-east-1"
        }
      ],
      "anomalies": [
        "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
        "7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b"
      ],
      "createdAt": "2026-09-16T00:05:00Z",
      "observationId": "6f2c1a4b8e0d3f5a7c91",
      "reasoning": "1. Checkout p99 latency increased sharply. 2. The rise aligns with slower responses from the payments dependency. 3. Both signals localize to the same Region.",
      "severity": "HIGH",
      "status": "ACTIVE",
      "summary": "Checkout latency rose after its payments dependency began responding slowly. The slowdown is concentrated in one Region.",
      "title": "Elevated checkout latency from a payments dependency",
      "updatedAt": "2026-09-16T00:42:00Z"
    }
  ],
  "nextToken": "eyJvZmZzZXQiOjUwfQ=="
}
```

## See Also
<a name="API_ListObservations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/ListObservations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ListObservations)
