---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_InitiatePaymentIntent.html
---

# InitiatePaymentIntent

Initiates a payment intent with its payment connector after the buyer approves it. This operation creates a payment session with the payment provider, and it succeeds only after buyer approval is confirmed for the current version of the payment intent. The payment connector is the one that you specified when you created the payment intent.

## Request Syntax
<a name="API_InitiatePaymentIntent_RequestSyntax"></a>

```
POST /payments/initiatePaymentIntent HTTP/1.1
X-Amzn-Bedrock-AgentCore-Payments-User-Id: {{userId}}
X-Amzn-Bedrock-AgentCore-Payments-Agent-Name: {{agentName}}
Content-type: application/json

{
   "clientToken": "{{string}}",
   "paymentIntentId": "{{string}}",
   "paymentManagerArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_InitiatePaymentIntent_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentName](#API_InitiatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-request-agentName"></a>
The agent name associated with this request, used for observability.
Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [userId](#API_InitiatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-request-userId"></a>
The user ID associated with this payment intent.
Length Constraints: Minimum length of 0. Maximum length of 120.

## Request Body
<a name="API_InitiatePaymentIntent_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_InitiatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-request-clientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 33. Maximum length of 256.
Pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}`
Required: No

 ** [paymentIntentId](#API_InitiatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-request-paymentIntentId"></a>
The ID of the payment intent to initiate.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `payment-intent-[0-9a-zA-Z-]{15}`
Required: Yes

 ** [paymentManagerArn](#API_InitiatePaymentIntent_RequestSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-request-paymentManagerArn"></a>
The ARN of the payment manager that owns this payment intent.
Type: String
Length Constraints: Minimum length of 66. Maximum length of 2048.
Pattern: `arn:(aws|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}`
Required: Yes

## Response Syntax
<a name="API_InitiatePaymentIntent_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "partnerIntentData": JSON value,
   "partnerIntentReference": "string",
   "paymentConnectorId": "string",
   "paymentIntentId": "string",
   "paymentManagerArn": "string"
}
```

## Response Elements
<a name="API_InitiatePaymentIntent_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [partnerIntentData](#API_InitiatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-response-partnerIntentData"></a>
The data that your checkout page needs to show the payment provider's payment experience.
For the `SETUP` capture strategy, this contains the URL of the Stripe-hosted Checkout Session where the buyer saves a payment method without being charged. `InitiatePaymentIntent` creates this Checkout Session; `CreatePaymentIntent` doesn't.
Type: JSON value

 ** [partnerIntentReference](#API_InitiatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-response-partnerIntentReference"></a>
The payment provider's reference for the payment session, which your checkout page uses to show the provider's payment experience.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [paymentConnectorId](#API_InitiatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-response-paymentConnectorId"></a>
The ID of the payment connector that the payment intent was initiated with.
Type: String
Length Constraints: Minimum length of 12. Maximum length of 211.
Pattern: `([0-9a-z_][-]?){1,100}-[0-9a-z]{10}`

 ** [paymentIntentId](#API_InitiatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-response-paymentIntentId"></a>
The ID of the payment intent that was initiated.
Type: String
Length Constraints: Fixed length of 30.
Pattern: `payment-intent-[0-9a-zA-Z-]{15}`

 ** [paymentManagerArn](#API_InitiatePaymentIntent_ResponseSyntax) **   <a name="BedrockAgentCore-InitiatePaymentIntent-response-paymentManagerArn"></a>
The ARN of the payment manager.
Type: String
Length Constraints: Minimum length of 66. Maximum length of 2048.
Pattern: `arn:(aws|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}`

## Errors
<a name="API_InitiatePaymentIntent_Errors"></a>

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
<a name="API_InitiatePaymentIntent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/InitiatePaymentIntent)
