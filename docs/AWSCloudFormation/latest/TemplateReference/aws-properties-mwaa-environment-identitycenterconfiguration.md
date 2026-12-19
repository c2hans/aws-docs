---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mwaa-environment-identitycenterconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MWAA::Environment IdentityCenterConfiguration

Describes the AWS IAM Identity Center configuration used to authenticate users to the Apache Airflow web UI for your Amazon MWAA environment.

## Syntax
<a name="aws-properties-mwaa-environment-identitycenterconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mwaa-environment-identitycenterconfiguration-syntax.json"></a>

```json
{
  "[IdentityStoreId](#cfn-mwaa-environment-identitycenterconfiguration-identitystoreid)" : {{String}},
  "[StartUrl](#cfn-mwaa-environment-identitycenterconfiguration-starturl)" : {{String}}
}
```

### YAML
<a name="aws-properties-mwaa-environment-identitycenterconfiguration-syntax.yaml"></a>

```yaml
  [IdentityStoreId](#cfn-mwaa-environment-identitycenterconfiguration-identitystoreid): {{String}}
  [StartUrl](#cfn-mwaa-environment-identitycenterconfiguration-starturl): {{String}}
```

## Properties
<a name="aws-properties-mwaa-environment-identitycenterconfiguration-properties"></a>

`IdentityStoreId`  <a name="cfn-mwaa-environment-identitycenterconfiguration-identitystoreid"></a>
The identifier of the identity store associated with the IAM Identity Center instance for your environment. For example, `d-1234567890`.
*Required*: Yes
*Type*: String
*Pattern*: `^(d-[0-9a-f]{10}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$`
*Minimum*: `1`
*Maximum*: `36`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StartUrl`  <a name="cfn-mwaa-environment-identitycenterconfiguration-starturl"></a>
The AWS access portal URL of the IAM Identity Center instance associated with your environment. For example, `https://my-portal.awsapps.com/start`.
*Required*: Yes
*Type*: String
*Pattern*: `^https://.+$`
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
