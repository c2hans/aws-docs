---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cleanrooms-intermediatetable-populationanalysisconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CleanRooms::IntermediateTable PopulationAnalysisConfiguration

Contains the configuration that defines the analysis used to populate an intermediate table.

## Syntax
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisconfiguration-syntax.json"></a>

```json
{
  "[JobParameters](#cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-jobparameters)" : {{PopulationAnalysisJobParameters}},
  "[SqlParameters](#cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-sqlparameters)" : {{PopulationAnalysisSqlParameters}}
}
```

### YAML
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisconfiguration-syntax.yaml"></a>

```yaml
  [JobParameters](#cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-jobparameters): {{
    PopulationAnalysisJobParameters}}
  [SqlParameters](#cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-sqlparameters): {{
    PopulationAnalysisSqlParameters}}
```

## Properties
<a name="aws-properties-cleanrooms-intermediatetable-populationanalysisconfiguration-properties"></a>

`JobParameters`  <a name="cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-jobparameters"></a>
Specifies the PySpark job parameters for the population analysis. Use `jobParameters` instead of `sqlParameters` when you populate the intermediate table with results from a PySpark job.
*Required*: No
*Type*: [PopulationAnalysisJobParameters](aws-properties-cleanrooms-intermediatetable-populationanalysisjobparameters.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SqlParameters`  <a name="cfn-cleanrooms-intermediatetable-populationanalysisconfiguration-sqlparameters"></a>
The SQL parameters for the population analysis, including the query string or analysis template ARN.
*Required*: No
*Type*: [PopulationAnalysisSqlParameters](aws-properties-cleanrooms-intermediatetable-populationanalysissqlparameters.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
