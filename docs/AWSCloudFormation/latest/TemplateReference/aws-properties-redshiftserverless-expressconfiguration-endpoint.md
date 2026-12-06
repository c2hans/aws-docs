---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-redshiftserverless-expressconfiguration-endpoint.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RedshiftServerless::ExpressConfiguration Endpoint

The service-managed regional endpoint that you run queries against, in the form `express-default.express.region.redshift-serverless.amazonaws.com`. The port is always `5439`.

## Syntax
<a name="aws-properties-redshiftserverless-expressconfiguration-endpoint-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-redshiftserverless-expressconfiguration-endpoint-syntax.json"></a>

```json
{
  "[Address](#cfn-redshiftserverless-expressconfiguration-endpoint-address)" : {{String}},
  "[Port](#cfn-redshiftserverless-expressconfiguration-endpoint-port)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-redshiftserverless-expressconfiguration-endpoint-syntax.yaml"></a>

```yaml
  [Address](#cfn-redshiftserverless-expressconfiguration-endpoint-address): {{String}}
  [Port](#cfn-redshiftserverless-expressconfiguration-endpoint-port): {{Integer}}
```

## Properties
<a name="aws-properties-redshiftserverless-expressconfiguration-endpoint-properties"></a>

`Address`  <a name="cfn-redshiftserverless-expressconfiguration-endpoint-address"></a>
The DNS address of the endpoint.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Port`  <a name="cfn-redshiftserverless-expressconfiguration-endpoint-port"></a>
The port that the regional endpoint listens on. The value is always `5439`.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
