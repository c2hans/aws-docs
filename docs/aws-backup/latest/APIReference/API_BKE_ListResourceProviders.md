---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ListResourceProviders.html
---

# ListResourceProviders

Returns a list of resource providers, optionally filtered by appliance or provider type. Use the pagination token to retrieve additional results.

## Request Syntax
<a name="API_BKE_ListResourceProviders_RequestSyntax"></a>

```
GET /resources/providers?applianceArn={{ApplianceArn}}&maxResults={{MaxResults}}&nextToken={{NextToken}}&resourceProviderType={{ResourceProviderType}} HTTP/1.1
```

## URI Request Parameters
<a name="API_BKE_ListResourceProviders_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_ListResourceProviders_RequestSyntax) **   <a name="Backup-BKE_ListResourceProviders-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance by which to filter the results.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`

 ** [MaxResults](#API_BKE_ListResourceProviders_RequestSyntax) **   <a name="Backup-BKE_ListResourceProviders-request-uri-MaxResults"></a>
The maximum number of results to return in a single response.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [NextToken](#API_BKE_ListResourceProviders_RequestSyntax) **   <a name="Backup-BKE_ListResourceProviders-request-uri-NextToken"></a>
The token returned by a previous call to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 5000.
Pattern: `[!-~]+`

 ** [ResourceProviderType](#API_BKE_ListResourceProviders_RequestSyntax) **   <a name="Backup-BKE_ListResourceProviders-request-uri-ResourceProviderType"></a>
The resource provider type by which to filter the results.
Valid Values: `MSSQL_SERVER | NAS_SHARE | ORACLEDB_SERVER | ORACLEDB_CLUSTER | SERVER_HOST | VMWARE_ESXI | VMWARE_VCENTER`

## Request Body
<a name="API_BKE_ListResourceProviders_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_BKE_ListResourceProviders_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Items": [
      {
         "AgentComplianceStatus": "string",
         "AgentUpgradeStatus": "string",
         "AgentUpgradeStatusMessage": "string",
         "AgentVersionCurrent": "string",
         "AgentVersionLatest": "string",
         "ApplianceArn": "string",
         "Arn": "string",
         "CreatedAt": number,
         "LastSyncCompletedAt": number,
         "LastSyncStartedAt": number,
         "Name": "string",
         "ProviderType": "string",
         "SecretConfigurationArn": "string",
         "Status": "string",
         "StatusMessage": "string",
         "UpdatedAt": number
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_BKE_ListResourceProviders_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Items](#API_BKE_ListResourceProviders_ResponseSyntax) **   <a name="Backup-BKE_ListResourceProviders-response-Items"></a>
The list of resource provider summaries.
Type: Array of [ResourceProviderListItem](API_BKE_ResourceProviderListItem.md) objects

 ** [NextToken](#API_BKE_ListResourceProviders_ResponseSyntax) **   <a name="Backup-BKE_ListResourceProviders-response-NextToken"></a>
The token to use to retrieve the next page of results. If there are no additional results, this value is not returned.
Type: String

## Errors
<a name="API_BKE_ListResourceProviders_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The request was denied because you do not have permission to perform the requested operation.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the specified resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal server error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate is too high.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters.
HTTP Status Code: 400

## See Also
<a name="API_BKE_ListResourceProviders_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/ListResourceProviders)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ListResourceProviders)
