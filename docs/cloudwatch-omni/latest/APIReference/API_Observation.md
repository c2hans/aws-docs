---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_Observation.html
---

# Observation

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

An issue that Observations raises from correlated anomalies.

## Contents
<a name="API_Observation_Contents"></a>

 ** accountId **   <a name="cloudwatchomni-Type-Observation-accountId"></a>
The account the observation belongs to.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** anomalies **   <a name="cloudwatchomni-Type-Observation-anomalies"></a>
The identifiers of the anomalies this observation correlates. At most 100 are listed: when it correlates more, the 100 most recent.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: Yes

 ** createdAt **   <a name="cloudwatchomni-Type-Observation-createdAt"></a>
When the observation was created.
Type: Timestamp
Required: Yes

 ** observationId **   <a name="cloudwatchomni-Type-Observation-observationId"></a>
The unique identifier of the observation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** reasoning **   <a name="cloudwatchomni-Type-Observation-reasoning"></a>
The explanation of how the correlated anomalies led to this observation. It is either plain text, or a JSON array written as a string, where each element is an object with a statement and the anomalyIds that statement is based on, in the order of the explanation. It is the array form only if it parses as a JSON array of objects, each with a statement; any other value is plain text. The value can be empty.
Type: String
Required: Yes

 ** severity **   <a name="cloudwatchomni-Type-Observation-severity"></a>
The severity assigned to the observation.
Type: String
Valid Values: `LOW | MEDIUM | HIGH`
Required: Yes

 ** status **   <a name="cloudwatchomni-Type-Observation-status"></a>
The current status of the observation.
Type: String
Valid Values: `ACTIVE | INACTIVE`
Required: Yes

 ** summary **   <a name="cloudwatchomni-Type-Observation-summary"></a>
A human-readable summary of what was found.
Type: String
Required: Yes

 ** title **   <a name="cloudwatchomni-Type-Observation-title"></a>
A short human-readable headline for the observation.
Type: String
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-Observation-updatedAt"></a>
When the observation was last modified.
Type: Timestamp
Required: Yes

 ** affectedNodes **   <a name="cloudwatchomni-Type-Observation-affectedNodes"></a>
The nodes this observation affects.
Type: Array of [ObservationNode](API_ObservationNode.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** relatedChanges **   <a name="cloudwatchomni-Type-Observation-relatedChanges"></a>
The changes that the observation cites as related, oldest first. A change tied to more than one node appears once for each node, with the same changeId. At most 50 are listed: when the observation cites more, the 50 oldest. Absent when it cites none.
Type: Array of [RelatedChange](API_RelatedChange.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

## See Also
<a name="API_Observation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/Observation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/Observation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/Observation)
