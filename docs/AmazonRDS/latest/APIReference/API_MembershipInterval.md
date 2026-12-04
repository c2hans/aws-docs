---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_MembershipInterval.html
---

# MembershipInterval

The time interval during which a DB cluster was a member of a DB cluster group.

## Contents
<a name="API_MembershipInterval_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** End **
The time when the DB cluster left the DB cluster group. This element is absent if the DB cluster is still a member.
Type: Timestamp
Required: No

 ** Start **
The time when the DB cluster joined the DB cluster group.
Type: Timestamp
Required: No

## See Also
<a name="API_MembershipInterval_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/MembershipInterval)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/MembershipInterval)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/MembershipInterval)
