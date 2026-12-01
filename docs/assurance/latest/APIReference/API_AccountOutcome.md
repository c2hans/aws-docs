---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AccountOutcome.html
---

# AccountOutcome

The scored outcome of one member account in an organization assessment. Use it to find the accounts that need remediation.

## Contents
<a name="API_AccountOutcome_Contents"></a>

 ** accountId **   <a name="assurance-Type-AccountOutcome-accountId"></a>
The AWS account the outcome belongs to.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** findingsSummary **   <a name="assurance-Type-AccountOutcome-findingsSummary"></a>
A summary of the findings.
Type: String
Required: No

 ** outcomePercentage **   <a name="assurance-Type-AccountOutcome-outcomePercentage"></a>
The per-account compliance score.
Type: Float
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_AccountOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AccountOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AccountOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AccountOutcome)
