---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_MaxRulesUpdate.html
---

# MaxRulesUpdate

Describes the status and requested value of an update to the maximum number of inbound or outbound rules (`MaxRules`) for a security group.

## Contents
<a name="API_MaxRulesUpdate_Contents"></a>

 ** message **
The reason that the update failed. This value is present only if the status is `modify-failed`.
Type: String
Required: No

 ** status **
The status of the update can be one of the following:
+  `modify-in-progress`: The update is in progress.
+  `modify-complete`: The update succeeded.
+  `modify-failed`: The update failed. For the reason, see `message`.
Type: String
Valid Values: `modify-in-progress | modify-complete | modify-failed`
Required: No

 ** value **
The requested `MaxRules` value. This value isn't present if the update removes `MaxRules` from the security group, or if you set `MaxRules` when you created the security group.
Type: Integer
Required: No

## See Also
<a name="API_MaxRulesUpdate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/MaxRulesUpdate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/MaxRulesUpdate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/MaxRulesUpdate)
