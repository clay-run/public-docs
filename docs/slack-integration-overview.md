---
title: Slack integration
description: Team communication and collaboration platform boosting productivity
  with AI and integrations.
last_synced: 2026-04-26T01:40:41.499Z
---

# Slack integration

Team communication and collaboration platform boosting productivity with AI and integrations.

Slack is a communication platform that enables team collaboration through channels, direct messaging, and file sharing.

With this integration, you can retrieve Slack user information, send messages to public channels, private channels, and direct messages, and get channel member lists directly from Clay.

## **Enriching data with Slack**

1.  While in a Clay table, click `Add enrichment` and search for `Slack`.
2.  Under `Integrations`, select one of the Slack options.
3.  In the modal, you will be asked to `Select Slack account`.
    -   If you haven't already connected your Slack account, click `+ Add account` and go through authentication.

### `Action` Find Slack user by email

Use this action to find a Slack user based on their email address.

**Inputs**

-   **User email**

### `Action` Send message to channel

Use this action to send messages to Slack channels through a bot directly from Clay.

**Inputs**

-   **Bot name (Optional):** Specify the name of the bot that will post the message.
-   **Emoji (Optional)**
-   **Slack channel**: Select the Slack channel where you want to post the message. The dropdown shows only channels — public or private — where the Clay app has been added as a member. Adding Clay to your Slack workspace alone is not enough; Clay must be added to each channel individually for that channel to appear here. To add Clay to a channel: open the channel in Slack, click the channel name → **Integrations** → **Add apps**, search for **Clay**, and add it. Then click **Refresh fields** in Clay to see the channel in the dropdown. Alternatively, click the gear icon next to the **Slack channel** field, switch to **Text with tokens**, and paste the channel ID directly.
-   **Message (Optional):** The text body of the Slack notification (e.g., "A new lead has submitted a form"). Supports [Slack markdown](https://api.slack.com/reference/surfaces/formatting#basic-formatting).
-   **Form information (Optional):** Add structured form data to the message (e.g., "First Name → Kareem"). The form will be sorted alphabetically by field name.

> **Note:** Although both **Message** and **Form information** are displayed as optional in the UI, at least one of them must contain content for the action to run. Leaving both fields empty produces the error *"Missing input: You must include data for the person for this action to work."* Fill in the **Message** field with your notification text to resolve this.

#### Sending a direct message (DM)

The simplest way to send a Slack direct message to an individual user is the [Send message to DM](#action-send-message-to-dm) action, which accepts the recipient's email address or Slack user ID. You can also send a DM with the **Send message to channel** action:

1. In the **Slack channel** field, click the gear icon and switch to **Text with tokens** mode.
2. Enter the recipient's Slack User ID (for example, `U012AB3CD`). User IDs start with `U` — when passed as the channel value, Slack opens a DM with that user automatically.
3. To look up a user's Slack ID from their email address, add a **Find Slack user by email** action column and reference its result in the **Slack channel** field.
4. Run one row first to confirm the DM reaches the correct user, then run the full table.

#### Sending to a different Slack channel for each row

If your Clay table stores a Slack channel ID for each row (for example, each account or domain mapped to its own channel), the **Send message to channel** action can post each row's message to that row's channel:

1. In the **Slack channel** field, click the gear icon and switch to **Text with tokens** mode. The dropdown lists only channels the Clay app has been added to, so use **Text with tokens** to map channel IDs from a column.
2. Insert the column that holds the channel IDs (for example, `C04F8AWK44T`) into the **Slack channel** field.
3. Make sure the Clay app is a member of every private channel in that column — open each private channel in Slack and type `/invite @Clay`. Public channels don't need an invite as long as the optional `chat:write.public` scope was granted when you connected Slack (it's selected by default).
4. Run one row first to confirm the message arrives, then run the full table.

Slack delivery problems don't fail silently. If Slack rejects a message, that row's **Send message to channel** cell shows an error containing Slack's response, so you can spot delivery issues directly in the table. See [Slack errors when sending a message to a channel](#slack-errors-when-sending-a-message-to-a-channel) for what each error means.

### `Action` Send message to DM

Use the **Send message to DM** action to send a Slack direct message to an individual user, identified by their email address or Slack user ID. The message is sent by the Clay bot, so unlike **Send message to channel** there are no bot name or emoji inputs. Each run costs 1 credit.

**Inputs**

-   **Recipient identifier type:** Choose `Email address` (the default) or `Slack user ID`.
-   **Recipient:** The recipient's email address or Slack user ID (for example, `U0123456789`), matching the identifier type you selected. When you use an email address, Clay looks up the matching Slack user in your workspace.
-   **Message (Optional):** The text of the DM. Supports [Slack markdown](https://api.slack.com/reference/surfaces/formatting#basic-formatting).
-   **Form information (Optional):** Structured form data to include in the message (for example, "First Name → Kareem"), sorted alphabetically by field name.
-   **Thread message ID (Optional):** To reply in an existing thread, enter the parent message ID (for example, `1731427200.123456` or `p1731427200123456`) or a Slack message link. Leave it empty to send a new message.

The **Send message to DM** action needs at least one of **Message** or **Form information**. If both are empty, the action returns *"You must include a message, form information, or both."*

**Outputs**

-   `Was sent`, `Slack user ID`, `DM channel ID`, `Message ID`, `Thread message ID`, `Request ID`, and `Message text`.

If no Slack user in your workspace matches the email address, the **Send message to DM** cell shows `❌ User not found`, `Was sent` is false, and the credit is refunded.

### `Action` Find list of channel members

Use this action to retrieve a list of members from a specified Slack channel.

**Inputs**

-   **Slack channel**: Enter the name of the Slack channel (without the #) from which you want to retrieve members (e.g., "fun-and-random").

### `Action` Send for approval to Slack channel

Use this action to send a Slack message with **Approve** and **Deny** buttons to a channel. The Clay cell stays in a pending state until a team member clicks a button, then updates with their response.

**Inputs**

-   **Slack channel**: Select a channel from the dropdown. The dropdown lists only channels — public or private — where the Clay app has been added as a member. To add Clay to a channel: open the channel in Slack, click the channel name → **Integrations** → **Add apps**, search for **Clay**, and add it. Then click **Refresh fields** in Clay to see the channel in the dropdown. For a channel that isn't in the list, switch the input to text mode and enter the channel **ID** (for example, `C04F8AWK44T`) instead of the channel name. To find a channel's ID: right-click the channel name in Slack → **Copy link** — the ID (starting with `C`) appears at the end of the copied URL.
-   **Message**

> **Approval requests do not expire.** The Approve and Deny buttons in the Slack message remain active indefinitely — Clay sets no timeout on approval requests. A rep can approve or deny a request days or weeks after the alert was sent, and the Clay cell will update when they do.

### **Run settings**

-   **Auto-update**
-   **Only run if:** The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))

## Build a Slack-triggered enrichment workflow

Clay's Slack integration actions are outbound-only — Clay can send messages to Slack channels but cannot natively listen for or read Slack messages. To build a workflow where posting a professional profile URL in a Slack channel triggers Clay to enrich the contact and reply with their email and phone number, you need an automation tool like Zapier to act as the Slack listener.

**Plan requirement:** This workflow uses Clay's webhook source, which requires a **Growth plan or above**. See [Webhooks in Clay](webhook-integration-guide.md) for details.

The workflow has three stages:

1. **Zapier detects the profile URL** posted in your Slack channel and sends it to a Clay webhook.
2. **Clay enriches the contact** — finding their mobile phone number and work email using the profile URL.
3. **Clay posts the results** back to your Slack channel using the **Send message to channel** action.

### Step 1: Create a Clay webhook table

1. In your Clay workbook, click `+ Add` and select **Monitor webhook** as your table source.
2. Copy the webhook URL Clay generates. You'll paste this into Zapier in Step 4.

### Step 2: Add enrichment columns

Add enrichment columns that use the profile URL from the webhook payload as their input:

-   **Mobile phone**: Add a **ContactOut — Find Phone**, **LeadMagic — Find Mobile Number**, or **Findymail — Find Mobile** enrichment. Each accepts a professional profile URL as its only required input. Map the input to the column that holds the webhook's profile URL field.
-   **Work email**: Add a **Prospeo — Find Work Email** enrichment and map the **Professional URL** input to the profile URL column. Alternatively, use **ContactOut — Find Personal Email** if you prefer a personal email address.

### Step 3: Add a Send message to channel action

1. Add a **Send message to channel** enrichment column and connect your Slack account.
2. In the **Message** field, compose your reply using column references — for example: `*Email:* {{Work Email}} | *Phone:* {{Mobile Phone}}`.
3. Set an **Only run if** condition on this column so the message sends only after enrichment has completed — for example, `{{Work Email}} is not empty OR {{Mobile Phone}} is not empty`.

For message formatting syntax, see [Formatting Slack messages](#formatting-slack-messages).

### Step 4: Set up Zapier

1. In Zapier, create a new Zap with a **Slack — New Message Posted to Channel** trigger. Select the channel you want to monitor.
2. Add a **Filter** step to process only messages that contain a professional profile URL. Set the condition on **Message Text** to check that it contains the expected URL pattern for professional profiles.
3. Add a **Webhooks by Zapier — POST** action. Paste your Clay webhook URL and configure the JSON payload with the profile URL:

   ```json
   { "profile_url": "{{1. Message Text}}" }
   ```

4. Publish the Zap.

When a team member posts a professional profile URL in the monitored Slack channel, Zapier forwards it to Clay, Clay enriches the contact, and Clay sends the results back to the same channel.

## Permissions & security

When you connect Slack to Clay, Clay requests the following OAuth permissions from your Slack workspace:

**Required scopes** — always requested when connecting:

-   `channels:read` — View the list of public channels and their basic info (name, topic, member count).
-   `groups:read` — View basic info about private channels the Clay bot has been invited to.
-   `chat:write` — Send messages as the Clay bot.

**Optional scopes** — enabled by default, but you can decline them at the OAuth authorization screen:

-   `chat:write.customize` — Post messages with a custom bot name and profile picture. Used by the **Bot name** and **Emoji** inputs on the Send message action.
-   `chat:write.public` — Send messages to public channels the Clay bot has not explicitly joined.
-   `users:read` — Look up Slack users by their user ID.
-   `users:read.email` — Look up Slack users by email address. Required by the **Find Slack user by email** action.

Clay does **not** request access to message history, incoming direct messages, file uploads, or workspace administration settings. Clay does not store or harvest Slack data for its own purposes — these scopes are used solely to execute the actions you configure in your tables.

For full security documentation — including SOC 2 Type II reports, data handling practices, and breach notification policies — visit [trust.clay.com](https://trust.clay.com/).

## Using Markdown with Slack messages

You can add Markdown to any Slack message, either in the Slack integration itself or with the Formula feature.

> **Using column data in your message:** To include values from your table (such as a contact's name or a custom headline) in the **Message** field, use the variable picker in the input field to insert column references. Typing `{{column_name}}` as literal text will not resolve to column values — it will be sent as-is. Alternatively, compose your full message in a Formula column and map that column's output to the **Message** field (steps below).

1.  Click `+ Add column` in the table, then `Formula`.
2.  Write your message (find formatting guidance below).
3.  Go to your Slack message column and set the `Message` input to the message you created.

### Formatting Slack messages

**Text formatting**

-   **Bold:** Put asterisks  around your text.
-   _Italic:_ Use underscores `_` on both sides.
-   Strikethrough: Surround text with tildes `~`.

**Code & blockquotes**

-   Inline code: Wrap it in backticks \`\`\`.
-   Multi-line code block: Enclose the text in triple backticks \`\`\`\`\`.
-   Blockquote: Start the line with a `>` character.

**Lists**

-   **Numbered list:** Start each line with a number and a period.Example:
    1.  First item
    2.  Second item
-   **Bulleted list:** Slack doesn't support bullets directly, but you can use the character (`Option` + `8`) → •
-   Example:
-   • Item one
-   • Item two

**Mentions & notifications**

-   Mention a user: `<@USERID>`
    -   If you want to tag people, you would need their Slack UserID, so you would want to use the enrichment `Find Slack user by email`.
-   Notify everyone: `<!everyone>`
-   Notify active members here: `<!here>`
-   Notify a user group: `<!subteam^GROUPID>`

**Links**

-   Simply pasting a URL will create a clickable link.
-   To display custom link text: use angle brackets, the URL, a pipe `|`, then your text.
-   Example: `<https://clay.com|Explore Clay>` → [Explore Clay](https://clay.com/)

**Emoji**

-   Wrap the emoji name in colons.
-   Example: `:tada:` → 🎉

## Security and permissions

When you connect Slack to Clay, Clay requests a minimal set of OAuth permissions from your Slack workspace. These are scoped to what the integration actually needs — Clay does not request permissions to read message history or access files.

### Required scopes

These permissions are always requested and are required for Clay's Slack actions to function:

| Scope | What it allows |
|---|---|
| `channels:read` | View the list of public channels in your workspace |
| `groups:read` | View private channels the Clay bot has been invited to |
| `chat:write` | Send messages as the Clay bot |

### Optional scopes (enabled by default)

These permissions are requested by default but can be disabled during the connection flow if your security policy requires it:

| Scope | What it allows | Needed for |
|---|---|---|
| `chat:write.customize` | Set a custom display name and avatar per message | **Bot name** and **Emoji** inputs on Send message |
| `chat:write.public` | Send to public channels without the bot being a member first | Posting to channels the Clay bot hasn't joined |
| `users:read` | View basic profile information about workspace members | Find Slack user by email, Find list of channel members |
| `users:read.email` | View email addresses of workspace members | Find Slack user by email |

### What Clay cannot access

Clay's Slack connection does **not** include permissions to:

-   **Read message history** — no access to past messages in channels, group messages, or direct messages
-   **Read direct messages** — no access to DM history or incoming messages
-   **Read or upload files** — no file or attachment access
-   **Administer your workspace** — no admin-level or workspace-management permissions

Clay uses these permissions only to execute the workflows you configure. Clay does not harvest or store Slack data for its own purposes. For a comprehensive overview of Clay's security practices, see the [Clay Trust Center](https://trust.clay.com/).

## Troubleshooting

### New channels not appearing in the channel picker

Clay fetches your Slack channel list live each time you open the **Slack channel** dropdown, so newly created channels should appear automatically. If they still don't show up:

1. **Add the Clay app to the channel.** The Clay channel dropdown shows only channels — public or private — where the Clay app has been added as a member. Adding Clay to your Slack workspace alone is not sufficient; Clay must be added to each channel individually.
   - Open the channel in Slack, click the channel name → **Integrations** → **Add apps**, search for **Clay**, and add it. Then return to Clay and click **Refresh fields** in the action column.
   - Alternatively, type `/invite @Clay` in the channel's message box and press Enter, then return to Clay and refresh the channel dropdown.

2. **Reconnect your Slack integration** to get a fresh OAuth token. This resolves cases where the token has become stale or lost permissions:
   - Go to **Settings → Connections** in Clay.
   - Find **Slack** in your connections list.
   - Click the **...** menu next to your Slack account and select **Edit**.
   - Re-authenticate your Slack account.

3. **Verify that your Slack connection has the required OAuth scopes.** If you re-authenticate and are prompted for permissions, make sure you grant:
   - `channels:read` — lists public channels
   - `groups:read` — lists private channels the bot has been invited to
   - `chat:write` — sends messages as the Clay bot

### Slack errors when sending a message to a channel

When the **Send message to channel** action can't deliver a message, it does not fail silently: the cell for that row shows an error containing Slack's full response, for example `{"ok":false,"error":"channel_not_found"}`. Clay passes Slack's error through unchanged. The most common Slack errors are:

**`{"ok":false,"error":"channel_not_found"}`** — Slack can't find a channel the Clay bot has access to. Slack returns this same error for several different causes, so check each:

-   **Private channel the Clay bot hasn't been invited to.** Slack hides private channels from apps that aren't members, so the channel looks like it doesn't exist. Open the private channel in Slack and type `/invite @Clay`, or add the Clay app through the channel's **Integrations** → **Add apps** settings. The Clay bot must be a member of any private channel it posts to.
-   **Wrong channel ID.** A valid channel ID starts with `C` and looks like `C04F8AWK44T`. To find a channel's ID: right-click the channel name in Slack → **Copy link** — the ID is the final segment of the copied URL.
-   **Channel in a different Slack workspace.** The channel must belong to the Slack workspace connected to the Slack account selected in the action.

**`{"ok":false,"error":"not_in_channel"}`** — the channel is a public channel the Clay bot hasn't joined, and your Slack connection doesn't have the optional `chat:write.public` scope. Either add Clay to the channel (type `/invite @Clay` in the channel), or reconnect Slack in **Settings → Connections** and accept the `chat:write.public` scope.

**Missing channel ID.** If a row's **Slack channel** value is empty, the Slack message isn't attempted. The cell shows a missing input error — *"You must include a destination slack channel to send your notification to."* — rather than a Slack error.

> **Note for "Send for approval":** The **Send for approval to Slack channel** dropdown works the same way as **Send message to channel** — it lists public and private channels the Clay app has been added to. For a channel that isn't listed, switch the **Slack channel** input to text mode and enter the channel ID directly.

### My Slack workspace requires admin approval and the Slack Marketplace link shows an error

If your Slack workspace requires admin approval before installing apps, Slack's approval email will tell you to complete the installation from the Slack Marketplace. However, Clay connects to Slack through a direct OAuth flow — it does not install as a Slack Marketplace app. That Marketplace link is a dead end for Clay, and clicking it will show an error.

Once your Slack workspace admin has approved the Clay app, complete the connection from within Clay:

1. Go to **Settings → Connections** in Clay (or, in a table: **Add enrichment → search "Slack" → click + Add account**).
2. Click to connect Slack and authorize.
3. Since your admin already approved Clay, you won't be prompted for workspace approval again — it will connect straight through.

Make sure you are logged into your Slack workspace in the same browser when you do this.

### "You are not authorized to install Clay" even though my Slack admin approved Clay

If Slack shows *"You are not authorized to install Clay on [workspace name]"* and says Clay "is restricted for this workspace," even though your Slack admin has already approved the Clay app, check which Slack workspace the install page is using. The Slack authorization page opens in whichever Slack workspace your browser is currently signed into. That may not be the workspace where your admin approved Clay.

To connect the Slack workspace your admin approved:

1. In Clay, go to **Settings → Connections → + Create**, search for **Slack**, and select it.
2. Click **Add to Slack**.
3. On the Slack page that opens, check the workspace name in the top-right dropdown. If it isn't the workspace where Clay was approved, use the dropdown to switch to the correct workspace. If the correct workspace isn't listed, sign in to it on that page, or retry in a private/incognito browser window where you're signed into only that Slack workspace.
4. Click **Allow**. You'll return to Clay with your Slack account connected. If you were reconnecting an existing Slack account, Clay shows the confirmation *"[account name] account successfully updated"*.

### Clay vs. Clay Alerts Bot: two separate Slack apps

Clay uses two separate Slack apps. Each one needs its own approval from your Slack workspace admin:

| Slack app name | Used for | Where you connect it in Clay |
|---|---|---|
| **Clay** | Slack actions in your tables: **Send message to channel**, **Send for approval to Slack channel**, **Find Slack user by email**, **Find list of channel members**, and **Get channel ID from channel name** | **Settings → Connections → + Create → Slack**, or **Add enrichment → Slack → + Add account** in a table |
| **Clay Alerts Bot** | Workspace alerts sent to Slack (see [Table alerts](table-alerts.md)), including workflow run alerts where available | **Settings → Workspace → Notifications → Connect to Slack** (workspace admins only) |

Approving the **Clay** app in Slack doesn't approve **Clay Alerts Bot**. If you connect Slack from **Settings → Workspace → Notifications** and Slack shows *"You are not authorized to install Clay Alerts Bot"* with a message that it "is restricted for this workspace," your Slack admin has to approve **Clay Alerts Bot** as well. You only need Clay Alerts Bot if you want Clay's workspace alerts delivered to Slack. Slack actions in your tables need only the **Clay** app.

### Slack alerts say "Slack is not connected for this workspace" even though Slack shows in Connections

When you click **Connect** next to **Slack alerts** in a table's or workflow's alert notifications and Clay shows *"Slack is not connected for this workspace"*, your Clay workspace doesn't have the alerts Slack connection yet. A Slack account in **Settings → Connections** (even one marked **Connected** and **Default**) and the **Clay** app being installed in your Slack channel don't satisfy this. Those are used only for Slack actions in tables. Searching for "Clay Alerts Bot" in **Connect an account** also returns no results, because the alerts connection isn't managed from Connections.

To connect Slack for alerts:

1. In Clay, go to **Settings → Workspace** and scroll to the **Notifications** section. There is no separate **Alerts** page in Settings.
2. Click **Connect to Slack** and authorize the app in Slack. You must be a workspace admin in Clay. Other members see the button disabled with *"Only workspace admins can configure notifications. Contact your admin to set this up."*
3. After Slack redirects you back to the **Workspace** settings page, the section shows **Disconnect from Slack**, which confirms the connection.
4. Return to the table or workflow alerts, click **Connect** next to **Slack alerts**, and choose the channel.

Alerts for workflow runs (the **Notifications** button in a workflow's alerts panel) are currently in beta and may not be available in every workspace. Contact support if you don't see them.

### Bot name or Emoji inputs have no effect

If you've filled in the **Bot name** or **Emoji** fields but the Slack message still arrives under the default Clay bot name and avatar, your Slack connection is most likely missing the `chat:write.customize` scope.

**Why this happens:** The `chat:write.customize` scope is required for Slack to honor a custom bot name and icon per message. This scope is enabled by default when you first connect Slack to Clay — but if you chose reduced permissions during the OAuth flow, it may not have been granted. When the scope is absent, Slack silently sends the message with the default bot identity and ignores the values you set for **Bot name** and **Emoji**.

**To fix it:**

1. Go to **Settings → Connections** in Clay.
2. Find **Slack** in your connections list.
3. Click the **...** menu next to your Slack account and select **Edit**.
4. Re-authenticate your Slack account and make sure to accept the `chat:write.customize` scope when prompted.

After reconnecting with the scope in place, new runs of the **Send message to channel** action will use the custom bot name and emoji you specified.

### Getting an `account_inactive` error from Slack

If Clay returns an error like `{"ok":false,"error":"account_inactive"}` when running a Slack action (such as **Send message to channel** or **Send for approval to Slack channel**), this means the Clay bot user is no longer active in your Slack workspace. This most commonly happens when the Clay app has been uninstalled or deactivated in Slack — for example, by a workspace admin. If you can no longer find the Clay bot in Slack, that confirms the same root cause.

**Why reconnecting in Clay alone doesn't fix this:**
The reconnect flow in Clay starts a fresh OAuth authorization — it does not reuse any existing token. However, OAuth still requires the Clay app to be installed in your Slack workspace. If the app has been removed, even a fresh connection attempt will fail until the app is reinstalled on the Slack side.

**To resolve this:**
1. In Slack, go to **Settings & Administration → Manage Apps** and check whether the Clay app is still listed as installed.
2. If it was removed or restricted by a workspace admin, reinstall it from Slack. If you're not a Slack workspace admin, ask whoever manages apps in your workspace to reinstall the Clay app.
3. Once the Clay app is reinstalled, go to **Settings → Connections** in Clay and reconnect your Slack account.
4. Re-run your Slack action.

### Slack message text shows formatting characters as plain text

If your message content appears with raw formatting syntax — for example, `**Company Name**` displays literally as `**Company Name**` in Slack instead of rendering as bold text — the cause is a syntax mismatch between standard Markdown and Slack's formatting language.

**Why this happens:** Clay sends message text to Slack using Slack's own format, called mrkdwn. Standard Markdown and mrkdwn look similar but differ in important ways. The most common difference is bold text: standard Markdown uses double asterisks (`**bold**`), while Slack's mrkdwn uses a single asterisk on each side (`*bold*`). When you use standard Markdown syntax in a Slack message, Slack renders the literal characters as plain text rather than applying the formatting.

**To fix it:** Use Slack's mrkdwn syntax in your messages. See the [Formatting Slack messages](#formatting-slack-messages) section above for the full reference, or consult the [Slack formatting guide](https://api.slack.com/reference/surfaces/formatting#visual-styles) for the complete specification.
