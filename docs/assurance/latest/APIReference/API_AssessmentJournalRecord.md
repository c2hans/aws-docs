---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AssessmentJournalRecord.html
---

# AssessmentJournalRecord

A single journal or audit record produced during an assessment run.

## Contents
<a name="API_AssessmentJournalRecord_Contents"></a>

 ** recordId **   <a name="assurance-Type-AssessmentJournalRecord-recordId"></a>
The unique identifier of the journal record.
Type: String
Required: Yes

 ** content **   <a name="assurance-Type-AssessmentJournalRecord-content"></a>
The payload of the journal record.
Type: String
Required: No

 ** createdAt **   <a name="assurance-Type-AssessmentJournalRecord-createdAt"></a>
The timestamp when the record was created.
Type: Timestamp
Required: No

 ** invocationId **   <a name="assurance-Type-AssessmentJournalRecord-invocationId"></a>
The identifier of the agent invocation that produced the record.
Type: String
Required: No

 ** phase **   <a name="assurance-Type-AssessmentJournalRecord-phase"></a>
The assessment phase the record belongs to.
Type: String
Valid Values: `gathering_context | evaluating | auditor | finalising | needs_input | failed`
Required: No

 ** recordType **   <a name="assurance-Type-AssessmentJournalRecord-recordType"></a>
The kind of journal record.
Type: String
Valid Values: `phase_start | narrative | thinking | tool_start | tool_result | executed_scan_plan | error`
Required: No

## See Also
<a name="API_AssessmentJournalRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AssessmentJournalRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AssessmentJournalRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AssessmentJournalRecord)
