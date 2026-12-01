---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_OrganizationSummary.html
---

# OrganizationSummary

A summary of a multi-account assessment across an organization.

While the assessment is in progress, only `totalAccounts` and `evaluatedAccounts` are populated. When the assessment finishes, the remaining members are populated and `evaluatedAccounts` equals `totalAccounts`.

Not present for single-account assessments.

## Contents
<a name="API_OrganizationSummary_Contents"></a>

 ** evaluatedAccounts **   <a name="assurance-Type-OrganizationSummary-evaluatedAccounts"></a>
The number of evaluated member accounts, whether they completed or failed. Together with `totalAccounts`, this value shows assessment progress. Equals `totalAccounts` when the assessment finalizes.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** failedCount **   <a name="assurance-Type-OrganizationSummary-failedCount"></a>
The accounts whose score was exactly 0.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** failedRunCount **   <a name="assurance-Type-OrganizationSummary-failedRunCount"></a>
The accounts for which the assessment run failed before producing an outcome. These accounts are excluded from the score.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** lowestScoringAccounts **   <a name="assurance-Type-OrganizationSummary-lowestScoringAccounts"></a>
The lowest-scoring accounts, ascending by score, at most 5.
Type: Array of [AccountOutcome](API_AccountOutcome.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** notApplicableCount **   <a name="assurance-Type-OrganizationSummary-notApplicableCount"></a>
The accounts excluded from the score because the control did not apply (no in-scope resources).
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** partiallyPassedCount **   <a name="assurance-Type-OrganizationSummary-partiallyPassedCount"></a>
The accounts scoring strictly between 0 and 100.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** passedCount **   <a name="assurance-Type-OrganizationSummary-passedCount"></a>
The accounts whose score was exactly 100.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** totalAccounts **   <a name="assurance-Type-OrganizationSummary-totalAccounts"></a>
The total number of member accounts included in the assessment.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_OrganizationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/OrganizationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/OrganizationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/OrganizationSummary)
