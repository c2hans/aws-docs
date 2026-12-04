---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_UpdateSseConnect.html
---

# UpdateSseConnect

Updates the description or the Regions of an SSE connect. Specify at least one of `Description` or `SseRegions`. You can't change the SSE provider. The SSE connect must be in the `AVAILABLE` state.

You can't remove a Region while a core network is attached to the SSE connect in that Region. Update the core network attachment first.

## Request Syntax
<a name="API_UpdateSseConnect_RequestSyntax"></a>

```
PATCH /sse-connects/{{SseConnectId}} HTTP/1.1
Content-type: application/json

{
   "Description": "{{string}}",
   "DryRun": {{boolean}},
   "SseRegions": [ "{{string}}" ]
}
```

## URI Request Parameters
<a name="API_UpdateSseConnect_RequestParameters"></a>

The request uses the following URI parameters.

 ** [SseConnectId](#API_UpdateSseConnect_RequestSyntax) **   <a name="networkmanager-UpdateSseConnect-request-uri-SseConnectId"></a>
The ID of the SSE connect to update.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-[0-9a-f]{8,17}$`
Required: Yes

## Request Body
<a name="API_UpdateSseConnect_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Description](#API_UpdateSseConnect_RequestSyntax) **   <a name="networkmanager-UpdateSseConnect-request-Description"></a>
The new description of the SSE connect. If you omit this parameter, the description is unchanged.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [DryRun](#API_UpdateSseConnect_RequestSyntax) **   <a name="networkmanager-UpdateSseConnect-request-DryRun"></a>
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`.
Type: Boolean
Required: No

 ** [SseRegions](#API_UpdateSseConnect_RequestSyntax) **   <a name="networkmanager-UpdateSseConnect-request-SseRegions"></a>
The complete list of Regions where the SSE connect peers with the SSE provider. This list replaces the current Regions. You must specify at least two Regions, and the SSE provider must be available in each Region. If you omit this parameter, the Regions are unchanged.
Type: Array of strings
Array Members: Minimum number of 2 items. Maximum number of 30 items.
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`
Required: No

## Response Syntax
<a name="API_UpdateSseConnect_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "SseConnect": {
      "AttachmentRegions": [
         {
            "RegionName": "string"
         }
      ],
      "CreatedAt": number,
      "Description": "string",
      "PartnerLinkStatus": "string",
      "SseConnectArn": "string",
      "SseConnectId": "string",
      "SseRegions": [
         {
            "PeerHealthStatus": "string",
            "RegionName": "string"
         }
      ],
      "SseVendor": "string",
      "State": "string",
      "Tags": [
         {
            "Key": "string",
            "Value": "string"
         }
      ],
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_UpdateSseConnect_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [SseConnect](#API_UpdateSseConnect_ResponseSyntax) **   <a name="networkmanager-UpdateSseConnect-response-SseConnect"></a>
Information about the SSE connect.
Type: [SseConnect](API_SseConnect.md) object

## Errors
<a name="API_UpdateSseConnect_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 403

 ** ConflictException **
There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 409

 ** DryRunOperation **
You have the required permissions. You specified the `DryRun` parameter, so the request didn't run.
HTTP Status Code: 412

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
<a name="API_UpdateSseConnect_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/UpdateSseConnect)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/UpdateSseConnect)
