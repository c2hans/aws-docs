---
source_url: https://docs.aws.amazon.com/connect/latest/adminguide/post-contact-screen-recording.html
---

# Post-Contact Screen Recording in Connect Customer

Post-Contact Screen Recording records the agent's desktop during a contact. After the contact ends, supervisors who have the necessary permissions can see the recording. Administrators can use rule-based redaction to hide sensitive content in the recording.

Post-Contact Screen Recording uses the Connect Customer Client Application on the agent's device. For the installation instructions, see [Connect Customer Client Application](amazon-connect-client-app.md).

The following diagram shows the high-level components of Post-Contact Screen Recording. For a sequence diagram that shows the network calls between different components, see [Network requirements](sr-system-req.md#network-requirements).

![The screen recording flow.](https://docs.aws.amazon.com/connect/latest/adminguide/images/screen-recording-flow.png)

**Topics**
+ [Enable screen recording for your Connect Customer instance](enable-sr.md)
+ [Review agent screen recordings in the Connect Customer Client Application](review-screen-recordings.md)
+ [Rule-based redaction for agent screen recordings in Connect Customer](rule-based-redaction-screen-recording.md)
+ [Screen recording with Connect Customer Global Resiliency](screen-recording-global-resiliency.md)
+ [Use Amazon EventBridge events to track screen recording status](track-screen-recording-status.md)
