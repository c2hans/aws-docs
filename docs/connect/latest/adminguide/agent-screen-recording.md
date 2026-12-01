---
source_url: https://docs.aws.amazon.com/connect/latest/adminguide/agent-screen-recording.html
---

# Set up and review agent screen recordings in Connect Customer

Connect Customer has two features that show the agent's desktop to supervisors. Supervisors use the features to train agents and to find problems in agent performance. The features also help with compliance.
+ **Live Screen Monitoring** – Shows the agent's desktop to a supervisor in real time. The supervisor sees the desktop during the contact.
+ **Post-Contact Screen Recording** – Records the agent's desktop during a contact. The supervisor sees the recording after the contact ends.

For example, a customer calls to get a refund. The agent Jane Doe answers the call. During the call, Connect Customer conversational analytics detects that the [customer sentiment](sentiment-scores.md) becomes negative. A [real-time alert](add-rules-for-alerts.md) tells the supervisor that Jane Doe possibly needs help.

With Live Screen Monitoring, the supervisor can help immediately, before the customer sentiment becomes worse. The supervisor starts Live Screen Monitoring for Jane Doe and finds the step where she cannot continue. Then the supervisor uses the internal communication channel to tell her the correct actions. Jane Doe completes the refund, and the customer gets better service.

With Post-Contact Screen Recording, the supervisor acts after the contact ends. The recording shows each step that Jane Doe did during the call. The supervisor finds the cause of the problem and uses the recording to train Jane Doe and other agents.

Both features use the same Connect Customer Client Application on the agent's device. An administrator installs the application one time. After the installation, only the setup of each feature is different. This section gives the instructions to install the application and to set up each feature.

**Topics**
+ [Connect Customer Client Application](amazon-connect-client-app.md)
+ [Live Screen Monitoring in Connect Customer](live-screen-monitoring.md)
+ [Post-Contact Screen Recording in Connect Customer](post-contact-screen-recording.md)
+ [Frequently asked questions about agent desktop monitoring in Connect Customer](faq-screenrecording.md)
