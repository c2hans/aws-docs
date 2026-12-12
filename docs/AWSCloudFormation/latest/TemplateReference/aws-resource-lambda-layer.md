---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-layer.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Lambda::Layer

The `AWS::Lambda::Layer` resource creates a [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). A layer has a name, a description, and tags, and it groups its versions. The layer's content is in its versions, which you publish from ZIP archives. To publish a layer version after you create a layer, use the `AWS::Lambda::LayerVersion` resource. Set its `LayerName` to a `Ref` of this resource, so that CloudFormation creates the layer first.

**Deleting this resource deletes every version of the layer**
Deleting this resource deletes the layer and all of its versions, including versions published outside the stack and versions whose `AWS::Lambda::LayerVersion` resource has a retain policy. This happens when you delete the stack, remove the resource from the template, or change `LayerName`, which replaces the resource.
To keep the layer and its versions, set both the [`DeletionPolicy`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-deletionpolicy.html) and [`UpdateReplacePolicy`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatereplacepolicy.html) attributes to `Retain` on this resource. To also keep a version that an `AWS::Lambda::LayerVersion` resource in the same stack published, set both attributes to `Retain` on that resource.

**Note**
Publishing a layer version doesn't create a layer, so versions can exist under a layer name that has no layer. When you create a layer, any existing versions with the same layer name become versions of that layer and inherit its tags. The versions themselves don't change, and each version keeps its own permissions. With attribute-based access control (ABAC), Lambda uses the layer's tags to evaluate tag conditions in IAM policies for requests on any version of the layer.
If a layer with this name already exists, creating this resource fails. Versions that exist under the name don't count as an existing layer. To manage an existing layer in a stack, [import it](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import.html).

**Note**
A layer name can already have versions when you create the layer, because publishing a version doesn't create a layer. If a stack operation that creates a layer and new layer versions rolls back, CloudFormation deletes the layer, its tags, and the new versions, except for a resource that has a `DeletionPolicy` of `Retain`. The rollback keeps every other version of the layer, such as versions that existed before the operation, and those versions go back to having no layer.
Some failed stack creations end in a stack deletion instead of a rollback, and that deletion also deletes the earlier versions. This happens when you create the stack with a delete-on-failure option, such as `--on-failure DELETE`, or when a stack set fails to create a stack instance. It also happens when you delete a stack whose creation failed with rollback disabled, or whose rollback failed. Deleting a stack whose rollback completed doesn't delete them.
To keep the earlier versions in those cases, set both `DeletionPolicy` and `UpdateReplacePolicy` to `Retain` on this resource before you create the stack.
To delete this resource, CloudFormation needs the `cloudformation:DescribeStacks` permission for the stack and its parent stacks. Grant it to the stack's service role if the stack has one, or else to the user or role that runs the stack operation. Without it, the deletion fails.

## Syntax
<a name="aws-resource-lambda-layer-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-lambda-layer-syntax.json"></a>

