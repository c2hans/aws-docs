---
source_url: https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_NotificationFilter.html
---

# NotificationFilter

Criteria that choose which investigations post to an integration, by priority, source integration and triage outcome. A field that you omit doesn't filter.

## Contents
<a name="API_NotificationFilter_Contents"></a>

 ** excludedTriageOutcomes **   <a name="devopsagent-Type-NotificationFilter-excludedTriageOutcomes"></a>
The triage outcomes whose notices AWS DevOps Agent leaves out. `LINKED` leaves out notices that triage linked an incident to another investigation, and `SKIPPED` leaves out notices that triage skipped one. A left-out outcome also leaves out the later notice when the incident is unlinked, unskipped or canceled.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 2 items.
Valid Values: `LINKED | SKIPPED`
Required: No

 ** priorities **   <a name="devopsagent-Type-NotificationFilter-priorities"></a>
The investigation priorities that post to the integration. AWS DevOps Agent doesn't post updates about an investigation whose priority isn't in this list.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Valid Values: `CRITICAL | HIGH | MEDIUM | LOW | MINIMAL`
Required: No

 ** sourceAssociationIds **   <a name="devopsagent-Type-NotificationFilter-sourceAssociationIds"></a>
The IDs of the associations, in the same agent space, whose investigations post to the integration. An investigation's source is the integration that started it. An investigation without a source always matches. Valid only on Slack and Microsoft Teams associations.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9-]+`
Required: No

## See Also
<a name="API_NotificationFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/devops-agent-2026-01-01/NotificationFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/devops-agent-2026-01-01/NotificationFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/devops-agent-2026-01-01/NotificationFilter)
