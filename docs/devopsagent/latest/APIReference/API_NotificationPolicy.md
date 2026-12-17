---
source_url: https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_NotificationPolicy.html
---

# NotificationPolicy

Controls the notifications that AWS DevOps Agent posts to an integration: whether it posts, and which investigations it posts. An association without a notification policy receives every notification.

## Contents
<a name="API_NotificationPolicy_Contents"></a>

 ** delivery **   <a name="devopsagent-Type-NotificationPolicy-delivery"></a>
Whether AWS DevOps Agent posts notifications to the integration. `DISABLED` stops investigation updates, mitigation updates, custom agent notifications and triage notices. If you omit this field, notifications are on.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** filter **   <a name="devopsagent-Type-NotificationPolicy-filter"></a>
Chooses which investigations post to the integration. A post goes to the integration only when it matches every field that you set. If you omit this field, every investigation posts. The filter doesn't apply to custom agent notifications.
Type: [NotificationFilter](API_NotificationFilter.md) object
Required: No

## See Also
<a name="API_NotificationPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/devops-agent-2026-01-01/NotificationPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/devops-agent-2026-01-01/NotificationPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/devops-agent-2026-01-01/NotificationPolicy)
