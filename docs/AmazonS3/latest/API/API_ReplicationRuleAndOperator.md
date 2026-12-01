---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_ReplicationRuleAndOperator.html
---

# ReplicationRuleAndOperator

A container for specifying rule filters. The filters determine the subset of objects to which the rule applies. This element is required only if you specify more than one filter.

For example:
+ If you specify both a `Prefix` and a `Tag` filter, wrap these filters in an `And` tag.
+ If you specify a filter based on multiple tags, wrap the `Tag` elements in an `And` tag.

## Contents
<a name="API_ReplicationRuleAndOperator_Contents"></a>

 ** Not **   <a name="AmazonS3-Type-ReplicationRuleAndOperator-Not"></a>
A container for specifying filters that exclude matching objects from the replication rule.
Type: [ReplicationRuleNotOperator](API_ReplicationRuleNotOperator.md) data type
Required: No

 ** Prefix **   <a name="AmazonS3-Type-ReplicationRuleAndOperator-Prefix"></a>
An object key name prefix that identifies the subset of objects to which the rule applies.
Type: String
Required: No

 ** Tags **   <a name="AmazonS3-Type-ReplicationRuleAndOperator-Tags"></a>
An array of tags containing key and value pairs.
Type: Array of [Tag](API_Tag.md) data types
Required: No

## See Also
<a name="API_ReplicationRuleAndOperator_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3-2006-03-01/ReplicationRuleAndOperator)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3-2006-03-01/ReplicationRuleAndOperator)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3-2006-03-01/ReplicationRuleAndOperator)
