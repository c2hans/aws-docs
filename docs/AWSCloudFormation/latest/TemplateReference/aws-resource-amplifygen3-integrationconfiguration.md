---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-amplifygen3-integrationconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration

The `AWS::AmplifyGen3::IntegrationConfiguration` resource specifies an integration configuration. An integration configuration describes a resource, such as an Amazon S3 bucket, an Amazon Aurora DSQL cluster, or an Amazon Bedrock model, that AWS Amplify Gen 3 environments can connect to. AWS Amplify Gen 3 manages the IAM permissions and credentials for the connection, so your application code doesn't assume a role.

## Syntax
<a name="aws-resource-amplifygen3-integrationconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-amplifygen3-integrationconfiguration-syntax.json"></a>

```json
{
  "Type" : "AWS::AmplifyGen3::IntegrationConfiguration",
  "Properties" : {
      "[EnvironmentVariables](#cfn-amplifygen3-integrationconfiguration-environmentvariables)" : {{[ EnvironmentVariable, ... ]}},
      "[IntegrationName](#cfn-amplifygen3-integrationconfiguration-integrationname)" : {{String}},
      "[IntegrationTypeId](#cfn-amplifygen3-integrationconfiguration-integrationtypeid)" : {{String}},
      "[ResourceConfiguration](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration)" : {{ResourceConfiguration}},
      "[Tags](#cfn-amplifygen3-integrationconfiguration-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-amplifygen3-integrationconfiguration-syntax.yaml"></a>

```yaml
Type: AWS::AmplifyGen3::IntegrationConfiguration
Properties:
  [EnvironmentVariables](#cfn-amplifygen3-integrationconfiguration-environmentvariables): {{
    - EnvironmentVariable}}
  [IntegrationName](#cfn-amplifygen3-integrationconfiguration-integrationname): {{String}}
  [IntegrationTypeId](#cfn-amplifygen3-integrationconfiguration-integrationtypeid): {{String}}
  [ResourceConfiguration](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration): {{
    ResourceConfiguration}}
  [Tags](#cfn-amplifygen3-integrationconfiguration-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-amplifygen3-integrationconfiguration-properties"></a>

`EnvironmentVariables`  <a name="cfn-amplifygen3-integrationconfiguration-environmentvariables"></a>
The environment variables that the integration provides to the environments that it is connected to.
*Required*: No
*Type*: Array of [EnvironmentVariable](aws-properties-amplifygen3-integrationconfiguration-environmentvariable.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IntegrationName`  <a name="cfn-amplifygen3-integrationconfiguration-integrationname"></a>
The name of the integration.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$`
*Minimum*: `1`
*Maximum*: `140`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`IntegrationTypeId`  <a name="cfn-amplifygen3-integrationconfiguration-integrationtypeid"></a>
The ID of the integration type.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ResourceConfiguration`  <a name="cfn-amplifygen3-integrationconfiguration-resourceconfiguration"></a>
The resource configuration for the integration.
*Required*: No
*Type*: [ResourceConfiguration](aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-amplifygen3-integrationconfiguration-tags"></a>
An array of key-value pairs to apply to this resource.
For more information, see [Tag](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-resource-tags.html).
*Required*: No
*Type*: Array of [Tag](aws-properties-amplifygen3-integrationconfiguration-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-amplifygen3-integrationconfiguration-return-values"></a>

### Ref
<a name="aws-resource-amplifygen3-integrationconfiguration-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the ARN of the integration configuration.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-amplifygen3-integrationconfiguration-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-amplifygen3-integrationconfiguration-return-values-fn--getatt-fn--getatt"></a>

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The time at which the integration configuration was created. The value is in ISO-8601 format.

`IntegrationArn`  <a name="IntegrationArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the integration.

## Examples
<a name="aws-resource-amplifygen3-integrationconfiguration--examples"></a>

### Create an Amazon S3 integration configuration
<a name="aws-resource-amplifygen3-integrationconfiguration--examples--Create_an_Amazon_S3_integration_configuration"></a>

The following example creates an integration configuration for an Amazon S3 bucket, and exposes the bucket name to connected environments as `STORAGE_BUCKET`.

#### JSON
<a name="aws-resource-amplifygen3-integrationconfiguration--examples--Create_an_Amazon_S3_integration_configuration--json"></a>

```json
{
    "Resources": {
        "MyBucketIntegration": {
            "Type": "AWS::AmplifyGen3::IntegrationConfiguration",
            "Properties": {
                "IntegrationName": "my-bucket",
                "IntegrationTypeId": "aws:s3:bucket",
                "ResourceConfiguration": {
                    "S3": {
                        "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket"
                    }
                },
                "EnvironmentVariables": [
                    {
                        "Key": "BUCKET_NAME",
                        "KeyOverride": "STORAGE_BUCKET"
                    }
                ]
            }
        }
    }
}
```

#### YAML
<a name="aws-resource-amplifygen3-integrationconfiguration--examples--Create_an_Amazon_S3_integration_configuration--yaml"></a>

```yaml
Resources:
  MyBucketIntegration:
    Type: AWS::AmplifyGen3::IntegrationConfiguration
    Properties:
      IntegrationName: my-bucket
      IntegrationTypeId: aws:s3:bucket
      ResourceConfiguration:
        S3:
          BucketArn: arn:aws:s3:::amzn-s3-demo-bucket
      EnvironmentVariables:
      - Key: BUCKET_NAME
        KeyOverride: STORAGE_BUCKET
```
