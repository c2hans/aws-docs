---
source_url: https://docs.aws.amazon.com/cases/latest/APIReference/Welcome.html
---

# Welcome
+  [Cases actions](https://docs.aws.amazon.com/connect/latest/APIReference/API_Operations_Amazon_Connect_Cases.html)
+  [Cases data types](https://docs.aws.amazon.com/connect/latest/APIReference/API_Types_Amazon_Connect_Cases.html)

With Connect Customer Cases, your agents can track and manage customer issues that require multiple interactions, follow-up tasks, and teams in your contact center. A case represents a customer issue. It records the issue, the steps and interactions taken to resolve the issue, and the outcome. For more information, see [Connect Customer Cases](https://docs.aws.amazon.com/connect/latest/adminguide/cases.html) in the *Connect Customer Administrator Guide*.

Some operations accept a name in place of an ID. You can use the name of a field, template, layout, or case rule, or the reference ID of a case. Cases finds the ID for the name before it checks permissions.

Cases checks permissions on the resource ID, not on the name. Your IAM policies and tag conditions apply the same way as when you send the ID. For example, to use a field by its name, you need permission on that field's ID.

This document was last published on December 19, 2026.
