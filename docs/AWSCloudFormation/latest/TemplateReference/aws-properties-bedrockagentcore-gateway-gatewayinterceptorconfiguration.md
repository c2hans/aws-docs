---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-gateway-gatewayinterceptorconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::Gateway GatewayInterceptorConfiguration

The configuration for an interceptor on a gateway. This structure defines settings for an interceptor that will be invoked during the invocation of the gateway.

## Syntax
<a name="aws-properties-bedrockagentcore-gateway-gatewayinterceptorconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-gateway-gatewayinterceptorconfiguration-syntax.json"></a>

```json
{
  "[InputConfiguration](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-inputconfiguration)" : {{InterceptorInputConfiguration}},
  "[InterceptionPoints](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptionpoints)" : {{[ String, ... ]}},
  "[Interceptor](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptor)" : {{InterceptorConfiguration}},
  "[ResponseInterceptionMode](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responseinterceptionmode)" : {{String}},
  "[ResponseStreamingConfiguration](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responsestreamingconfiguration)" : {{ResponseStreamingConfiguration}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-gateway-gatewayinterceptorconfiguration-syntax.yaml"></a>

```yaml
  [InputConfiguration](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-inputconfiguration): {{
    InterceptorInputConfiguration}}
  [InterceptionPoints](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptionpoints): {{
    - String}}
  [Interceptor](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptor): {{
    InterceptorConfiguration}}
  [ResponseInterceptionMode](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responseinterceptionmode): {{String}}
  [ResponseStreamingConfiguration](#cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responsestreamingconfiguration): {{
    ResponseStreamingConfiguration}}
```

## Properties
<a name="aws-properties-bedrockagentcore-gateway-gatewayinterceptorconfiguration-properties"></a>

`InputConfiguration`  <a name="cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-inputconfiguration"></a>
The configuration for the input of the interceptor. This field specifies how the input to the interceptor is constructed
*Required*: No
*Type*: [InterceptorInputConfiguration](aws-properties-bedrockagentcore-gateway-interceptorinputconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`InterceptionPoints`  <a name="cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptionpoints"></a>
The supported points of interception. This field specifies which points during the gateway invocation to invoke the interceptor
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `2`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Interceptor`  <a name="cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-interceptor"></a>
The infrastructure settings of an interceptor configuration. This structure defines how the interceptor can be invoked.
*Required*: Yes
*Type*: [InterceptorConfiguration](aws-properties-bedrockagentcore-gateway-interceptorconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResponseInterceptionMode`  <a name="cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responseinterceptionmode"></a>
Specifies how the interceptor processes streamed target responses. You can set this field only on an interceptor that includes the `RESPONSE` interception point. Valid values include:
+ `BUFFERED` - The gateway collects the complete target response and then invokes the interceptor once. This is the default.
+ `STREAM` - The gateway sends a streamed target response to the interceptor in batches of events and returns each processed batch to the client as soon as it's ready. Non-streamed responses still use `BUFFERED` processing. If you specify `STREAM`, you must also specify `responseStreamingConfiguration`, and the input configuration can't exclude the response body.
*Required*: No
*Type*: String
*Allowed values*: `BUFFERED | STREAM`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResponseStreamingConfiguration`  <a name="cfn-bedrockagentcore-gateway-gatewayinterceptorconfiguration-responsestreamingconfiguration"></a>
Specifies the batching settings for a streamed response. Specify this field only when `responseInterceptionMode` is `STREAM`. You must specify it for `STREAM`.
*Required*: No
*Type*: [ResponseStreamingConfiguration](aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
