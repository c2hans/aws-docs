---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-redshiftserverless-expressconfiguration-configparameter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RedshiftServerless::ExpressConfiguration ConfigParameter

A parameter to set for Amazon Redshift Serverless with express configuration.

## Syntax
<a name="aws-properties-redshiftserverless-expressconfiguration-configparameter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-redshiftserverless-expressconfiguration-configparameter-syntax.json"></a>

```json
{
  "[ParameterKey](#cfn-redshiftserverless-expressconfiguration-configparameter-parameterkey)" : {{String}},
  "[ParameterValue](#cfn-redshiftserverless-expressconfiguration-configparameter-parametervalue)" : {{String}}
}
```

### YAML
<a name="aws-properties-redshiftserverless-expressconfiguration-configparameter-syntax.yaml"></a>

```yaml
  [ParameterKey](#cfn-redshiftserverless-expressconfiguration-configparameter-parameterkey): {{String}}
  [ParameterValue](#cfn-redshiftserverless-expressconfiguration-configparameter-parametervalue): {{String}}
```

## Properties
<a name="aws-properties-redshiftserverless-expressconfiguration-configparameter-properties"></a>

`ParameterKey`  <a name="cfn-redshiftserverless-expressconfiguration-configparameter-parameterkey"></a>
The key of the parameter to set. The options are `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, `use_fips_ssl`, and query monitoring metrics such as `max_scan_row_count` and `max_query_execution_time` that let you define performance boundaries. TLS is always required, and `wlm_json_configuration` isn't supported. For more information about query monitoring rules and available metrics, see [Query monitoring metrics for Amazon Redshift Serverless](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html#cm-c-wlm-query-monitoring-metrics-serverless).
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ParameterValue`  <a name="cfn-redshiftserverless-expressconfiguration-configparameter-parametervalue"></a>
The value of the parameter to set.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `15000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
