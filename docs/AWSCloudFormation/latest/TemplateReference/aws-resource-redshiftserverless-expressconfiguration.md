---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-redshiftserverless-expressconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RedshiftServerless::ExpressConfiguration

The configuration of Amazon Redshift Serverless with express configuration. The first creation of this resource in an account and AWS Region activates Amazon Redshift Serverless with express configuration in that Region, and requires the `iam:CreateServiceLinkedRole` permission if the account doesn't already have the Amazon Redshift service-linked role. Removing this resource from a stack, or deleting the stack, resets the express configuration to its default settings.

**Note**
The following capabilities of Amazon Redshift Serverless with express configuration are currently not managed by CloudFormation. Use the operations in the [Amazon Redshift Serverless API Reference](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/Welcome.html), or the equivalent AWS CLI commands:
To give an IAM role or IAM user in the same AWS account an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration, use the `CreateRoleAssociation`, `DeleteRoleAssociation`, and `ListRoleAssociations` operations. Only the default endpoint, `express-default`, is supported.
To tag this resource, use the `TagResource`, `UntagResource`, and `ListTagsForResource` operations.

## Syntax
<a name="aws-resource-redshiftserverless-expressconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-redshiftserverless-expressconfiguration-syntax.json"></a>

```json
{
  "Type" : "AWS::RedshiftServerless::ExpressConfiguration",
  "Properties" : {
      "[ConfigParameters](#cfn-redshiftserverless-expressconfiguration-configparameters)" : {{[ ConfigParameter, ... ]}},
      "[LoggingConfiguration](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration)" : {{LoggingConfiguration}},
      "[MaxCapacity](#cfn-redshiftserverless-expressconfiguration-maxcapacity)" : {{Integer}}
    }
}
```

### YAML
<a name="aws-resource-redshiftserverless-expressconfiguration-syntax.yaml"></a>

```yaml
Type: AWS::RedshiftServerless::ExpressConfiguration
Properties:
  [ConfigParameters](#cfn-redshiftserverless-expressconfiguration-configparameters): {{
    - ConfigParameter}}
  [LoggingConfiguration](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration): {{
    LoggingConfiguration}}
  [MaxCapacity](#cfn-redshiftserverless-expressconfiguration-maxcapacity): {{Integer}}
```

## Properties
<a name="aws-resource-redshiftserverless-expressconfiguration-properties"></a>

`ConfigParameters`  <a name="cfn-redshiftserverless-expressconfiguration-configparameters"></a>
An array of parameters to set for advanced control over a database. The update merges with the current parameters: a parameter that you leave out of the request keeps its current value. You can set the following parameters:
+ `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, and `use_fips_ssl`.
+ Query monitoring rules. To remove a rule, set its value to `-1`. Setting `max_query_execution_time` to `-1` also removes its default limit. The rules and their valid ranges are as follows:
  + `max_io_skew` – 0–99
  + `max_join_row_count` – 0–999,999,999,999,999
  + `max_nested_loop_join_row_count` – 0–999,999,999,999,999
  + `max_query_blocks_read` – 0–1,048,575 (1 MB blocks)
  + `max_query_execution_time` – 0–86,399 seconds (default `14400`)
  + `max_query_queue_time` – 0–86,399 seconds
  + `max_query_temp_blocks_to_disk` – 0–319,815,679 (1 MB blocks)
  + `max_return_row_count` – 0–999,999,999,999,999
  + `max_scan_row_count` – 0–999,999,999,999,999
The following parameters, which Amazon Redshift Serverless supports, aren't supported on the express configuration: `wlm_json_configuration`, `require_ssl`, `max_query_cpu_time`, `max_query_cpu_usage_percent`, and `max_cpu_skew`. TLS is always required.
*Required*: No
*Type*: Array of [ConfigParameter](aws-properties-redshiftserverless-expressconfiguration-configparameter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LoggingConfiguration`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration"></a>
The logging configuration to update: either the audit logs exported to Amazon CloudWatch, or publishing system tables to Amazon S3 Tables. You can change only one of the two in a single request.
*Required*: No
*Type*: [LoggingConfiguration](aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MaxCapacity`  <a name="cfn-redshiftserverless-expressconfiguration-maxcapacity"></a>
The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). Valid values are 64–1024, in multiples of 8. To remove a previously set maximum capacity, specify `-1`. Without a maximum capacity, capacity scales up to 512 RPUs.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-redshiftserverless-expressconfiguration-return-values"></a>

### Ref
<a name="aws-resource-redshiftserverless-expressconfiguration-return-values-ref"></a>

When the logical ID of this resource is provided to the Ref intrinsic function, Ref returns the WorkgroupName, such as `express-default`. For more information about using the Ref function, see [Ref](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-redshiftserverless-expressconfiguration-return-values-fn--getatt"></a>

GetAtt returns a value for a specified attribute of this type. For more information, see [Fn::GetAtt](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-getatt.html). The following are the available attributes and sample return values.

####
<a name="aws-resource-redshiftserverless-expressconfiguration-return-values-fn--getatt-fn--getatt"></a>

`DbName`  <a name="DbName-fn::getatt"></a>
The name of the database. The value is always `dev`.

`WorkgroupArn`  <a name="WorkgroupArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the default endpoint, in the form `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`.

`WorkgroupName`  <a name="WorkgroupName-fn::getatt"></a>
The name of the default endpoint. The value is always `express-default`.

## Examples
<a name="aws-resource-redshiftserverless-expressconfiguration--examples"></a>

### Example - Amazon Redshift Serverless with express configuration and CloudWatch logging
<a name="aws-resource-redshiftserverless-expressconfiguration--examples--Example_-_Amazon_Redshift_Serverless_with_express_configuration_and_CloudWatch_logging"></a>

The following example sets a maximum capacity, configures database parameters, and exports audit logs to Amazon CloudWatch for Amazon Redshift Serverless with express configuration.

#### JSON
<a name="aws-resource-redshiftserverless-expressconfiguration--examples--Example_-_Amazon_Redshift_Serverless_with_express_configuration_and_CloudWatch_logging--json"></a>

```json
{
  "myExpressConfiguration": {
    "Type": "AWS::RedshiftServerless::ExpressConfiguration",
    "Properties": {
      "MaxCapacity": 128,
      "ConfigParameters": [
        { "ParameterKey": "enable_user_activity_logging", "ParameterValue": "true" },
        { "ParameterKey": "max_query_execution_time", "ParameterValue": "7200" }
      ],
      "LoggingConfiguration": {
        "LogDestinationType": "cloudwatch",
        "LogExports": [ "userlog", "connectionlog", "useractivitylog" ]
      }
    }
  }
}
```

#### YAML
<a name="aws-resource-redshiftserverless-expressconfiguration--examples--Example_-_Amazon_Redshift_Serverless_with_express_configuration_and_CloudWatch_logging--yaml"></a>

```yaml
myExpressConfiguration:
  Type: "AWS::RedshiftServerless::ExpressConfiguration"
  Properties:
    MaxCapacity: 128
    ConfigParameters:
      - ParameterKey: "enable_user_activity_logging"
        ParameterValue: "true"
      - ParameterKey: "max_query_execution_time"
        ParameterValue: "7200"
    LoggingConfiguration:
      LogDestinationType: "cloudwatch"
      LogExports:
        - "userlog"
        - "connectionlog"
        - "useractivitylog"
```
