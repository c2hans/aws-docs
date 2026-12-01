---
source_url: https://docs.aws.amazon.com/connect/latest/adminguide/live-screen-monitoring.html
---

# Live Screen Monitoring in Connect Customer

Live Screen Monitoring shows the agent's desktop to a supervisor in real time. The supervisor sees the desktop during the contact. Live Screen Monitoring sends no sound. The supervisor cannot control the agent workstation.

**Important**
Currently, Live Screen Monitoring is available only on Windows.
Recordings of Live Screen Monitoring sessions do not support [rule-based redaction](rule-based-redaction-screen-recording.md).

Live Screen Monitoring uses the Connect Customer Client Application on the agent workstation. For the installation instructions, see [Connect Customer Client Application](amazon-connect-client-app.md).

**Topics**
+ [How Live Screen Monitoring works](#lsm-how-it-works)
+ [Specifications](#lsm-specifications)
+ [Set up Live Screen Monitoring in Connect Customer](set-up-live-screen-monitoring.md)
+ [Monitor an agent's screen in real time in Connect Customer](monitor-agent-screen.md)

## How Live Screen Monitoring works
<a name="lsm-how-it-works"></a>

1. The supervisor chooses the Live Screen Monitoring icon for an agent in a dashboard table that shows real-time agent data.

1. Connect Customer sends a start signal to the Contact Control Panel (CCP) page in the agent's browser.

1. The CCP page sends the signal to the Connect Customer Client Application on the agent workstation through a local connection.

1. The Connect Customer Client Application captures the agent's desktop and sends it to the monitoring window of the supervisor.

1. The monitoring session stops when the supervisor stops it, or when the agent has no more contacts.

## Specifications
<a name="lsm-specifications"></a>

| Item | Value |
| --- | --- |
| Agent workstation | Windows based on the x86-64 architecture, with the Connect Customer Client Application. Live Screen Monitoring does not support Chrome OS. |
| Captured area | The full desktop, with all monitors together |
| Maximum size | 3840 x 2160 pixels for all monitors together |
| Frame rate | 5 to 6 frames per second |
| Sound | None |
| Supervisors for one agent | A maximum of 2 at the same time |
| Agents for one supervisor | 1 at a time |
| Contact channels | Not limited to a contact channel. The agent must be on a contact. |
