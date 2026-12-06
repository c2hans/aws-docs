---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_UsageTarget.html
---

# UsageTarget

Where a certificate is used. It has exactly one member.

## Contents
<a name="API_UsageTarget_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Arn **   <a name="ACM-Type-UsageTarget-Arn"></a>
The ARN of the resource the certificate is attached to, such as a load balancer.
Type: String
Length Constraints: Minimum length of 11. Maximum length of 2048.
Pattern: `arn:[a-z0-9-]+:[a-z0-9-]+:[^:]*:[^:]*:.+`
Required: No

 ** ResourceIdentifier **   <a name="ACM-Type-UsageTarget-ResourceIdentifier"></a>
The type and identifier of a target that has no ARN.
Type: [ResourceIdentifier](API_ResourceIdentifier.md) object
Required: No

## See Also
<a name="API_UsageTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/UsageTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/UsageTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/UsageTarget)
