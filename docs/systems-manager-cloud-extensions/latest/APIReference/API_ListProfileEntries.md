---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ListProfileEntries.html
---

# ListProfileEntries

Lists the profile entries for a profile. A profile is a named configuration context in which extensions run. A profile entry connects one extension to one profile, and sets the version policy, settings, approved capabilities, and interface options for that extension.

## Request Syntax
<a name="API_ListProfileEntries_RequestSyntax"></a>

```
GET /profiles/{{profileIdentifier}}/entries?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListProfileEntries_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListProfileEntries_RequestSyntax) **   <a name="systemsmanagercloudextensions-ListProfileEntries-request-uri-maxResults"></a>
The maximum number of profile entries to return in one page. The valid range is 1 to 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListProfileEntries_RequestSyntax) **   <a name="systemsmanagercloudextensions-ListProfileEntries-request-uri-nextToken"></a>
The token for the next page of results. Use the value that the previous call returned.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9_-]+`

 ** [profileIdentifier](#API_ListProfileEntries_RequestSyntax) **   <a name="systemsmanagercloudextensions-ListProfileEntries-request-uri-profileIdentifier"></a>
The ID or name of the profile whose entries to list.
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `([a-z0-9]{10,63}|[a-z][a-z0-9]+([_-][a-z0-9]+)*)`
Required: Yes

## Request Body
<a name="API_ListProfileEntries_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListProfileEntries_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "items": [
      {
         "arn": "string",
         "createdAt": "string",
         "extensionDisplayName": "string",
         "extensionId": "string",
         "id": "string",
         "latestVersion": "string",
         "name": "string",
         "profileId": "string",
         "profileName": "string",
         "resolvedVersion": "string",
         "updatedAt": "string",
         "versionPolicy": {
            "updateStrategy": "string",
            "versionSelector": "string"
         }
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListProfileEntries_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [items](#API_ListProfileEntries_ResponseSyntax) **   <a name="systemsmanagercloudextensions-ListProfileEntries-response-items"></a>
The profile entries in this page of results.
Type: Array of [ProfileEntrySummary](API_ProfileEntrySummary.md) objects

 ** [nextToken](#API_ListProfileEntries_ResponseSyntax) **   <a name="systemsmanagercloudextensions-ListProfileEntries-response-nextToken"></a>
The token to use to retrieve the next page of results. This value is absent when there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9_-]+`

## Errors
<a name="API_ListProfileEntries_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform the operation.
 ** message **
A description of why the request was denied.
HTTP Status Code: 403

 ** InternalServerException **
The service couldn't process the request because of an internal error. Retry the request with capped exponential backoff and jitter.
 ** message **
A short summary that is the same for every `InternalServerException`.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request, from the `Retry-After` header. This value is present only when the service sets the header.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource doesn't exist, or you don't have permission to access it.
 ** identifier **
The identifier that was used to look up the resource.
 ** message **
A short summary that is the same for every `ResourceNotFoundException`. For the details, see `resourceType` and `identifier`.
 ** resourceType **
The type of the resource that wasn't found.
HTTP Status Code: 404

 ** ThrottlingException **
The request rate exceeded a limit. Retry the request with capped exponential backoff and jitter.
 ** message **
A description of the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request, from the `Retry-After` header. This value is present only when the service sets the header.
HTTP Status Code: 429

 ** ValidationException **
The request is malformed or contains parameter values that aren't valid.
 ** errors **
A list of the specific reasons that the request failed validation, when available.
 ** message **
A short summary that is the same for every `ValidationException`. For the details, see `reason` and `errors`.
 ** reason **
A classification of the validation failure. `FIELD_VALIDATION_FAILED` means that one or more input fields failed validation. `UNKNOWN_OPERATION` means that the requested operation doesn't exist. `CANNOT_PARSE` means that the request body couldn't be parsed, or doesn't have the shape that the operation expects.
HTTP Status Code: 400

## See Also
<a name="API_ListProfileEntries_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudextensions-2026-11-29/ListProfileEntries)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ListProfileEntries)
