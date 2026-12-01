---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologySummary.html
---

# OntologySummary

Identity, status, DEFAULT-version summary and type counts for one ontology, ordered by ontology ID. Doesn't include the template, which can be up to 2,000,000 characters. Call GetOntology for one ontology's detail.

## Contents
<a name="API_OntologySummary_Contents"></a>

 ** arn **   <a name="context-Type-OntologySummary-arn"></a>
The ARN of the ontology. Always present: every listed ontology is customer-owned, so its ARN includes the account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** id **   <a name="context-Type-OntologySummary-id"></a>
The ID of the ontology, assigned by AWS Context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** status **   <a name="context-Type-OntologySummary-status"></a>
The ontology's status. PUBLISHED for every ontology CreateOntology made.
Type: String
Valid Values: `DRAFT | PUBLISHED`
Required: Yes

 ** updatedAt **   <a name="context-Type-OntologySummary-updatedAt"></a>
When the ontology last changed. Equal to its creation time until the first update.
Type: Timestamp
Required: Yes

 ** defaultVersion **   <a name="context-Type-OntologySummary-defaultVersion"></a>
The current DEFAULT version. While an induced ontology is DRAFT, its version 1.0.0, which has an empty template and no source until you publish the ontology in the AWS Context console.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)`
Required: No

 ** description **   <a name="context-Type-OntologySummary-description"></a>
The description. Absent when the ontology has none.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `\P{Cc}*`
Required: No

 ** edgeTypeCount **   <a name="context-Type-OntologySummary-edgeTypeCount"></a>
Number of edge types in the DEFAULT version's template. Absent for an ontology created before counts were stored.
Type: Long
Required: No

 ** name **   <a name="context-Type-OntologySummary-name"></a>
The ontology's current display name. Present on every summary: only customer-owned ontologies are listed, and each has a name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\s\p{Cc}\p{Z}\p{Cf}](\P{Cc}*[^\s\p{Cc}\p{Z}\p{Cf}])?`
Required: No

 ** nodeTypeCount **   <a name="context-Type-OntologySummary-nodeTypeCount"></a>
Number of node types in the DEFAULT version's template. Absent for an ontology created before counts were stored.
Type: Long
Required: No

 ** ontologyInductionId **   <a name="context-Type-OntologySummary-ontologyInductionId"></a>
The induction that made the ontology. Absent for an ontology CreateOntology made.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:ontology-induction/)?oi-[a-z0-9]+(-[a-z0-9]+)*`
Required: No

 ** publishedAt **   <a name="context-Type-OntologySummary-publishedAt"></a>
When that version was published as the DEFAULT. Absent while the ontology is DRAFT: a DRAFT ontology stays a draft until you publish it in the AWS Context console.
Type: Timestamp
Required: No

## See Also
<a name="API_OntologySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologySummary)
