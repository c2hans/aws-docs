---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_OwnerOrganizationPath.html
---

# OwnerOrganizationPath

The organization path of the account that owns an AMI, as it was when the AMI was created.

## Contents
<a name="API_OwnerOrganizationPath_Contents"></a>

 ** path **
The organization path, in the format of the `aws:PrincipalOrgPaths` condition key. The path starts with the organization ID and the root ID, followed by the organizational units (OUs) from the root down to the account's parent, for example `o-123/r-xxx/ou-def/ou-abc/`.
Type: String
Required: No

## See Also
<a name="API_OwnerOrganizationPath_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/OwnerOrganizationPath)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/OwnerOrganizationPath)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/OwnerOrganizationPath)
