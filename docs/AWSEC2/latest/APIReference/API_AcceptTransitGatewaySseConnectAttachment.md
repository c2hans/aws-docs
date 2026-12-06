---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AcceptTransitGatewaySseConnectAttachment.html
---

# AcceptTransitGatewaySseConnectAttachment

Accepts an SSE Connect attachment to a transit gateway. To use this operation, you must have ownership of the transit gateway and must have shared it with the SSE Connect owner using AWS Resource Access Manager (AWS RAM).

The attachment must be in the `pendingAcceptance` state. To reject the attachment, use [RejectTransitGatewaySseConnectAttachment](API_RejectTransitGatewaySseConnectAttachment.md).

## Request Parameters
<a name="API_AcceptTransitGatewaySseConnectAttachment_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **TransitGatewayAttachmentId**
The ID of the SSE Connect attachment to accept.
Type: String
Required: Yes

## Response Elements
<a name="API_AcceptTransitGatewaySseConnectAttachment_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **transitGatewayAttachment**
The SSE Connect attachment that you accepted, including its state.
Type: [TransitGatewayAttachment](API_TransitGatewayAttachment.md) object

## Errors
<a name="API_AcceptTransitGatewaySseConnectAttachment_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## See Also
<a name="API_AcceptTransitGatewaySseConnectAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/AcceptTransitGatewaySseConnectAttachment)
