---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetMonitorScopeSuggestions.html
---

# GetMonitorScopeSuggestions

Returns the accounts that are sending traffic to, or receiving traffic from, resources in a monitor, but that aren't included in the monitoring scope for the monitor. By adding the suggested accounts to your scope, you enable Network Flow Monitor to resolve the network paths for that traffic.

## Request Syntax
<a name="API_GetMonitorScopeSuggestions_RequestSyntax"></a>

```
GET /monitor-scope-suggestions?maxResults={{maxResults}}&monitorArn={{monitorArn}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetMonitorScopeSuggestions_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_GetMonitorScopeSuggestions_RequestSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-request-uri-maxResults"></a>
The number of query results that you want to return with this call.
Valid Range: Minimum value of 1. Maximum value of 25.

 ** [monitorArn](#API_GetMonitorScopeSuggestions_RequestSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-request-uri-monitorArn"></a>
The Amazon Resource Name (ARN) of the monitor that you want to return scope suggestions for.
Length Constraints: Minimum length of 20. Maximum length of 512.
Pattern: `arn:.*`
Required: Yes

 ** [nextToken](#API_GetMonitorScopeSuggestions_RequestSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-request-uri-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.

## Request Body
<a name="API_GetMonitorScopeSuggestions_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetMonitorScopeSuggestions_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "accountsToAdd": [
      {
         "accountId": "string",
         "membership": "string",
         "region": "string"
      }
   ],
   "nextToken": "string",
   "status": "string",
   "updatedAt": number
}
```

## Response Elements
<a name="API_GetMonitorScopeSuggestions_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [accountsToAdd](#API_GetMonitorScopeSuggestions_ResponseSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-response-accountsToAdd"></a>
The accounts that you can add to the monitoring scope, so that Network Flow Monitor can resolve the network paths for traffic to and from resources in those accounts.
Type: Array of [AccountToAdd](API_AccountToAdd.md) objects

 ** [nextToken](#API_GetMonitorScopeSuggestions_ResponseSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-response-nextToken"></a>
The token for the next set of results. You receive this token from a previous call.
Type: String

 ** [status](#API_GetMonitorScopeSuggestions_ResponseSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-response-status"></a>
The coverage status of the monitoring scope for the monitor. The status can be one of the following
+  `COMPLETE`: The scope includes every account that sends traffic to, or receives traffic from, resources in the monitor.
+  `INCOMPLETE`: There are accounts that you can add to the scope.
+  `PENDING`: Network Flow Monitor is determining the coverage of the scope.
+  `STALE`: The coverage of the scope was last determined too long ago to be current.
Type: String
Valid Values: `COMPLETE | INCOMPLETE | PENDING | STALE`

 ** [updatedAt](#API_GetMonitorScopeSuggestions_ResponseSyntax) **   <a name="networkflowmonitor-GetMonitorScopeSuggestions-response-updatedAt"></a>
The date and time when Network Flow Monitor last determined the coverage of the monitoring scope.
Type: Timestamp

## Errors
<a name="API_GetMonitorScopeSuggestions_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient permission to perform this action.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The request specifies a resource that doesn't exist.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 429

 ** ValidationException **
Invalid request.
HTTP Status Code: 400

## See Also
<a name="API_GetMonitorScopeSuggestions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/GetMonitorScopeSuggestions)
