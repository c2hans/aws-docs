---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_GetSseConnectRoutes.html
---

# GetSseConnectRoutes

Lists the routes of an SSE connect in a Region. You can filter the routes by destination CIDR block or by route destination. Results are paginated. Use the `NextToken` parameter to retrieve additional results.

## Request Syntax
<a name="API_GetSseConnectRoutes_RequestSyntax"></a>

```
POST /sse-connects/{{SseConnectId}}/routes HTTP/1.1
Content-type: application/json

{
   "DestinationFilters": {
      "{{string}}" : [ "{{string}}" ]
   },
   "ExactCidrMatches": [ "{{string}}" ],
   "MaxResults": {{number}},
   "NextToken": "{{string}}",
   "RegionName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_GetSseConnectRoutes_RequestParameters"></a>

The request uses the following URI parameters.

 ** [SseConnectId](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-uri-SseConnectId"></a>
The ID of the SSE connect.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-[0-9a-f]{8,17}$`
Required: Yes

## Request Body
<a name="API_GetSseConnectRoutes_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [DestinationFilters](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-DestinationFilters"></a>
Filters the routes by route destination. A route matches a filter if any of its destinations has one of the filter values. If you specify more than one filter, a route must match all of them. The following filters are supported:
+  `sse-connect-transit-gateway-attachment-id` – The ID of an SSE connect transit gateway attachment.
+  `sse-connect-core-network-attachment-id` – The ID of an SSE connect core network attachment.
+  `sse-region` – The Region of the SSE provider destination.
+  `sse-vendor` – The SSE provider of the destination.
+  `sse-route-type` – The type of SSE provider route, `DEFAULT` or `SNAT`.
Type: String to array of strings map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Key Length Constraints: Maximum length of 128.
Key Pattern: `^[0-9a-zA-Z\.-]*$`
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Maximum length of 255.
Pattern: `^[0-9a-zA-Z\*\.\\/\?-]*$`
Required: No

 ** [ExactCidrMatches](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-ExactCidrMatches"></a>
Returns only the routes whose destination CIDR block exactly matches one of these CIDR blocks.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [MaxResults](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-MaxResults"></a>
The maximum number of results to return.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 500.
Required: No

 ** [NextToken](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-NextToken"></a>
The token for the next page of results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`
Required: No

 ** [RegionName](#API_GetSseConnectRoutes_RequestSyntax) **   <a name="networkmanager-GetSseConnectRoutes-request-RegionName"></a>
The Region to return routes for. The Region must be one of the Regions of the SSE connect or a Region where the SSE connect has an attachment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`
Required: Yes

## Response Syntax
<a name="API_GetSseConnectRoutes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NextToken": "string",
   "Routes": [
      {
         "DestinationCidrBlock": "string",
         "Destinations": [
            {
               "CoreNetworkDestination": {
                  "SseConnectCoreNetworkAttachmentId": "string"
               },
               "SseDestination": {
                  "SseRegion": "string",
                  "SseRouteType": "string",
                  "SseVendor": "string"
               },
               "TransitGatewayDestination": {
                  "SseConnectTransitGatewayAttachmentId": "string"
               }
            }
         ],
         "Source": "string"
      }
   ]
}
```

## Response Elements
<a name="API_GetSseConnectRoutes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NextToken](#API_GetSseConnectRoutes_ResponseSyntax) **   <a name="networkmanager-GetSseConnectRoutes-response-NextToken"></a>
The token for the next page of results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`

 ** [Routes](#API_GetSseConnectRoutes_ResponseSyntax) **   <a name="networkmanager-GetSseConnectRoutes-response-Routes"></a>
The routes.
Type: Array of [SseConnectRoute](API_SseConnectRoute.md) objects

## Errors
<a name="API_GetSseConnectRoutes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 403

 ** InternalServerException **
The request has failed due to an internal error.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource could not be found.
 ** Context **
The specified resource could not be found.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints.
 ** Fields **
The fields that caused the error, if applicable.
 ** Reason **
The reason for the error.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 400

## See Also
<a name="API_GetSseConnectRoutes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/GetSseConnectRoutes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/GetSseConnectRoutes)
