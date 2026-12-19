---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-mergerouterinputprotocolconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput MergeRouterInputProtocolConfiguration

Protocol configuration settings for merge router inputs.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-syntax.json"></a>

```json
{
  "[Rist](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rist)" : {{RistRouterInputConfiguration}},
  "[Rtp](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rtp)" : {{RtpRouterInputConfiguration}},
  "[SrtCaller](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtcaller)" : {{SrtCallerRouterInputConfiguration}},
  "[SrtListener](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtlistener)" : {{SrtListenerRouterInputConfiguration}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-syntax.yaml"></a>

```yaml
  [Rist](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rist): {{
    RistRouterInputConfiguration}}
  [Rtp](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rtp): {{
    RtpRouterInputConfiguration}}
  [SrtCaller](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtcaller): {{
    SrtCallerRouterInputConfiguration}}
  [SrtListener](#cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtlistener): {{
    SrtListenerRouterInputConfiguration}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-properties"></a>

`Rist`  <a name="cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rist"></a>
The configuration settings for a router input using the RIST (Reliable Internet Stream Transport) protocol, including the port and recovery latency.
*Required*: No
*Type*: [RistRouterInputConfiguration](aws-properties-mediaconnect-routerinput-ristrouterinputconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Rtp`  <a name="cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-rtp"></a>
The configuration settings for a Router Input using the RTP (Real-Time Transport Protocol) protocol, including the port and forward error correction state.
*Required*: No
*Type*: [RtpRouterInputConfiguration](aws-properties-mediaconnect-routerinput-rtprouterinputconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SrtCaller`  <a name="cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtcaller"></a>
The configuration settings for a router input using the SRT (Secure Reliable Transport) protocol in caller mode, including the source address and port, minimum latency, stream ID, and decryption key configuration.
*Required*: No
*Type*: [SrtCallerRouterInputConfiguration](aws-properties-mediaconnect-routerinput-srtcallerrouterinputconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SrtListener`  <a name="cfn-mediaconnect-routerinput-mergerouterinputprotocolconfiguration-srtlistener"></a>
The configuration settings for a router input using the SRT (Secure Reliable Transport) protocol in listener mode, including the port, minimum latency, and decryption key configuration.
*Required*: No
*Type*: [SrtListenerRouterInputConfiguration](aws-properties-mediaconnect-routerinput-srtlistenerrouterinputconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
