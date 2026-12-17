---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-kinesisfirehose-deliverystream-snowflakevpcconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::KinesisFirehose::DeliveryStream SnowflakeVpcConfiguration

**Important**
End of support notice: Snowflake as a destination in Amazon Data Firehose (Firehose) will no longer be available to new customers starting January 14, 2027. Existing customers can continue to use Snowflake as a destination in Firehose until December 15, 2027. After December 15, 2027, customers will no longer be able to use Snowflake as a destination in Firehose. For more information and guidance on alternatives, see [Amazon Data Firehose Snowflake as a destination end of support](https://docs.aws.amazon.com/firehose/latest/dev/firehose-snowflake-end-of-support.html).

Configure a Snowflake VPC

## Syntax
<a name="aws-properties-kinesisfirehose-deliverystream-snowflakevpcconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-kinesisfirehose-deliverystream-snowflakevpcconfiguration-syntax.json"></a>

```json
{
  "[PrivateLinkVpceId](#cfn-kinesisfirehose-deliverystream-snowflakevpcconfiguration-privatelinkvpceid)" : {{String}}
}
```

### YAML
<a name="aws-properties-kinesisfirehose-deliverystream-snowflakevpcconfiguration-syntax.yaml"></a>

```yaml
  [PrivateLinkVpceId](#cfn-kinesisfirehose-deliverystream-snowflakevpcconfiguration-privatelinkvpceid): {{String}}
```

## Properties
<a name="aws-properties-kinesisfirehose-deliverystream-snowflakevpcconfiguration-properties"></a>

`PrivateLinkVpceId`  <a name="cfn-kinesisfirehose-deliverystream-snowflakevpcconfiguration-privatelinkvpceid"></a>
The VPCE ID for Firehose to privately connect with Snowflake. The ID format is com.amazonaws.vpce.[region].vpce-svc-<[id]>. For more information, see [Amazon PrivateLink & Snowflake](https://docs.snowflake.com/en/user-guide/admin-security-privatelink)
*Required*: Yes
*Type*: String
*Pattern*: `([a-zA-Z0-9\-\_]+\.){2,3}vpce\.[a-zA-Z0-9\-]*\.vpce-svc\-[a-zA-Z0-9\-]{17}$`
*Minimum*: `47`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
