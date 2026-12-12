---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-typepolicy.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudFormation::TypePolicy

Creates or replaces the type policy for a private resource type. The type must be in your current account and Region. A type policy shares the type with other accounts. Those accounts are in your organization in AWS Organizations. Allowed accounts can use the type in their templates. They refer to it by its type name. They don't need to register or activate it.

You must call this action as the organization's management account. That account must own the type. To register the type, use RegisterType. You can share only private resource types (`RESOURCE`). You can't share modules or Hooks. You can't share a type with accounts outside the organization. A type policy works only in the Region where you create it.

Each type has no more than one type policy. If a policy already exists, `PutTypePolicy` replaces it.

A type policy uses the IAM JSON policy format. It can have 1 to 25 statements. The document can be up to 8,192 characters. A type policy must meet the following requirements:
+ `Version` must be `2012-10-17`.
+ `Effect` must be `Allow` or `Deny`. An explicit `Deny` beats any `Allow`.
+ `Action` must be exactly `cloudformation:DescribeType`.
+ `Resource` must be the unversioned ARN of the type. Use the ARN in the management account and current Region. For example: `arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket`. Don't add a version ID. Don't add a trailing wildcard such as `/*`.
+ `Principal` must be `"*"` or an `AWS` principal. An `AWS` principal lists 1 to 50 account IDs or account root ARNs. A `"*"` principal must also include a `Condition`. The condition must use `aws:PrincipalOrgID` or `aws:PrincipalOrgPaths`.
+ `Condition` supports only a few operators and keys. Use `StringEquals` with `aws:PrincipalOrgID`. Or use `ForAnyValue:StringEquals` or `ForAnyValue:StringLike` with `aws:PrincipalOrgPaths`. Condition values must stay in your own organization. `ForAnyValue:StringEquals` matches an account's full path. To cover an organizational unit (OU), use `ForAnyValue:StringLike`. This also covers its child OUs. Use a path that ends in `/*`.
+ `NotAction`, `NotResource`, and `NotPrincipal` aren't supported. `Sid` values must be alphanumeric.

A shared type has these security notes:
+ **Credentials in member accounts** – The type's execution role isn't shared. The management account set that role. It did so when it registered the type. In a member account, the type's handlers need AWS credentials. They get them from the stack operation's `RoleARN` parameter. The caller sets this service role. Without a `RoleARN`, the handlers get no credentials. CloudFormation doesn't pass the caller's credentials to them. The shared type might call AWS services. Then the member account must set a `RoleARN`. That role must grant the permissions the type needs.
+ **Handler logs** – The management account can set a logging configuration (`LoggingConfig`). It sets this when it registers the type. If it does, CloudFormation sends handler logs to the management account's log group. These logs come from stack operations in member accounts. They can include resource property values. They can also include error messages.
+ **Name precedence** – Templates refer to types by name. A member account might have its own private type with the same name. A public or AWS type might also share the name. In either case, CloudFormation uses that type instead of the shared type. To prevent this, deny `cloudformation:RegisterType` for those accounts. Use IAM policies or service control policies (SCPs).
+ **Monitoring** – CloudFormation records `PutTypePolicy` and `DeleteTypePolicy` calls as events in AWS CloudTrail. These events appear in the management account. Watch them. They track which accounts can use your types.

To view a type policy, use GetTypePolicy. To stop sharing a type, use DeleteTypePolicy.

Type policies aren't supported in the AWS GovCloud (US) Regions or the .

## Syntax
<a name="aws-resource-cloudformation-typepolicy-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-cloudformation-typepolicy-syntax.json"></a>

```json
{
  "Type" : "AWS::CloudFormation::TypePolicy",
  "Properties" : {
      "[PolicyDocument](#cfn-cloudformation-typepolicy-policydocument)" : {{Json}},
      "[TypeArn](#cfn-cloudformation-typepolicy-typearn)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-cloudformation-typepolicy-syntax.yaml"></a>

```yaml
Type: AWS::CloudFormation::TypePolicy
Properties:
  [PolicyDocument](#cfn-cloudformation-typepolicy-policydocument): {{Json}}
  [TypeArn](#cfn-cloudformation-typepolicy-typearn): {{String}}
```

## Properties
<a name="aws-resource-cloudformation-typepolicy-properties"></a>

`PolicyDocument`  <a name="cfn-cloudformation-typepolicy-policydocument"></a>
Property description not available.
*Required*: Yes
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TypeArn`  <a name="cfn-cloudformation-typepolicy-typearn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws(-[a-z]+)*:cloudformation:[a-z]+(-[a-z0-9]+)*:[0-9]{12}:type/resource/[A-Za-z0-9]{2,64}-[A-Za-z0-9]{2,64}-[A-Za-z0-9]{2,64}$`
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-cloudformation-typepolicy-return-values"></a>

### Ref
<a name="aws-resource-cloudformation-typepolicy-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-cloudformation-typepolicy-return-values-fn--getatt"></a>

####
<a name="aws-resource-cloudformation-typepolicy-return-values-fn--getatt-fn--getatt"></a>

`OrganizationId`  <a name="OrganizationId-fn::getatt"></a>
Property description not available.

`OwnerAccountId`  <a name="OwnerAccountId-fn::getatt"></a>
Property description not available.

`UpdatedAt`  <a name="UpdatedAt-fn::getatt"></a>
Property description not available.
