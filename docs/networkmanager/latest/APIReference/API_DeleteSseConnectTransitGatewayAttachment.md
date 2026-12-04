---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_DeleteSseConnectTransitGatewayAttachment.html
---

# DeleteSseConnectTransitGatewayAttachment

Deletes an SSE connect transit gateway attachment. Before you delete the attachment, update the transit gateway route tables that direct traffic to it.

## Request Syntax
<a name="API_DeleteSseConnectTransitGatewayAttachment_RequestSyntax"></a>

```
DELETE /sse-connect-tgw-attachments/{{SseConnectTransitGatewayAttachmentId}}?dryRun={{DryRun}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteSseConnectTransitGatewayAttachment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [DryRun](#API_DeleteSseConnectTransitGatewayAttachment_RequestSyntax) **   <a name="networkmanager-DeleteSseConnectTransitGatewayAttachment-request-uri-DryRun"></a>
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`.

 ** [SseConnectTransitGatewayAttachmentId](#API_DeleteSseConnectTransitGatewayAttachment_RequestSyntax) **   <a name="networkmanager-DeleteSseConnectTransitGatewayAttachment-request-uri-SseConnectTransitGatewayAttachmentId"></a>
The ID of the SSE connect transit gateway attachment to delete.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-tgw-attach-[0-9a-f]{17}$`
Required: Yes

## Request Body
<a name="API_DeleteSseConnectTransitGatewayAttachment_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteSseConnectTransitGatewayAttachment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "SseConnectTransitGatewayAttachment": {
      "CreatedAt": number,
      "OwnerAccountId": "string",
      "SseConnectId": "string",
      "SseConnectTransitGatewayAttachmentArn": "string",
      "SseConnectTransitGatewayAttachmentId": "string",
      "State": "string",
      "StateReason": {
         "Code": "string",
         "Message": "string"
      },
      "Tags": [
         {
            "Key": "string",
            "Value": "string"
         }
      ],
      "TransitGatewayArn": "string",
      "TransitGatewayAttachmentId": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_DeleteSseConnectTransitGatewayAttachment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [SseConnectTransitGatewayAttachment](#API_DeleteSseConnectTransitGatewayAttachment_ResponseSyntax) **   <a name="networkmanager-DeleteSseConnectTransitGatewayAttachment-response-SseConnectTransitGatewayAttachment"></a>
Information about the SSE connect transit gateway attachment.
Type: [SseConnectTransitGatewayAttachment](API_SseConnectTransitGatewayAttachment.md) object

## Errors
<a name="API_DeleteSseConnectTransitGatewayAttachment_Errors"></a>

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
<a name="API_DeleteSseConnectTransitGatewayAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/DeleteSseConnectTransitGatewayAttachment)
