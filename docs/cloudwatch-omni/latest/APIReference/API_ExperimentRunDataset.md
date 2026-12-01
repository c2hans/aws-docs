---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentRunDataset.html
---

# ExperimentRunDataset

The dataset a run tested. Runs of one experiment can test different datasets.

## Contents
<a name="API_ExperimentRunDataset_Contents"></a>

 ** source **   <a name="cloudwatchomni-Type-ExperimentRunDataset-source"></a>
Where the dataset comes from.
Type: String
Valid Values: `AGENTCORE | FILE | OTHER`
Required: Yes

 ** caseCount **   <a name="cloudwatchomni-Type-ExperimentRunDataset-caseCount"></a>
The number of cases the run will report. Cases that are never reported count as not run. Output only for hosted runs.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100000.
Required: No

 ** contentHash **   <a name="cloudwatchomni-Type-ExperimentRunDataset-contentHash"></a>
A SHA-256 hash of the dataset's content, in the form sha256:<64 hex digits>. Output only for hosted runs.
Type: String
Pattern: `sha256:[0-9a-f]{64}`
Required: No

 ** id **   <a name="cloudwatchomni-Type-ExperimentRunDataset-id"></a>
The ID of the dataset, from 1 to 256 characters. Required for AGENTCORE datasets. FILE and OTHER datasets require an id or a name (DATASET\_ID\_REQUIRED).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: No

 ** name **   <a name="cloudwatchomni-Type-ExperimentRunDataset-name"></a>
The name of the dataset, from 1 to 256 characters. FILE and OTHER datasets require an id or a name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

 ** version **   <a name="cloudwatchomni-Type-ExperimentRunDataset-version"></a>
The version of the dataset. For AGENTCORE datasets, a published version number. Required for hosted runs (FIELD\_REQUIRED without it), and DRAFT is rejected. Optional and informational for reported runs.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_ExperimentRunDataset_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentRunDataset)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentRunDataset)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentRunDataset)
