---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-networkfirewall-containerassociation-containerattributefiltergroup.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkFirewall::ContainerAssociation ContainerAttributeFilterGroup

A group of key-value filters used in container association monitoring configurations to narrow which containers are tracked. A container matches the group only if it matches every filter in the group.

## Syntax
<a name="aws-properties-networkfirewall-containerassociation-containerattributefiltergroup-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-networkfirewall-containerassociation-containerattributefiltergroup-syntax.json"></a>

```json
{
  "[AttributeFilters](#cfn-networkfirewall-containerassociation-containerattributefiltergroup-attributefilters)" : {{[ ContainerAttributePredicate, ... ]}}
}
```

### YAML
<a name="aws-properties-networkfirewall-containerassociation-containerattributefiltergroup-syntax.yaml"></a>

```yaml
  [AttributeFilters](#cfn-networkfirewall-containerassociation-containerattributefiltergroup-attributefilters): {{
    - ContainerAttributePredicate}}
```

## Properties
<a name="aws-properties-networkfirewall-containerassociation-containerattributefiltergroup-properties"></a>

`AttributeFilters`  <a name="cfn-networkfirewall-containerassociation-containerattributefiltergroup-attributefilters"></a>
The filters in this group. A container matches the group only if it matches every filter in the list. You can specify 1 to 10 filters.
*Required*: No
*Type*: Array of [ContainerAttributePredicate](aws-properties-networkfirewall-containerassociation-containerattributepredicate.md)
*Minimum*: `1`
*Maximum*: `10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
