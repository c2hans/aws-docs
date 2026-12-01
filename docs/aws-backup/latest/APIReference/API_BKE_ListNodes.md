---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ListNodes.html
---

# ListNodes

Returns a list of nodes belonging to the specified appliance. Use the pagination token to retrieve additional results.

## Request Syntax
<a name="API_BKE_ListNodes_RequestSyntax"></a>

```
GET /appliances/appliance/{{ApplianceArn}}/nodes?maxResults={{MaxResults}}&nextToken={{NextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_BKE_ListNodes_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApplianceArn](#API_BKE_ListNodes_RequestSyntax) **   <a name="Backup-BKE_ListNodes-request-uri-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** [MaxResults](#API_BKE_ListNodes_RequestSyntax) **   <a name="Backup-BKE_ListNodes-request-uri-MaxResults"></a>
The maximum number of results to return in a single response.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [NextToken](#API_BKE_ListNodes_RequestSyntax) **   <a name="Backup-BKE_ListNodes-request-uri-NextToken"></a>
The token returned by a previous call to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 5000.
Pattern: `[!-~]+`

## Request Body
<a name="API_BKE_ListNodes_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_BKE_ListNodes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NextToken": "string",
   "Nodes": [
      {
         "ApplianceArn": "string",
         "CreatedAt": number,
         "DeletedAt": number,
         "EnvironmentType": "string",
         "HealthStatus": "string",
         "IpAddress": "string",
         "NodeArn": "string",
         "NodeManagementStatus": "string",
         "Notifications": [
            {
               "Message": "string"
            }
         ],
         "SoftwareVersion": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BKE_ListNodes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NextToken](#API_BKE_ListNodes_ResponseSyntax) **   <a name="Backup-BKE_ListNodes-response-NextToken"></a>
The token to use to retrieve the next page of results. If there are no additional results, this value is not returned.
Type: String

 ** [Nodes](#API_BKE_ListNodes_ResponseSyntax) **   <a name="Backup-BKE_ListNodes-response-Nodes"></a>
The list of nodes belonging to the appliance.
Type: Array of [ApplianceNodeListMember](API_BKE_ApplianceNodeListMember.md) objects

## Errors
<a name="API_BKE_ListNodes_Errors"></a>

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
<a name="API_BKE_ListNodes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/ListNodes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ListNodes)
