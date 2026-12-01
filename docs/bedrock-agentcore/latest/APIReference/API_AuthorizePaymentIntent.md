---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_AuthorizePaymentIntent.html
---

# AuthorizePaymentIntent

Authorizes a payment intent with its payment connector. For the `FUTURE` capture strategy, the funds are held and the payment intent moves to `AUTHORIZED`. For the `INSTANT` capture strategy, the funds are captured and the payment intent moves to `CAPTURED`.

For Stripe, this operation verifies the authorization that the buyer confirmed in the browser. For PayPal and Amazon Pay, this operation creates the authorization with the payment provider.

## Request Syntax
<a name="API_AuthorizePaymentIntent_RequestSyntax"></a>

```
POST /payments/authorizePaymentIntent HTTP/1.1
X-Amzn-Bedrock-AgentCore-Payments-User-Id: {{userId}}
X-Amzn-Bedrock-AgentCore-Payments-Agent-Name: {{agentName}}
Content-type: application/json

{
   "clientToken": "{{string}}",
   "partnerCallbackResult": "{{string}}",
   "paymentIntentId": "{{string}}",
   "paymentManagerArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_AuthorizePaymentIntent_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentName](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-agentName"></a>
The agent name associated with this request, used for observability.
Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [userId](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-userId"></a>
The user ID associated with this payment intent.
Length Constraints: Minimum length of 0. Maximum length of 120.

## Request Body
<a name="API_AuthorizePaymentIntent_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-clientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 33. Maximum length of 256.
Pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}`
Required: No

 ** [partnerCallbackResult](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-partnerCallbackResult"></a>
The result that the payment provider returns after the buyer completes the provider's checkout. The content depends on the payment provider:
+ Amazon Pay - Required. The Amazon Pay checkout session ID.
+ PayPal - Not required.
+ Stripe - Not required. The buyer confirms the payment in the browser.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: No

 ** [paymentIntentId](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-paymentIntentId"></a>
The ID of the payment intent to authorize. The payment intent must be in the `INITIATED` status.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `payment-intent-[0-9a-zA-Z-]{15}`
Required: Yes

 ** [paymentManagerArn](#API_AuthorizePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-request-paymentManagerArn"></a>
The ARN of the payment manager that owns this payment intent.
Type: String
Length Constraints: Minimum length of 66. Maximum length of 2048.
Pattern: `arn:(aws|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}`
Required: Yes

## Response Syntax
<a name="API_AuthorizePaymentIntent_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "capture": {
      "captureAmount": {
         "currency": "string",
         "value": "string"
      },
      "captureId": "string",
      "createdAt": "string",
      "partnerCaptureReference": "string",
      "status": "string",
      "updatedAt": "string"
   },
   "paymentIntent": {
      "authorizedAmount": {
         "currency": "string",
         "value": "string"
      },
      "buyerApprovalStatus": "string",
      "capturedAmount": {
         "currency": "string",
         "value": "string"
      },
      "captures": [
         {
            "captureAmount": {
               "currency": "string",
               "value": "string"
            },
            "captureId": "string",
            "createdAt": "string",
            "partnerCaptureReference": "string",
            "status": "string",
            "updatedAt": "string"
         }
      ],
      "captureStrategy": "string",
      "checkoutDetails": {
         "amountBreakdown": {
            "discount": {
               "currency": "string",
               "value": "string"
            },
            "shipping": {
               "currency": "string",
               "value": "string"
            },
            "tax": {
               "currency": "string",
               "value": "string"
            }
         },
         "amountMode": "string",
         "lineItems": [
            {
               "amount": {
                  "currency": "string",
                  "value": "string"
               },
               "quantity": number,
               "sku": "string"
            }
         ],
         "merchant": {
            "name": "string",
            "website": "string"
         },
         "referenceId": "string",
         "returnUrl": "string",
         "totalAmount": {
            "currency": "string",
            "value": "string"
         }
      },
      "createdAt": "string",
      "partnerAuthorizationReference": "string",
      "partnerIntentReference": "string",
      "paymentConnectorId": "string",
      "paymentIntentId": "string",
      "paymentManagerArn": "string",
      "status": "string",
      "updatedAt": "string",
      "version": number
   }
}
```

## Response Elements
<a name="API_AuthorizePaymentIntent_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [capture](#API_AuthorizePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-response-capture"></a>
The capture created at authorization, for the `INSTANT` capture strategy.
Type: [Capture](API_Capture.md) object

 ** [paymentIntent](#API_AuthorizePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-AuthorizePaymentIntent-response-paymentIntent"></a>
The updated payment intent. Its status is `AUTHORIZED` for the `FUTURE` capture strategy and `CAPTURED` for the `INSTANT` capture strategy. Its `partnerAuthorizationReference` contains the payment provider's authorization reference.
For the `INSTANT` capture strategy, if the payment provider accepted the capture but hasn't settled it (capture status `CAPTURE_PENDING`), the payment intent stays `INITIATED`. Call `AuthorizePaymentIntent` again to refresh it.
Type: [PaymentIntent](API_PaymentIntent.md) object

## Errors
<a name="API_AuthorizePaymentIntent_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.
HTTP Status Code: 403

 ** ConflictException **
The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.
HTTP Status Code: 409

 ** InternalServerException **
The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.
HTTP Status Code: 404

 ** ThrottlingException **
The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.
HTTP Status Code: 429

 ** ValidationException **
The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.
HTTP Status Code: 400

## See Also
<a name="API_AuthorizePaymentIntent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/AuthorizePaymentIntent)
