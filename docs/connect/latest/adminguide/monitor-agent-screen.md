---
source_url: https://docs.aws.amazon.com/connect/latest/adminguide/monitor-agent-screen.html
---

# Monitor an agent's screen in real time in Connect Customer

This topic tells how a supervisor uses Live Screen Monitoring. Administrators can use this topic to train supervisors and to find the cause of a problem.

## Start Live Screen Monitoring
<a name="lsm-start-monitoring"></a>

1. In the Connect Customer admin website, the supervisor opens a dashboard that has a table with real-time agent data.

1. In the row of the agent, the supervisor chooses the Live Screen Monitoring icon next to the agent name. The icon shows a computer display. The tooltip of the icon is **Click to start monitoring this agent's screen**.

   The monitoring window opens as a separate browser window. The title of the window is **Live Screen Monitor**. The window shows **Connecting…**, then **Waiting for agent…**, and then **Live** with the agent's screen.

These rules apply to the icon:
+ The dashboard shows the icon only to a supervisor who has the **Live screen monitoring - Enable/Disable** security profile permission.
+ The icon is available only when the agent is on a contact.
+ The icon is not available in the supervisor's own row.
+ The icon starts only Live Screen Monitoring. It does not start voice monitoring or chat monitoring.

## Controls in the monitoring window
<a name="lsm-window-controls"></a>
+ **Stop monitoring** – Stops monitoring for this supervisor. The window closes after 3 seconds.
+ **Zoom in** and **Zoom out** – Change the zoom level in steps of 25 percent, from 50 percent to 300 percent.
+ Zoom level menu – Sets the zoom level to **Fit to window**, 50, 100, 150, 200, or 300 percent.
+ **Enter full screen** and **Exit full screen** – Change the window to and from full screen.
+ **Enable pan tool** and **Disable pan tool** – Turn the pan tool on and off. With the pan tool, the supervisor moves the agent's screen in the monitoring window.

## Limits
<a name="lsm-limits"></a>
+ A maximum of 2 supervisors can monitor the same agent at the same time.
+ A supervisor can monitor only 1 agent at a time. When the supervisor starts to monitor a second agent, monitoring of the first agent stops. If the second agent already has 2 supervisors, the start is refused and monitoring of the first agent continues.

## When a monitoring session stops
<a name="lsm-session-end"></a>

A monitoring session applies to the agent, not to one contact. These are the usual conditions that stop a monitoring session:
+ The supervisor chooses **Stop monitoring** or closes the monitoring window.
+ The agent has no more contacts.
+ The supervisor starts to monitor a different agent.
+ The monitoring window is hidden for more than 5 minutes. For example, the window is minimized or a different browser tab is in front.
+ The screen sharing of the agent stops. For example, the Connect Customer Client Application closes.
+ The connection of the agent or of the supervisor stops and does not come back in approximately 90 seconds.

When the last supervisor leaves the monitoring session, the session ends and the sharing of the agent's screen stops.

## Messages in the monitoring window
<a name="lsm-messages"></a>

| Message | Cause and action |
| --- | --- |
| You do not have permission to monitor this agent. | The supervisor does not have the security profile permission, or the access controls of the supervisor do not permit this agent. |
| This agent is already being monitored by the maximum number of supervisors. | The agent already has the maximum of 2 supervisors. |
| You can only monitor an agent while they're handling a live contact. Check that the agent is on a contact, then try again. | The agent is not on a contact. The window also shows this message when the service rejects the start request as not valid. |
| The agent is not connected. Check that the agent has their Contact Control Panel open and is handling a contact, then try again. | Make sure that the agent has the Contact Control Panel (CCP) open and is on a contact. Then try again. |
| Monitored agent is currently not connected. Please try again later or contact your IT admin. | The agent workstation did not join the session in approximately 30 seconds after the monitoring window connected. Make sure that the agent workstation has all the prerequisites in [Set up Live Screen Monitoring](set-up-live-screen-monitoring.md). |
| Screen capture has stopped. The agent may have closed the application or gone offline. | The screen sharing of the agent stopped. |
| The agent disconnected and did not reconnect. The session has ended. | The connection of the agent stopped and did not come back in approximately 90 seconds. |
| Your connection to the monitoring session was lost. Choose Retry to start monitoring again. | The connection of the supervisor stopped and did not come back in approximately 90 seconds. |
| You started monitoring another agent. This session has ended. | The supervisor started to monitor a different agent. |
| You were away from the monitoring page for more than 5 minutes. The session was ended automatically. | The monitoring window was hidden for more than 5 minutes. |
| Agent's contact ended. Monitoring session complete. | The agent has no more contacts. |

## Observer row on the Contact details page
<a name="lsm-observer-row"></a>

The recording timeline on the **Contact details** page can show an **Observer** row for a monitored contact. The row shows when the contact has a screen recording that the user can play, and the player shows the screen recording.

The row has one marker for each time range in which a supervisor monitored the screen. Each marker shows the name of the supervisor and the time range.
