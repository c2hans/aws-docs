---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RedshiftServerless::ExpressConfiguration LoggingConfiguration

Specifies a change to the logging configuration of Amazon Redshift Serverless with express configuration. `logDestinationType` selects the destination. When it is `s3table`, the S3 Tables members apply. Omit `logExports` in this case. When it is `cloudwatch` or omitted, `logExports` is required. Omit the S3 Tables members in this case.

## Syntax
<a name="aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration-syntax.json"></a>

```json
{
  "[LogDestinationType](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logdestinationtype)" : {{String}},
  "[LogExports](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logexports)" : {{[ String, ... ]}},
  "[S3TableAction](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tableaction)" : {{String}},
  "[S3TableGranularity](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablegranularity)" : {{String}},
  "[S3TableKmsKeyId](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablekmskeyid)" : {{String}},
  "[S3TableNames](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablenames)" : {{[ String, ... ]}},
  "[S3TablePublishStatus](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablepublishstatus)" : {{S3TablePublishStatus}}
}
```

### YAML
<a name="aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration-syntax.yaml"></a>

```yaml
  [LogDestinationType](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logdestinationtype): {{String}}
  [LogExports](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logexports): {{
    - String}}
  [S3TableAction](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tableaction): {{String}}
  [S3TableGranularity](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablegranularity): {{String}}
  [S3TableKmsKeyId](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablekmskeyid): {{String}}
  [S3TableNames](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablenames): {{
    - String}}
  [S3TablePublishStatus](#cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablepublishstatus): {{
    S3TablePublishStatus}}
```

## Properties
<a name="aws-properties-redshiftserverless-expressconfiguration-loggingconfiguration-properties"></a>

`LogDestinationType`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logdestinationtype"></a>
The destination for the log data. Valid values:
+ `cloudwatch` - Exports audit logs to Amazon CloudWatch. This is the default.
+ `s3table` - Publishes system tables to Amazon S3 Tables.
*Required*: No
*Type*: String
*Allowed values*: `s3table | cloudwatch`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LogExports`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-logexports"></a>
The types of logs to export to Amazon CloudWatch. Available export types are `userlog`, `connectionlog`, and `useractivitylog`. Specify an empty list to stop exporting logs. Required when `logDestinationType` is `cloudwatch` or omitted. Can't be specified when `logDestinationType` is `s3table`.
*Required*: No
*Type*: Array of String
*Allowed values*: `useractivitylog | userlog | connectionlog`
*Maximum*: `16`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TableAction`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tableaction"></a>
Whether to enable or disable publishing system tables to Amazon S3 Tables. Valid values are `Enable` and `Disable`, and they are case-sensitive. When omitted, defaults to `Enable`. Valid only when `logDestinationType` is `s3table`.
*Required*: No
*Type*: String
*Allowed values*: `Enable | Disable`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TableGranularity`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablegranularity"></a>
The scope of the Amazon S3 Tables destination. Valid only when `logDestinationType` is `s3table`. Valid values are case-sensitive:
+ `workgroup` - Scopes the published tables to Amazon Redshift Serverless with express configuration. This is the default.
+ `account` - Scopes the published tables to the AWS account.
*Required*: No
*Type*: String
*Allowed values*: `workgroup | account`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TableKmsKeyId`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablekmskeyid"></a>
The identifier of the AWS Key Management Service key used to encrypt the published Amazon S3 Tables data. When omitted, the data is encrypted with SSE-S3 (Amazon S3 managed keys). Valid only when `logDestinationType` is `s3table`.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TableNames`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablenames"></a>
The system tables to publish (on enable) or to stop publishing (on disable). Each value is either a system table view name that begins with `sys_` or the keyword `all`, in lowercase. Omitting this field, passing an empty list, or including `all` each select every current and future system table. Each name must be 1–128 characters, and the list can contain up to 256 names. Valid only when `logDestinationType` is `s3table`.
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `128 | 256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TablePublishStatus`  <a name="cfn-redshiftserverless-expressconfiguration-loggingconfiguration-s3tablepublishstatus"></a>
The current status of publishing system tables to Amazon S3 Tables. This field is present only when publishing to S3 Tables is configured.
*Required*: No
*Type*: [S3TablePublishStatus](aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
