---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-http.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry Http

The options for an HTTP interface of an extension.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-http-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-http-syntax.json"></a>

```json
{
  "[Authentication](#cfn-cloudextensions-profileentry-http-authentication)" : {{Authentication}},
  "[BasePath](#cfn-cloudextensions-profileentry-http-basepath)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-http-syntax.yaml"></a>

```yaml
  [Authentication](#cfn-cloudextensions-profileentry-http-authentication): {{
    Authentication}}
  [BasePath](#cfn-cloudextensions-profileentry-http-basepath): {{String}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-http-properties"></a>

`Authentication`  <a name="cfn-cloudextensions-profileentry-http-authentication"></a>
The authentication that clients use when they call this interface. This value overrides the authentication in the `interfaceDefaults` of the profile.
*Required*: No
*Type*: [Authentication](aws-properties-cloudextensions-profileentry-authentication.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`BasePath`  <a name="cfn-cloudextensions-profileentry-http-basepath"></a>
The URL path segment under which this interface is served, such as `secretsmanager`, without a leading slash. The service sets this value. A request that sets this value fails. A segment that starts with an underscore (`_`) is reserved for the endpoints of the Cloud Extensions orchestrator.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9~-][a-zA-Z0-9._~-]*$`
*Minimum*: `2`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