```json
{
  "Type" : "AWS::Lambda::Layer",
  "Properties" : {
      "[Description](#cfn-lambda-layer-description)" : {{String}},
      "[LayerName](#cfn-lambda-layer-layername)" : {{String}},
      "[Tags](#cfn-lambda-layer-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-lambda-layer-syntax.yaml"></a>

```yaml
Type: AWS::Lambda::Layer
Properties:
  [Description](#cfn-lambda-layer-description): {{String}}
  [LayerName](#cfn-lambda-layer-layername): {{String}}
  [Tags](#cfn-lambda-layer-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-lambda-layer-properties"></a>

`Description`  <a name="cfn-lambda-layer-description"></a>
A description of the layer.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LayerName`  <a name="cfn-lambda-layer-layername"></a>
The name or Amazon Resource Name (ARN) of the layer. If you specify only the name, it is limited to 140 characters in length. If you don't specify a name, CloudFormation generates one. An ARN must be for a layer in the stack's account and Region.
*Required*: No
*Type*: String
*Pattern*: `(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}|[a-zA-Z0-9-_]{1,140})`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-lambda-layer-tags"></a>
A list of tags to apply to the layer. Every version of the layer inherits these tags.
You must have the `lambda:TagResource`, `lambda:UntagResource`, and `lambda:ListTags` permissions for your [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html) to manage the CloudFormation stack. If you don't have these permissions, there might be unexpected behavior with stack-level tags propagating to the resource during resource creation and update.
*Required*: No
*Type*: Array of [Tag](aws-properties-lambda-layer-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-lambda-layer-return-values"></a>

### Ref
<a name="aws-resource-lambda-layer-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the ARN of the layer, such as `arn:aws:lambda:us-east-2:111122223333:layer:my-layer`.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-lambda-layer-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-lambda-layer-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The ARN of the layer.

## Examples
<a name="aws-resource-lambda-layer--examples"></a>

**Topics**
+ [Tagged layer with retain policies](#aws-resource-lambda-layer--examples--Tagged_layer_with_retain_policies)
+ [Layer with a published version](#aws-resource-lambda-layer--examples--Layer_with_a_published_version)

### Tagged layer with retain policies
<a name="aws-resource-lambda-layer--examples--Tagged_layer_with_retain_policies"></a>

Create a tagged layer that stays in your account, with its versions, if the resource is deleted or replaced.

#### JSON
<a name="aws-resource-lambda-layer--examples--Tagged_layer_with_retain_policies--json"></a>

```json
"SharedLibrariesLayer": {
    "Type": "AWS::Lambda::Layer",
    "DeletionPolicy": "Retain",
    "UpdateReplacePolicy": "Retain",
    "Properties": {
        "LayerName": "shared-libraries",
        "Description": "Shared libraries for the orders service",
        "Tags": [
            {
                "Key": "team",
                "Value": "orders"
            }
        ]
    }
}
```

#### YAML
<a name="aws-resource-lambda-layer--examples--Tagged_layer_with_retain_policies--yaml"></a>

```yaml
SharedLibrariesLayer:
  Type: AWS::Lambda::Layer
  DeletionPolicy: Retain
  UpdateReplacePolicy: Retain
  Properties:
    LayerName: shared-libraries
    Description: Shared libraries for the orders service
    Tags:
      - Key: team
        Value: orders
```

### Layer with a published version
<a name="aws-resource-lambda-layer--examples--Layer_with_a_published_version"></a>

Create a layer and publish a version of it. The `LayerName` of the `AWS::Lambda::LayerVersion` resource is a `Ref` of the `AWS::Lambda::Layer` resource.

#### JSON
<a name="aws-resource-lambda-layer--examples--Layer_with_a_published_version--json"></a>

```json
"UtilitiesLayer": {
    "Type": "AWS::Lambda::Layer",
    "Properties": {
        "LayerName": "utilities"
    }
},
"UtilitiesLayerVersion": {
    "Type": "AWS::Lambda::LayerVersion",
    "Properties": {
        "LayerName": {
            "Ref": "UtilitiesLayer"
        },
        "CompatibleRuntimes": [
            "python3.12"
        ],
        "Content": {
            "S3Bucket": "amzn-s3-demo-bucket",
            "S3Key": "utilities-layer.zip"
        }
    }
}
```

#### YAML
<a name="aws-resource-lambda-layer--examples--Layer_with_a_published_version--yaml"></a>

```yaml
UtilitiesLayer:
  Type: AWS::Lambda::Layer
  Properties:
    LayerName: utilities
UtilitiesLayerVersion:
  Type: AWS::Lambda::LayerVersion
  Properties:
    LayerName: !Ref UtilitiesLayer
    CompatibleRuntimes:
      - python3.12
    Content:
      S3Bucket: amzn-s3-demo-bucket
      S3Key: utilities-layer.zip
```
