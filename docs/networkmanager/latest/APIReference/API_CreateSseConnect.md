---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_CreateSseConnect.html
---

# CreateSseConnect

Creates an Amazon VPC SSE connect (SSE connect). An SSE connect sends traffic from your AWS Transit Gateway or AWS Cloud WAN network through a third-party Security Service Edge (SSE) provider for inspection, policy enforcement, and internet egress.

You can create one SSE connect for each SSE provider in your account. The SSE provider must be available in each AWS Region that you specify. To find these Regions, use [ListSSERegions](API_ListSSERegions.md).

## Request Syntax
<a name="API_CreateSseConnect_RequestSyntax"></a>

```
POST /sse-connects HTTP/1.1
Content-type: application/json

{
   "ClientToken": "{{string}}",
   "Description": "{{string}}",
   "DryRun": {{boolean}},
   "SseLicenseModel": "{{string}}",
   "SseRegions": [ "{{string}}" ],
   "SseVendor": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_CreateSseConnect_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateSseConnect_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [Description](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-Description"></a>
A description of the SSE connect.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [DryRun](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-DryRun"></a>
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`.
Type: Boolean
Required: No

 ** [SseLicenseModel](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-SseLicenseModel"></a>
How you subscribe to the SSE provider. Valid values:
+  `BRING_YOUR_OWN_LICENSE` – You have an agreement directly with the SSE provider. This is the default.
+  `AWS_MARKETPLACE` – You subscribed to the SSE provider through AWS Marketplace.
Type: String
Valid Values: `BRING_YOUR_OWN_LICENSE | AWS_MARKETPLACE`
Required: No

 ** [SseRegions](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-SseRegions"></a>
The Regions where the SSE connect peers with the SSE provider. You must specify at least two Regions, and the SSE provider must be available in each Region.
Type: Array of strings
Array Members: Minimum number of 2 items. Maximum number of 30 items.
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`
Required: Yes

 ** [SseVendor](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-SseVendor"></a>
The SSE provider to connect to. You can't change the SSE provider after you create the SSE connect.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** [Tags](#API_CreateSseConnect_RequestSyntax) **   <a name="networkmanager-CreateSseConnect-request-Tags"></a>
The tags to apply to the SSE connect.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## Response Syntax
<a name="API_CreateSseConnect_ResponseSyntax"></a>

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
<a name="API_CreateSseConnect_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [SseConnect](#API_CreateSseConnect_ResponseSyntax) **   <a name="networkmanager-CreateSseConnect-response-SseConnect"></a>
Information about the SSE connect.
Type: [SseConnect](API_SseConnect.md) object

## Errors
<a name="API_CreateSseConnect_Errors"></a>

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

 ** ServiceQuotaExceededException **
A service limit was exceeded.
 ** LimitCode **
The limit code.
 ** Message **
The error message.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
 ** ServiceCode **
The service code.
HTTP Status Code: 402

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
<a name="API_CreateSseConnect_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/CreateSseConnect)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/CreateSseConnect)
