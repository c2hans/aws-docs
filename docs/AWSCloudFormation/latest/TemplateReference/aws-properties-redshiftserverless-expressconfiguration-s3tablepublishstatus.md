---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RedshiftServerless::ExpressConfiguration S3TablePublishStatus

Describes the state of publishing system tables to Amazon S3 Tables for Amazon Redshift Serverless with express configuration.

## Syntax
<a name="aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus-syntax.json"></a>

```json
{
  "[EnabledAll](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-enabledall)" : {{Boolean}},
  "[LastIngestionTimes](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-lastingestiontimes)" : {{{{{Key}}: {{Value}}, ...}}},
  "[S3TableNamespace](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tablenamespace)" : {{String}},
  "[S3Tables](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tables)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus-syntax.yaml"></a>

```yaml
  [EnabledAll](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-enabledall): {{Boolean}}
  [LastIngestionTimes](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-lastingestiontimes): {{
    {{Key}}: {{Value}}}}
  [S3TableNamespace](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tablenamespace): {{String}}
  [S3Tables](#cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tables): {{
    - String}}
```

## Properties
<a name="aws-properties-redshiftserverless-expressconfiguration-s3tablepublishstatus-properties"></a>

`EnabledAll`  <a name="cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-enabledall"></a>
`true` when every current and future system table is published, rather than an explicit list of tables.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LastIngestionTimes`  <a name="cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-lastingestiontimes"></a>
A map of system table name to the time that table last received data, as an ISO-8601 timestamp. A table that hasn't been ingested yet is absent from the map. Use it to judge data freshness.
*Required*: No
*Type*: Object of String
*Pattern*: `^.+$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3TableNamespace`  <a name="cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tablenamespace"></a>
The identifier of the namespace in the S3 table bucket that holds the published tables.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3Tables`  <a name="cfn-redshiftserverless-expressconfiguration-s3tablepublishstatus-s3tables"></a>
The system tables currently being published.
*Required*: No
*Type*: Array of String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
