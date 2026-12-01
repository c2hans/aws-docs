---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CreatePaymentIntent.html
---

# CreatePaymentIntent

Amazon Bedrock AgentCore Payments (AgentCore Payments) lets you create and manage payment intents, which represent a buyer's intention to pay a merchant. `CreatePaymentIntent` creates a payment intent that records the checkout details, such as the line items, the total amount, and the return URL, and the payment connector that processes the payment.

Before the payment can proceed, the buyer approves the payment intent through the URL that `CreateBuyerApprovalUrl` returns.

## Request Syntax
<a name="API_CreatePaymentIntent_RequestSyntax"></a>

```
POST /payments/createPaymentIntent HTTP/1.1
X-Amzn-Bedrock-AgentCore-Payments-User-Id: {{userId}}
X-Amzn-Bedrock-AgentCore-Payments-Agent-Name: {{agentName}}
Content-type: application/json

{
   "captureStrategy": "{{string}}",
   "checkoutDetails": {
      "amountBreakdown": {
         "discount": {
            "currency": "{{string}}",
            "value": "{{string}}"
         },
         "shipping": {
            "currency": "{{string}}",
            "value": "{{string}}"
         },
         "tax": {
            "currency": "{{string}}",
            "value": "{{string}}"
         }
      },
      "amountMode": "{{string}}",
      "lineItems": [
         {
            "amount": {
               "currency": "{{string}}",
               "value": "{{string}}"
            },
            "quantity": {{number}},
            "sku": "{{string}}"
         }
      ],
      "merchant": {
         "name": "{{string}}",
         "website": "{{string}}"
      },
      "referenceId": "{{string}}",
      "returnUrl": "{{string}}",
      "totalAmount": {
         "currency": "{{string}}",
         "value": "{{string}}"
      }
   },
   "clientToken": "{{string}}",
   "paymentConnectorId": "{{string}}",
   "paymentManagerArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreatePaymentIntent_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentName](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-agentName"></a>
The agent name associated with this request, used for observability.
Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [userId](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-userId"></a>
The user ID associated with this payment intent.
Length Constraints: Minimum length of 0. Maximum length of 120.

## Request Body
<a name="API_CreatePaymentIntent_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [captureStrategy](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-captureStrategy"></a>
When the funds are captured. Valid values:
+  `INSTANT` - Captures the funds when the payment intent is authorized.
+  `FUTURE` - Holds the funds when the payment intent is authorized, so that you can capture them later with `CapturePaymentIntent`.
+  `SETUP` - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later `CapturePaymentIntent` calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the `UPTO` amount mode. Supported for Stripe payment connectors only.
Type: String
Valid Values: `INSTANT | FUTURE | SETUP`
Required: Yes

 ** [checkoutDetails](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-checkoutDetails"></a>
The checkout details for this payment intent, including the line items and the total amount.
Type: [PaymentIntentCheckoutDetails](API_PaymentIntentCheckoutDetails.md) object
Required: Yes

 ** [clientToken](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-clientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 33. Maximum length of 256.
Pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}`
Required: No

 ** [paymentConnectorId](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-paymentConnectorId"></a>
The ID of the payment connector that processes this payment intent.
Type: String
Length Constraints: Minimum length of 12. Maximum length of 211.
Pattern: `([0-9a-z_][-]?){1,100}-[0-9a-z]{10}`
Required: Yes

 ** [paymentManagerArn](#API_CreatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-request-paymentManagerArn"></a>
The ARN of the payment manager that owns this payment intent.
Type: String
Length Constraints: Minimum length of 66. Maximum length of 2048.
Pattern: `arn:(aws|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}`
Required: Yes

## Response Syntax
<a name="API_CreatePaymentIntent_ResponseSyntax"></a>

```
HTTP/1.1 201
Content-type: application/json

{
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
<a name="API_CreatePaymentIntent_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [paymentIntent](#API_CreatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-CreatePaymentIntent-response-paymentIntent"></a>
The payment intent that you created.
Type: [PaymentIntent](API_PaymentIntent.md) object

## Errors
<a name="API_CreatePaymentIntent_Errors"></a>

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

 ** ServiceQuotaExceededException **
The exception that occurs when the request would cause a service quota to be exceeded. Review your service quotas and either reduce your request rate or request a quota increase.
HTTP Status Code: 402

 ** ThrottlingException **
The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.
HTTP Status Code: 429

 ** ValidationException **
The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.
HTTP Status Code: 400

## See Also
<a name="API_CreatePaymentIntent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/CreatePaymentIntent)
