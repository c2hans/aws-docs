---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mwaa-environment-teamconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MWAA::Environment TeamConfig

Describes the configuration for a single team in Apache Airflow multi-team support on your Amazon MWAA environment. A team configuration defines the Amazon S3 location of the DAG code for the team. The team name that maps to this configuration must match the display name of an AWS IAM Identity Center group associated with your environment. For more information, refer to [Apache Airflow multi-team environments](https://docs.aws.amazon.com/mwaa/latest/userguide/multi-team-environments.html).

## Syntax
<a name="aws-properties-mwaa-environment-teamconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mwaa-environment-teamconfig-syntax.json"></a>

```json
{
  "[DagS3Path](#cfn-mwaa-environment-teamconfig-dags3path)" : {{String}},
  "[SourceBucketArn](#cfn-mwaa-environment-teamconfig-sourcebucketarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-mwaa-environment-teamconfig-syntax.yaml"></a>

```yaml
  [DagS3Path](#cfn-mwaa-environment-teamconfig-dags3path): {{String}}
  [SourceBucketArn](#cfn-mwaa-environment-teamconfig-sourcebucketarn): {{String}}
```

## Properties
<a name="aws-properties-mwaa-environment-teamconfig-properties"></a>

`DagS3Path`  <a name="cfn-mwaa-environment-teamconfig-dags3path"></a>
The relative path to the DAGs folder for the team in the team's Amazon S3 bucket. For example, `dags/team-a`. For more information, refer to [Adding or updating DAGs](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-folder.html).
DAG folders can't overlap. A team folder can't be inside the global folder or another team's folder, and the global folder can't be inside a team folder. Amazon Managed Workflows for Apache Airflow (Amazon MWAA) compares folder paths as Amazon S3 prefixes, so the trailing slash matters:
+ `s3://amzn-s3-demo-bucket/dags/` and `s3://amzn-s3-demo-bucket/dags/team-a/` overlap, because the first path is a prefix of the second.
+ `s3://amzn-s3-demo-bucket/dags/` and `s3://amzn-s3-demo-bucket/dags-team-a/` don't overlap.
+ `s3://amzn-s3-demo-bucket/teams/team-a/` and `s3://amzn-s3-demo-bucket/teams/team-b/` don't overlap.
*Required*: Yes
*Type*: String
*Pattern*: `.*`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceBucketArn`  <a name="cfn-mwaa-environment-teamconfig-sourcebucketarn"></a>
The Amazon Resource Name (ARN) of the Amazon S3 bucket where the team's DAG code and supporting files are stored. For example, `arn:aws:s3:::my-airflow-bucket-unique-name`. For more information, refer to [Create an Amazon S3 bucket for Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-s3-bucket.html).
*Required*: Yes
*Type*: String
*Pattern*: `^arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b)(-[a-z]+)?:s3:::[a-z0-9.\-]+$`
*Minimum*: `1`
*Maximum*: `1224`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
