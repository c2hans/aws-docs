---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyInductionSummary.html
---

# OntologyInductionSummary

One induction in a ListOntologyInductions page. Never carries the induced document.

## Contents
<a name="API_OntologyInductionSummary_Contents"></a>

 ** arn **   <a name="context-Type-OntologyInductionSummary-arn"></a>
The Amazon Resource Name (ARN) of the ontology induction.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:ontology-induction/oi-[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** createdAt **   <a name="context-Type-OntologyInductionSummary-createdAt"></a>
The date and time when the ontology induction was created.
Type: Timestamp
Required: Yes

 ** id **   <a name="context-Type-OntologyInductionSummary-id"></a>
The ID of the induction, assigned by AWS Context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:ontology-induction/)?oi-[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** status **   <a name="context-Type-OntologyInductionSummary-status"></a>
The status of the ontology induction: `INDUCING` while it runs, then `DRAFT` once it has created a draft ontology, or `FAILED`. An induction that CancelOntologyInduction stops is `CANCELLED`. `DRAFT`, `FAILED`, and `CANCELLED` are final.
Type: String
Valid Values: `INDUCING | DRAFT | FAILED | CANCELLED`
Required: Yes

 ** updatedAt **   <a name="context-Type-OntologyInductionSummary-updatedAt"></a>
The date and time when the ontology induction was last updated. Set when the induction is created, and updated on every change, such as a change of status.
Type: Timestamp
Required: Yes

 ** ontologyArn **   <a name="context-Type-OntologyInductionSummary-ontologyArn"></a>
The ARN of `ontologyId`. Present when it is.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/[a-z0-9]+(-[a-z0-9]+)*`
Required: No

 ** ontologyDescription **   <a name="context-Type-OntologyInductionSummary-ontologyDescription"></a>
The description the induction's ontology gets (`ontologyDescription`). Absent when there is none.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `\P{Cc}*`
Required: No

 ** ontologyId **   <a name="context-Type-OntologyInductionSummary-ontologyId"></a>
The ontology the induction created. Present exactly when the status is DRAFT: the ontology is created as DRAFT, in the same step that makes the induction DRAFT. Absent while INDUCING, and on a FAILED or CANCELLED induction, which never has an ontology.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: No

 ** ontologyName **   <a name="context-Type-OntologyInductionSummary-ontologyName"></a>
The name the induction's ontology gets, as StartOntologyInduction took it (`ontologyName`). Renaming the ontology in the AWS Context console does not change this value: GetOntology and ListOntologies return its current name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\s\p{Cc}\p{Z}\p{Cf}](\P{Cc}*[^\s\p{Cc}\p{Z}\p{Cf}])?`
Required: No

## See Also
<a name="API_OntologyInductionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyInductionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyInductionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyInductionSummary)
