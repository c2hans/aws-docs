---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-inheritedhttp.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry InheritedHttp

The default options for the HTTP interfaces of the extensions in a profile.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-inheritedhttp-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-inheritedhttp-syntax.json"></a>

```json
{
  "[Authentication](#cfn-cloudextensions-profileentry-inheritedhttp-authentication)" : {{InheritedAuthentication}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-inheritedhttp-syntax.yaml"></a>

```yaml
  [Authentication](#cfn-cloudextensions-profileentry-inheritedhttp-authentication): {{
    InheritedAuthentication}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-inheritedhttp-properties"></a>

`Authentication`  <a name="cfn-cloudextensions-profileentry-inheritedhttp-authentication"></a>
The default authentication for clients that call an HTTP interface. This authentication applies unless the profile entry sets authentication in the options for that interface. If you don't set a value, the profile uses `runtimeCredentials`.
*Required*: No
*Type*: [InheritedAuthentication](aws-properties-cloudextensions-profileentry-inheritedauthentication.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
