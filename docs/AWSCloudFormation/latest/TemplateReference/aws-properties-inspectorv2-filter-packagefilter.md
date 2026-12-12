---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-filter-packagefilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::Filter PackageFilter

Contains information on the details of a package filter.

## Syntax
<a name="aws-properties-inspectorv2-filter-packagefilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-filter-packagefilter-syntax.json"></a>

```json
{
  "[Architecture](#cfn-inspectorv2-filter-packagefilter-architecture)" : {{StringFilter}},
  "[Epoch](#cfn-inspectorv2-filter-packagefilter-epoch)" : {{NumberFilter}},
  "[FilePath](#cfn-inspectorv2-filter-packagefilter-filepath)" : {{StringFilter}},
  "[Name](#cfn-inspectorv2-filter-packagefilter-name)" : {{StringFilter}},
  "[PurlQualifier](#cfn-inspectorv2-filter-packagefilter-purlqualifier)" : {{PurlQualifierFilter}},
  "[Release](#cfn-inspectorv2-filter-packagefilter-release)" : {{StringFilter}},
  "[RuntimeReachability](#cfn-inspectorv2-filter-packagefilter-runtimereachability)" : {{RuntimeReachabilityFilter}},
  "[RuntimeReachabilityReason](#cfn-inspectorv2-filter-packagefilter-runtimereachabilityreason)" : {{RuntimeReachabilityReasonFilter}},
  "[SourceLambdaLayerArn](#cfn-inspectorv2-filter-packagefilter-sourcelambdalayerarn)" : {{StringFilter}},
  "[SourceLayerHash](#cfn-inspectorv2-filter-packagefilter-sourcelayerhash)" : {{StringFilter}},
  "[Version](#cfn-inspectorv2-filter-packagefilter-version)" : {{StringFilter}}
}
```

### YAML
<a name="aws-properties-inspectorv2-filter-packagefilter-syntax.yaml"></a>

```yaml
  [Architecture](#cfn-inspectorv2-filter-packagefilter-architecture): {{
    StringFilter}}
  [Epoch](#cfn-inspectorv2-filter-packagefilter-epoch): {{
    NumberFilter}}
  [FilePath](#cfn-inspectorv2-filter-packagefilter-filepath): {{
    StringFilter}}
  [Name](#cfn-inspectorv2-filter-packagefilter-name): {{
    StringFilter}}
  [PurlQualifier](#cfn-inspectorv2-filter-packagefilter-purlqualifier): {{
    PurlQualifierFilter}}
  [Release](#cfn-inspectorv2-filter-packagefilter-release): {{
    StringFilter}}
  [RuntimeReachability](#cfn-inspectorv2-filter-packagefilter-runtimereachability): {{
    RuntimeReachabilityFilter}}
  [RuntimeReachabilityReason](#cfn-inspectorv2-filter-packagefilter-runtimereachabilityreason): {{
    RuntimeReachabilityReasonFilter}}
  [SourceLambdaLayerArn](#cfn-inspectorv2-filter-packagefilter-sourcelambdalayerarn): {{
    StringFilter}}
  [SourceLayerHash](#cfn-inspectorv2-filter-packagefilter-sourcelayerhash): {{
    StringFilter}}
  [Version](#cfn-inspectorv2-filter-packagefilter-version): {{
    StringFilter}}
```

## Properties
<a name="aws-properties-inspectorv2-filter-packagefilter-properties"></a>

`Architecture`  <a name="cfn-inspectorv2-filter-packagefilter-architecture"></a>
An object that contains details on the package architecture type to filter on.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Epoch`  <a name="cfn-inspectorv2-filter-packagefilter-epoch"></a>
An object that contains details on the package epoch to filter on.
*Required*: No
*Type*: [NumberFilter](aws-properties-inspectorv2-filter-numberfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`FilePath`  <a name="cfn-inspectorv2-filter-packagefilter-filepath"></a>
Property description not available.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Name`  <a name="cfn-inspectorv2-filter-packagefilter-name"></a>
An object that contains details on the name of the package to filter on.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PurlQualifier`  <a name="cfn-inspectorv2-filter-packagefilter-purlqualifier"></a>
Property description not available.
*Required*: No
*Type*: [PurlQualifierFilter](aws-properties-inspectorv2-filter-purlqualifierfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Release`  <a name="cfn-inspectorv2-filter-packagefilter-release"></a>
An object that contains details on the package release to filter on.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RuntimeReachability`  <a name="cfn-inspectorv2-filter-packagefilter-runtimereachability"></a>
Property description not available.
*Required*: No
*Type*: [RuntimeReachabilityFilter](aws-properties-inspectorv2-filter-runtimereachabilityfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RuntimeReachabilityReason`  <a name="cfn-inspectorv2-filter-packagefilter-runtimereachabilityreason"></a>
Property description not available.
*Required*: No
*Type*: [RuntimeReachabilityReasonFilter](aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceLambdaLayerArn`  <a name="cfn-inspectorv2-filter-packagefilter-sourcelambdalayerarn"></a>
Property description not available.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceLayerHash`  <a name="cfn-inspectorv2-filter-packagefilter-sourcelayerhash"></a>
An object that contains details on the source layer hash to filter on.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Version`  <a name="cfn-inspectorv2-filter-packagefilter-version"></a>
The package version to filter on.
*Required*: No
*Type*: [StringFilter](aws-properties-inspectorv2-filter-stringfilter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
