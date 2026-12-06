---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-datasetexperimentconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment DatasetExperimentConfig

Configuration for a DATASET experiment, whose runs test the target against a dataset's cases.

## Syntax
<a name="aws-properties-cloudwatch-experiment-datasetexperimentconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-datasetexperimentconfig-syntax.json"></a>

```json
{
  "[CollectTraceStats](#cfn-cloudwatch-experiment-datasetexperimentconfig-collecttracestats)" : {{Boolean}},
  "[ExecutionRoleArn](#cfn-cloudwatch-experiment-datasetexperimentconfig-executionrolearn)" : {{String}},
  "[ResultsLogGroup](#cfn-cloudwatch-experiment-datasetexperimentconfig-resultsloggroup)" : {{String}},
  "[TraceLogGroups](#cfn-cloudwatch-experiment-datasetexperimentconfig-traceloggroups)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-datasetexperimentconfig-syntax.yaml"></a>

```yaml
  [CollectTraceStats](#cfn-cloudwatch-experiment-datasetexperimentconfig-collecttracestats): {{Boolean}}
  [ExecutionRoleArn](#cfn-cloudwatch-experiment-datasetexperimentconfig-executionrolearn): {{String}}
  [ResultsLogGroup](#cfn-cloudwatch-experiment-datasetexperimentconfig-resultsloggroup): {{String}}
  [TraceLogGroups](#cfn-cloudwatch-experiment-datasetexperimentconfig-traceloggroups): {{
    - String}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-datasetexperimentconfig-properties"></a>

`CollectTraceStats`  <a name="cfn-cloudwatch-experiment-datasetexperimentconfig-collecttracestats"></a>
Whether to collect statistics from the target's spans after each run ends. When true, the execution role needs telemetry query permissions, and the queries are billed to the account.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ExecutionRoleArn`  <a name="cfn-cloudwatch-experiment-datasetexperimentconfig-executionrolearn"></a>
The ARN of the IAM role that the service assumes to perform hosted runs and write run records. The role's trust policy must allow the CloudWatch service principal to assume it, with conditions on the experiment's account (aws:SourceAccount) and ARN (aws:SourceArn).
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[a-z-]*:iam::[0-9]{12}:role/.+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResultsLogGroup`  <a name="cfn-cloudwatch-experiment-datasetexperimentconfig-resultsloggroup"></a>
The name of a Standard-class log group in the account for run results, starting with /aws/cloudwatch/experiments/. Each run writes to its own log stream in it.
*Required*: Yes
*Type*: String
*Pattern*: `^/aws/cloudwatch/experiments/[\.\-_/#A-Za-z0-9]+$`
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TraceLogGroups`  <a name="cfn-cloudwatch-experiment-datasetexperimentconfig-traceloggroups"></a>
The log groups that contain the target's spans, if they are not in aws/spans.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `512 | 10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
