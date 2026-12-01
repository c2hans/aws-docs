---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_AccessDecision.html
---

# AccessDecision

A principal's effective access on a resource.

## Contents
<a name="API_AccessDecision_Contents"></a>

 ** AuthorizedActions **   <a name="lakeformation-Type-AccessDecision-AuthorizedActions"></a>
The actions the principal is authorized to perform on the resource.
Type: Array of strings
Valid Values: `ALL | SELECT | ALTER | DROP | DELETE | INSERT | DESCRIBE | CREATE_DATABASE | CREATE_TABLE | DATA_LOCATION_ACCESS | CREATE_LF_TAG | ASSOCIATE | GRANT_WITH_LF_TAG_EXPRESSION | CREATE_LF_TAG_EXPRESSION | CREATE_CATALOG | SUPER_USER | EXECUTE`
Required: No

 ** ContributingGrants **   <a name="lakeformation-Type-AccessDecision-ContributingGrants"></a>
The permissions that contributed to the principal's access.
Type: Array of [AccessContribution](API_AccessContribution.md) objects
Required: No

 ** ContributingRLSPolicies **   <a name="lakeformation-Type-AccessDecision-ContributingRLSPolicies"></a>
The row-level security policies that filter the principal's rows.
Type: Array of [RLSContribution](API_RLSContribution.md) objects
Required: No

 ** Principal **   <a name="lakeformation-Type-AccessDecision-Principal"></a>
The principal.
Type: [DataLakePrincipal](API_DataLakePrincipal.md) object
Required: No

 ** SelectActionDetails **   <a name="lakeformation-Type-AccessDecision-SelectActionDetails"></a>
Details about the principal's `SELECT` access on the table.
Type: [SelectActionDetails](API_SelectActionDetails.md) object
Required: No

## See Also
<a name="API_AccessDecision_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/AccessDecision)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/AccessDecision)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/AccessDecision)
