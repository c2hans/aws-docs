---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-elementalinference-dictionary.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ElementalInference::Dictionary

<a name="aws-resource-elementalinference-dictionary-description"></a>The `AWS::ElementalInference::Dictionary` resource Property description not available. for ElementalInference.

## Syntax
<a name="aws-resource-elementalinference-dictionary-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-elementalinference-dictionary-syntax.json"></a>

```json
{
  "Type" : "AWS::ElementalInference::Dictionary",
  "Properties" : {
      "[Entries](#cfn-elementalinference-dictionary-entries)" : {{String}},
      "[Language](#cfn-elementalinference-dictionary-language)" : {{String}},
      "[Name](#cfn-elementalinference-dictionary-name)" : {{String}},
      "[Tags](#cfn-elementalinference-dictionary-tags)" : {{{{{Key}}: {{Value}}, ...}}}
    }
}
```

### YAML
<a name="aws-resource-elementalinference-dictionary-syntax.yaml"></a>

```yaml
Type: AWS::ElementalInference::Dictionary
Properties:
  [Entries](#cfn-elementalinference-dictionary-entries): {{String}}
  [Language](#cfn-elementalinference-dictionary-language): {{String}}
  [Name](#cfn-elementalinference-dictionary-name): {{String}}
  [Tags](#cfn-elementalinference-dictionary-tags): {{
    {{Key}}: {{Value}}}}
```

## Properties
<a name="aws-resource-elementalinference-dictionary-properties"></a>

`Entries`  <a name="cfn-elementalinference-dictionary-entries"></a>
The custom words and phrases for the dictionary, as a string that contains a JSON array. Each entry in the array is an object with a `content` field, which contains the word or phrase, and an optional `sounds_like` field, which contains an array of pronunciation hints. For example, in YAML:
 `Entries: '[{"content":"AnyCompany","sounds_like":["any company"]},{"content":"MediaLive"}]'`
To remove all the entries from the dictionary, set `Entries` to an empty JSON array, for example `Entries: '[]'` in YAML. If you remove the `Entries` property from the template, the dictionary keeps its current entries.
This property is write-only, so CloudFormation can't detect drift on it. To view the entries that are stored in the dictionary, use the [ExportDictionaryEntries](https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_ExportDictionaryEntries.html) operation.
For more information about the format of the entries, see [Managing dictionaries](https://docs.aws.amazon.com/elemental-inference/latest/userguide/create-feed-outputs.html#create-feed-console-dictionaries) in the *Elemental Inference User Guide*.
*Required*: No
*Type*: String
*Maximum*: `40960`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Language`  <a name="cfn-elementalinference-dictionary-language"></a>
The language of the dictionary.
*Required*: Yes
*Type*: String
*Allowed values*: `eng | fra | ita | deu | spa | por`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Name`  <a name="cfn-elementalinference-dictionary-name"></a>
The name of the dictionary.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-elementalinference-dictionary-tags"></a>
Property description not available.
*Required*: No
*Type*: Object of String
*Pattern*: `.+`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-elementalinference-dictionary-return-values"></a>

### Ref
<a name="aws-resource-elementalinference-dictionary-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the ID of the dictionary.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-elementalinference-dictionary-return-values-fn--getatt"></a>

####
<a name="aws-resource-elementalinference-dictionary-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The ARN of the dictionary.

`Id`  <a name="Id-fn::getatt"></a>
The ID of the dictionary.
