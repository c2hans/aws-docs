---
source_url: https://docs.aws.amazon.com/connect/latest/adminguide/set-up-live-screen-monitoring.html
---

# Set up Live Screen Monitoring in Connect Customer

This topic gives the steps to set up Live Screen Monitoring for a Connect Customer instance.

## Prerequisites
<a name="lsm-prerequisites"></a>
+ Each agent workstation has Windows based on the x86-64 architecture and the Connect Customer Client Application. For the installation instructions, see [Client installation instructions](amazon-connect-client-app.md#client-install).
+ The Connect Customer domains allowlist of the Connect Customer Client Application contains the domain of the instance. See [Guidelines for specifying your Connect Customer domains allowlist](amazon-connect-client-app.md#domain-allowlist-guidelines).
+ The agent's browser has the enterprise policy for local network access. See [Browser enterprise policy for local network access](sr-system-req.md#browser-enterprise-policy).
+ The agent keeps the Contact Control Panel (CCP) open in the browser.
+ The agent workstation can connect to the URLs for Client App authentication and for Live Screen Monitoring. The supervisor's browser can connect to the hosts for Live Screen Monitoring. See [URLs to add to your firewall allow list](sr-system-req.md#firewall-allowlist).
+ The supervisor's browser permits pop-up windows for the domain of the instance. If the browser blocks the pop-up window, the monitoring window does not open and the dashboard shows no message.

## Step 1: Assign the security profile permission
<a name="lsm-setup-step1"></a>

A supervisor must have the following **Analytics and Optimization** security profile permission to monitor an agent's screen:
+ **Live screen monitoring - Enable/Disable**: Lets a user see an agent's screen in real time.

The supervisor must also have access to a dashboard that has a table with real-time agent data.

The security profiles of the supervisor can limit access to users by tags or by agent hierarchy. Then the supervisor can monitor only the agents that those access controls permit.

For the steps to change a security profile, see [Update security profiles in Connect Customer](update-security-profiles.md).

## Step 2 (Optional): Save monitoring sessions to Amazon S3
<a name="lsm-setup-step2"></a>

Do this step to make Connect Customer save monitoring sessions to Amazon S3. The setting in this step does not turn Live Screen Monitoring on or off.

1. Open the Connect Customer console at [https://console.aws.amazon.com/connect/](https://console.aws.amazon.com/connect/).

1. Choose the instance alias.

1. In the navigation pane, choose **Data storage**. In the **Screen recording and live screen monitoring** section, choose **Edit**.

   If the section name is **Screen recordings**, the Live Screen Monitoring setting is not available for the instance.

1. Make sure that **Enable exporting screen recordings to S3** is selected. Make sure that the instance has an Amazon S3 bucket for screen recordings. For the bucket and encryption steps, see [Step 1: Enable screen recording for your instance](enable-sr.md#install-sr-step1).

1. In the **Live screen monitoring** section, select **Enable exporting live screen monitoring sessions to S3**.

   The **Live screen monitoring** section shows only while **Enable exporting screen recordings to S3** is selected.

1. Choose **Save**.

If an administrator clears **Enable exporting screen recordings to S3** and saves, the console also turns off the export of Live Screen Monitoring sessions.

Connect Customer saves the monitoring sessions in the same Amazon S3 bucket as screen recordings. If a KMS key is set for screen recordings, Connect Customer uses the same key. The object prefix is different. Connect Customer replaces the last folder of the screen recordings prefix with `LiveScreenMonitoring`. For example, `connect/{{instance-alias}}/ScreenRecordings` becomes `connect/{{instance-alias}}/LiveScreenMonitoring`. Bucket policies and lifecycle rules for the screen recordings prefix do not apply to this prefix.

When this setting is on and the flow of a monitored contact does not turn on screen recording, Connect Customer makes a screen recording of that contact. The recording shows the screen only for the time ranges in which a supervisor monitored the agent. The other parts of the recording are black.

If the setting is off, or if the instance has no Amazon S3 bucket for screen recordings, Connect Customer does not save the session. Live Screen Monitoring continues.

**Important**
Connect Customer does not apply rule-based redaction to a recording that Connect Customer makes only because of Live Screen Monitoring. The recording can show sensitive data that was on the agent's screen while a supervisor monitored the agent.
