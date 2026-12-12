---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-iam-user-loginprofile.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::IAM::User LoginProfile

Creates a password for the specified user, giving the user the ability to access AWS services through the AWS Management Console. For more information about managing passwords, see [Managing Passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingLogins.html) in the *IAM User Guide*.

## Syntax
<a name="aws-properties-iam-user-loginprofile-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-iam-user-loginprofile-syntax.json"></a>

```json
{
  "[MaxSigninSessionDuration](#cfn-iam-user-loginprofile-maxsigninsessionduration)" : {{Integer}},
  "[Password](#cfn-iam-user-loginprofile-password)" : {{String}},
  "[PasswordResetRequired](#cfn-iam-user-loginprofile-passwordresetrequired)" : {{Boolean}}
}
```

### YAML
<a name="aws-properties-iam-user-loginprofile-syntax.yaml"></a>

```yaml
  [MaxSigninSessionDuration](#cfn-iam-user-loginprofile-maxsigninsessionduration): {{Integer}}
  [Password](#cfn-iam-user-loginprofile-password): {{String}}
  [PasswordResetRequired](#cfn-iam-user-loginprofile-passwordresetrequired): {{Boolean}}
```

## Properties
<a name="aws-properties-iam-user-loginprofile-properties"></a>

`MaxSigninSessionDuration`  <a name="cfn-iam-user-loginprofile-maxsigninsessionduration"></a>
The maximum duration (in seconds) of an AWS Sign-In session that uses this login profile (the user name and password).
This setting applies only to sessions created through OAuth-based flows (`signin:CreateOAuth2Token`). It does not affect AWS Management Console browser sessions or traditional STS sessions.
If no value is configured, the existing sign-in session behavior applies.
*Required*: No
*Type*: Integer
*Minimum*: `3600`
*Maximum*: `7776000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Password`  <a name="cfn-iam-user-loginprofile-password"></a>
The user's password.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PasswordResetRequired`  <a name="cfn-iam-user-loginprofile-passwordresetrequired"></a>
Specifies whether the user is required to set a new password on next sign-in.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## See also
<a name="aws-properties-iam-user-loginprofile--seealso"></a>
+ [LoginProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_LoginProfile.html) in the *AWS Identity and Access Management API Reference*
