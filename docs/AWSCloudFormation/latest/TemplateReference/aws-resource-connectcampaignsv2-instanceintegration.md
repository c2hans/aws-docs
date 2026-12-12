---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-connectcampaignsv2-instanceintegration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ConnectCampaignsV2::InstanceIntegration

Integrates a Connect Customer instance that is onboarded to outbound campaigns with another resource. Each `AWS::ConnectCampaignsV2::InstanceIntegration` resource represents one integration with a Customer Profiles domain, an Amazon Q in Connect knowledge base, or an AWS Lambda function.

**Note**
The instance must already be onboarded to outbound campaigns. If you onboard the instance in the same template with `AWS::ConnectCampaignsV2::InstanceOnboarding`, add a `DependsOn` attribute on that resource or set `ConnectInstanceId` with `Ref` to it.
An instance can have one Customer Profiles integration, one Amazon Q in Connect integration, and up to 50 Lambda integrations. The create fails if the integration already exists on the instance.
When you create the integration, outbound campaigns grants itself access to the integrated resource. For a Customer Profiles domain, it adds an inline policy to its service-linked role. For an Amazon Q in Connect knowledge base, it tags the knowledge base. For an AWS Lambda function, it adds a statement to the function's resource-based policy. Deleting the resource removes this access.

## Syntax
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax.json"></a>

```json
{
  "Type" : "AWS::ConnectCampaignsV2::InstanceIntegration",
  "Properties" : {
      "[ConnectInstanceId](#cfn-connectcampaignsv2-instanceintegration-connectinstanceid)" : {{String}},
      "[IntegrationArn](#cfn-connectcampaignsv2-instanceintegration-integrationarn)" : {{String}},
      "[IntegrationType](#cfn-connectcampaignsv2-instanceintegration-integrationtype)" : {{String}},
      "[ObjectTypeNames](#cfn-connectcampaignsv2-instanceintegration-objecttypenames)" : {{{{{Key}}: {{Value}}, ...}}}
    }
}
```

### YAML
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax.yaml"></a>

```yaml
Type: AWS::ConnectCampaignsV2::InstanceIntegration
Properties:
  [ConnectInstanceId](#cfn-connectcampaignsv2-instanceintegration-connectinstanceid): {{String}}
  [IntegrationArn](#cfn-connectcampaignsv2-instanceintegration-integrationarn): {{String}}
  [IntegrationType](#cfn-connectcampaignsv2-instanceintegration-integrationtype): {{String}}
  [ObjectTypeNames](#cfn-connectcampaignsv2-instanceintegration-objecttypenames): {{
    {{Key}}: {{Value}}}}
```

## Properties
<a name="aws-resource-connectcampaignsv2-instanceintegration-properties"></a>

`ConnectInstanceId`  <a name="cfn-connectcampaignsv2-instanceintegration-connectinstanceid"></a>
The identifier of the Connect Customer instance. You can find the `instanceId` in the ARN of the instance.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_\-.]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`IntegrationArn`  <a name="cfn-connectcampaignsv2-instanceintegration-integrationarn"></a>
The Amazon Resource Name (ARN) of the resource to integrate. Specify the ARN of a Customer Profiles domain when `IntegrationType` is `CUSTOMER_PROFILES`, the ARN of an Amazon Q in Connect knowledge base when it is `Q_CONNECT`, or the ARN of an AWS Lambda function when it is `LAMBDA`.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:.*$`
*Minimum*: `20`
*Maximum*: `500`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`IntegrationType`  <a name="cfn-connectcampaignsv2-instanceintegration-integrationtype"></a>
The type of the integration. Specify `CUSTOMER_PROFILES` for a Customer Profiles domain, `Q_CONNECT` for an Amazon Q in Connect knowledge base, or `LAMBDA` for an AWS Lambda function.
*Required*: Yes
*Type*: String
*Allowed values*: `CUSTOMER_PROFILES | Q_CONNECT | LAMBDA`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ObjectTypeNames`  <a name="cfn-connectcampaignsv2-instanceintegration-objecttypenames"></a>
The Customer Profiles object type to use for each event type, as a map of event type to object type name. Required when `IntegrationType` is `CUSTOMER_PROFILES`. Specify it only for that integration type.
Valid keys: `Campaign-Email` \| `Campaign-SMS` \| `Campaign-Telephony` \| `Campaign-Orchestration` \| `Campaign-WhatsApp` \| `Campaign-WebNotification`. Each value is the name of a Customer Profiles object type or object type template in the domain, for example `CTR`.
This is the only property that you can update without replacing the resource.
*Required*: No
*Type*: Object of String
*Pattern*: `^.+$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-connectcampaignsv2-instanceintegration-return-values"></a>

### Ref
<a name="aws-resource-connectcampaignsv2-instanceintegration-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the identifier of the Connect Customer instance and the ARN of the integrated resource, separated by a pipe (`|`).

For example, `{ "Ref": "MyInstanceIntegration" }` could return the value `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111|arn:aws:lambda:us-west-2:123456789012:function:my-function`.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

## Examples
<a name="aws-resource-connectcampaignsv2-instanceintegration--examples"></a>

### Onboard an instance and integrate it with Customer Profiles and Lambda
<a name="aws-resource-connectcampaignsv2-instanceintegration--examples--Onboard_an_instance_and_integrate_it_with_Customer_Profiles_and_Lambda"></a>

The following example onboards a Connect Customer instance to outbound campaigns, then integrates it with a Customer Profiles domain and an AWS Lambda function.

#### YAML
<a name="aws-resource-connectcampaignsv2-instanceintegration--examples--Onboard_an_instance_and_integrate_it_with_Customer_Profiles_and_Lambda--yaml"></a>

```yaml
AWSTemplateFormatVersion: 2010-09-09
Description: Onboards an instance to outbound campaigns and adds integrations
Parameters:
  ConnectInstanceId:
    Type: String
  CustomerProfilesDomainArn:
    Type: String
  LambdaFunctionArn:
    Type: String
Resources:
  InstanceOnboarding:
    Type: 'AWS::ConnectCampaignsV2::InstanceOnboarding'
    Properties:
      ConnectInstanceId: !Ref ConnectInstanceId
      EncryptionConfig:
        Enabled: false
  CustomerProfilesIntegration:
    Type: 'AWS::ConnectCampaignsV2::InstanceIntegration'
    DependsOn: InstanceOnboarding
    Properties:
      ConnectInstanceId: !Ref ConnectInstanceId
      IntegrationType: CUSTOMER_PROFILES
      IntegrationArn: !Ref CustomerProfilesDomainArn
      ObjectTypeNames:
        Campaign-Telephony: CTR
        Campaign-Orchestration: CTR
  LambdaIntegration:
    Type: 'AWS::ConnectCampaignsV2::InstanceIntegration'
    DependsOn: InstanceOnboarding
    Properties:
      ConnectInstanceId: !Ref ConnectInstanceId
      IntegrationType: LAMBDA
      IntegrationArn: !Ref LambdaFunctionArn
```
