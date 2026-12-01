---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::Gateway ResponseStreamingConfiguration

Specifies the settings that the gateway uses to send a streamed target response to the interceptor in batches.

## Syntax
<a name="aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration-syntax.json"></a>

```json
{
  "[MaxEventsPerInvocation](#cfn-bedrockagentcore-gateway-responsestreamingconfiguration-maxeventsperinvocation)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration-syntax.yaml"></a>

```yaml
  [MaxEventsPerInvocation](#cfn-bedrockagentcore-gateway-responsestreamingconfiguration-maxeventsperinvocation): {{Integer}}
```

## Properties
<a name="aws-properties-bedrockagentcore-gateway-responsestreamingconfiguration-properties"></a>

`MaxEventsPerInvocation`  <a name="cfn-bedrockagentcore-gateway-responsestreamingconfiguration-maxeventsperinvocation"></a>
Specifies the maximum number of response events that the gateway sends to the interceptor in one invocation. The interceptor's output for the first batch determines the status code and headers of the response. The gateway ignores the status code and headers that the interceptor returns for later batches.
*Required*: No
*Type*: Integer
*Minimum*: `1`
*Maximum*: `8192`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
