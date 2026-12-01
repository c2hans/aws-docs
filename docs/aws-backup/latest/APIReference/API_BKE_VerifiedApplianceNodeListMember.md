---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_VerifiedApplianceNodeListMember.html
---

# VerifiedApplianceNodeListMember

Contains the management status of a verified appliance node.

## Contents
<a name="API_BKE_VerifiedApplianceNodeListMember_Contents"></a>

 ** NodeArn **   <a name="Backup-Type-BKE_VerifiedApplianceNodeListMember-NodeArn"></a>
The Amazon Resource Name (ARN) of the appliance node.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}`
Required: Yes

 ** NodeManagementStatus **   <a name="Backup-Type-BKE_VerifiedApplianceNodeListMember-NodeManagementStatus"></a>
The management status of the appliance node.
Type: String
Valid Values: `PENDING_VERIFICATION | PENDING_NODE_ADDITION | AVAILABLE | FAILED | UPDATING | DELETING | DELETED`
Required: Yes

## See Also
<a name="API_BKE_VerifiedApplianceNodeListMember_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/VerifiedApplianceNodeListMember)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/VerifiedApplianceNodeListMember)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/VerifiedApplianceNodeListMember)
