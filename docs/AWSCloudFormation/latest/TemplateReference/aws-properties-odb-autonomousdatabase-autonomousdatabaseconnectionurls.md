---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase AutonomousDatabaseConnectionUrls

The connection URLs for accessing tools and services for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls-syntax.json"></a>

```json
{
  "[ApexUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-apexurl)" : {{String}},
  "[GraphStudioUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-graphstudiourl)" : {{String}},
  "[MachineLearningNotebookUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-machinelearningnotebookurl)" : {{String}},
  "[MongoDbUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-mongodburl)" : {{String}},
  "[OrdsUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-ordsurl)" : {{String}},
  "[SqlDevWebUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-sqldevweburl)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls-syntax.yaml"></a>

```yaml
  [ApexUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-apexurl): {{String}}
  [GraphStudioUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-graphstudiourl): {{String}}
  [MachineLearningNotebookUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-machinelearningnotebookurl): {{String}}
  [MongoDbUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-mongodburl): {{String}}
  [OrdsUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-ordsurl): {{String}}
  [SqlDevWebUrl](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-sqldevweburl): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls-properties"></a>

`ApexUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-apexurl"></a>
The URL for accessing Oracle Application Express (APEX) for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GraphStudioUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-graphstudiourl"></a>
The URL for accessing Oracle Graph Studio for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MachineLearningNotebookUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-machinelearningnotebookurl"></a>
The URL for accessing the Oracle Machine Learning notebook for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MongoDbUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-mongodburl"></a>
The URL for accessing the MongoDB API for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OrdsUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-ordsurl"></a>
The URL for accessing Oracle REST Data Services (ORDS) for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SqlDevWebUrl`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-sqldevweburl"></a>
The URL for accessing Oracle SQL Developer Web for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
