---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CleanRooms::IntermediateTable PopulationAnalysisJobParameters

Contains the PySpark job parameters used to populate an intermediate table, including the ARN of the analysis template that defines the job. Use these parameters instead of SQL parameters when the analysis you use to populate the intermediate table is a PySpark analysis template.

## Syntax
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters-syntax.json"></a>

```json
{
  "[AnalysisTemplateArn](#cfn-cleanrooms-intermediatetable-populationanalysisjobparameters-analysistemplatearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters-syntax.yaml"></a>

```yaml
  [AnalysisTemplateArn](#cfn-cleanrooms-intermediatetable-populationanalysisjobparameters-analysistemplatearn): {{String}}
```

## Properties
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters-properties"></a>

`AnalysisTemplateArn`  <a name="cfn-cleanrooms-intermediatetable-populationanalysisjobparameters-analysistemplatearn"></a>
Specifies the ARN of the PySpark analysis template that populates the intermediate table. Provide this ARN in `jobParameters` when you populate the intermediate table with results from a PySpark job.
*Required*: Yes
*Type*: String
*Pattern*: `arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+`
*Minimum*: `0`
*Maximum*: `200`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
