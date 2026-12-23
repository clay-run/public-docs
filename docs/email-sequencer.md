---
title: Email sequencer
description: Run outbound campaigns directly from your table.
last_synced: 2026-12-01T06:42:04.114Z
upstream_hash: 3d3db81ae3036812b3d4dc0b56f1ae7fff367acb652370008e4fdffc6f91fa96
---

# Email sequencer

Run outbound campaigns directly from your table.

Clay's email sequencer lets you run outbound email campaigns directly from your tables. This guide covers setup, campaign configuration, sending behavior, analytics, and troubleshooting tips.

## Before you begin

To run an email campaign in Clay, you need two things ready before creating the campaign.

**1. A table with work email addresses for your leads**

The campaign's lead list comes from a Clay table that has a column containing each contact's work email address. If you already have a CSV with contacts and emails, you can import it directly (see step 1 of [Create a new email sequence](#create-a-new-email-sequence)).

If you're starting from a list of companies and don't yet have individual contact emails, the typical path is:

1. Use the **[Find People](find-people-overview.md)** source to search for contacts at those companies — filter by job title, seniority level, or other criteria to find contacts matching your ideal customer profile.
2. Run the **[Work Email waterfall](work-email-waterfall.md)** enrichment on your people table to find and validate each contact's work email address.

Once your table has a populated email column, you're ready to create a campaign.

**2. A sender account connected and warmed up**

Campaigns send from a connected email account (Google Workspace, Microsoft Outlook, or SMTP). Newly connected accounts need to warm up before you can safely send cold email — the initial warmup phase typically takes **3 weeks**. The account's status shows **Warming** in `Sequencer → Email Accounts` during this phase and changes to **Ready** once warmup completes.

Connect and enable warmup on your sender account as early as possible so it's ready when you're ready to launch. See [buying email accounts](buying-email-accounts.md) if you need to add a dedicated sending address.

## Connecting Google Workspace via OAuth

**Note:** This setup requires Google Workspace admin access and only needs to be done once per domain. Changes can take up to 24 hours to apply.

1.  In Clay, go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Google OAuth`.
2.  Copy the Clay Sequencer Client ID from the `Search for Clay Sequencer` step in the modal.
3.  Go to your [Google Workspace Admin Panel](https://admin.google.com/) and navigate to `Security` → `API Controls` → `App Access Control`.
4.  Click `Configure new app`.
5.  Paste the Client ID into the search bar and click `Search`.
6.  Select `Clay Sequencer (Web)` from the results.
7.  Choose which org units should have access — either `All in [your org] (all users)` or specific org units — then click `Continue`.
8.  Select `Trusted` under Access to Google Data and click `Continue`.
    -   **Important:** You must choose `Trusted`, not `Specific Google Data`. Selecting `Specific Google Data` will not grant all the permissions Clay needs, and the access error will persist. Despite the name, `Trusted` only allows Clay to request Gmail-specific permissions (full email access, basic email settings, OpenID, and your profile) — it does **not** grant Clay access to Google Drive, Calendar, Docs, or any other Google service.
9.  Review the summary and click `Finish`.
10.  Back in Clay, click `Continue` in the modal, then click `Connect your Google account` and complete the OAuth sign-in.
    -   The modal asks **Is your Google Workspace already configured?** Choose `Yes, it's already set up` if your admin has already set Clay Sequencer to `Trusted`, or `No, I need to configure it now` to show the admin setup steps in the modal. Either choice takes you to the same Google sign-in step when you click `Continue`. See [Does choosing "Yes, it's already set up" skip the Google Workspace admin approval?](#does-choosing-yes-its-already-set-up-skip-the-google-workspace-admin-approval)

## Connecting Microsoft Outlook via OAuth

Unlike Google OAuth — where an admin must pre-configure the app in the Google Workspace Admin console before any user can connect — Microsoft admin consent can happen inline: the Clay connection modal displays an admin consent URL during the first Outlook setup, so the admin can approve from there without separately logging into an admin panel. If your Microsoft 365 / Entra tenant allows user-level consent, users may be able to connect without any admin step at all.

**To connect a Microsoft Outlook account:**

1.  In Clay, go to `Campaigns` → `Email Accounts` → `Add email accounts` → `Microsoft Outlook OAuth`. The modal displays a Microsoft admin consent URL.
2.  If your tenant requires admin approval for third-party apps, share this URL with your Microsoft 365 admin and have them approve before proceeding. If your tenant allows user consent, you can proceed directly.
3.  Once admin consent is granted (or if your tenant doesn't require it), complete the OAuth sign-in with your own Microsoft credentials — no admin account is needed for this step.

Admin consent only needs to be granted once per tenant.

**"Unverified app" warning:** If you see this warning during the OAuth sign-in flow, this is expected — click through it to proceed. It does not affect functionality.

**Granting consent via the Microsoft Entra Admin Center** (alternative to using the inline link):

1.  Go to the [Microsoft Entra Admin Center](https://entra.microsoft.com) and sign in with your Microsoft 365 admin account.
2.  Navigate to **Identity** → **Applications** → **Enterprise Applications** → **All applications**.
3.  Search for **Clay Sequencer – Smartlead** and click the app.
4.  In the left sidebar under **Security**, click **Permissions**.
5.  Click **Grant admin consent for [your tenant name]**. A popup will appear asking you to sign in and confirm — make sure popups are not blocked in your browser.

For the full list of permissions Clay requests when connecting a Microsoft account, see [What exact Microsoft permissions does sequencer require?](#what-exact-microsoft-permissions-does-sequencer-require).

## Create a new email sequence

1.  Start in a table that contains the lead emails you want to contact.
    -   If you haven't done this yet, click `Tools` → `Import` to add emails from a third party or CSV.
2.  Click `Tools` → `Exports` → `Create Clay email sequence`
    -   The `Sync lead data to sequence` column automatically pushes 10 rows from your parent table into the campaign to draft with
    -   Tip: You can customize the `Sync lead data to sequence` column to only send leads with an email address using `Only run if`.
3.  In the `Setup` tab, you can set:
    -   `Lead email address`: We automatically detect email address columns, but confirm this before proceeding.
    -   `Enable HTML`: Campaigns default to plaintext for better deliverability. Enable HTML if you want to use formatting features like fonts, bold text, and hyperlinks. This also unlocks advanced settings such as open tracking, click tracking, and unsubscribe links. **Important:** This choice is permanent once the campaign is launched — you cannot switch a campaign between plaintext and HTML after launch. If you need HTML features (such as images in sender signatures) in an existing plaintext campaign, create a new campaign and enable HTML before launching it.
4.  Under `Message sequence`, draft and customize your emails (up to 4 per campaign). Each follow-up step must be scheduled at least 1 day after the previous one, with a maximum of 10 days between any two steps. Sequences automatically stop when all emails are sent or when a lead replies (excluding out-of-office replies, which we detect and work around).
    -   Toggle `Preview` mode to see real data from your source table in the message template. When HTML is enabled, Preview also renders how your formatting will appear in the recipient's inbox — the message editor shows the content structure you've built, not the final rendered output, so use Preview to verify formatting before sending.
    -   Within each message, use `/` to access features such as:
        -   `Clean variable`: Reference synced lead data with safe fallbacks and optional formatting. When configuring a Clean variable, the **Fallback** field ("Simple text to display if variable is empty") is required — the variable will not save if left blank.
        -   `Sender variable`: Reference identifying information from the sending account
        -   `AI snippet`: Generate personalized copy for each lead automatically. After inserting an AI snippet via `/`, a snippet chip appears in your message. Click the chip to open the inline prompt editor — describe what the snippet should generate and reference lead data columns in your instructions (for example: *"Write a one-sentence opening based on [Company Domain] and [Job Title]"*). Toggle **Preview** to see the AI-generated output for your current preview lead in real time and refine the prompt as needed. The AI model is configured at the campaign level, not per snippet; if you need to control which AI model generates the copy, build the personalized content in a **Use AI** column in your source table and reference it as a `Clean variable` in the email template instead.
        -   `Spintax variable`: Choose a random value from a list
        -   `Rows from [Table]`: Directly reference synced data (Clean variables are recommended to handle empty values safely).
        -   (HTML only): If enabled, use hyperlinks, inline images, fonts, and rich text formatting.
5.  Go to `Settings` to add your email account:
    -   `Google OAuth` (recommended): Connect your Google Workspace account via OAuth.
        -   ⚠️ Note: You or your Google Workspace admin must authorize Clay Sequencer as a Trusted app for your domain before connecting. If you or a teammate sees **"Access blocked: clay.com has not completed the Google verification process" (Error 403: access_denied)** when connecting, follow [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth) for the required admin setup steps. Until this is done, all users in your domain will see this error.
    -   `Microsoft Outlook OAuth` (recommended): Connect your Outlook account via OAuth.
        -   ℹ️ Note: Unlike Google OAuth, no pre-configuration in a separate admin console is required — if your tenant needs admin approval, the Clay modal provides the admin consent URL inline during setup. See [Connecting Microsoft Outlook via OAuth](#connecting-microsoft-outlook-via-oauth) for the full steps.
    -   `SMTP`: Connect a single account via SMTP credentials directly. The form requires both SMTP settings (host, port, username, password) and IMAP settings (host, port) — Clay does not provide a built-in inbox, so your IMAP credentials must come from an existing IMAP-capable mailbox under your domain (such as Google Workspace, Microsoft 365, Zoho, or Fastmail). If your sending service is send-only (for example, SendGrid or another transactional email relay), you must pair it with a separate IMAP-enabled mailbox.
    -   `Bulk CSV upload`: Add multiple accounts at once by uploading a CSV. Download the example template from the modal and fill in the following eight columns for each account: `from_email`, `from_name`, `user_name`, `password`, `smtp_host`, `smtp_port`, `imap_host`, `imap_port`. For Google Workspace accounts, generate an app password for each account (Google Account → Security → 2-Step Verification → App passwords) and use it as the `password` value. **Note:** Bulk CSV upload uses SMTP/IMAP credentials — it does not work for Microsoft 365 / Outlook accounts unless your Microsoft 365 admin has enabled SMTP AUTH (disabled by default). If SMTP AUTH is not enabled, use `Microsoft Outlook OAuth` to connect those accounts instead — each account must be connected one at a time via OAuth.
    -   You can also [buy email accounts directly in Clay](https://university.clay.com/docs/buying-email-accounts) if you want to increase your sending capacity.
    -   After setup, you can:
        -   `Enable warmup`: Sends and receives automated emails from the linked account to build reputation. Each account uses a unique two-word keyphrase (e.g., `clever-rocket`) to identify warmup emails. Follow the in-app instructions to set up a label and filter to easily ignore warmup messages.
        -   `Edit warmup frequency`: Adjusts how many warmup emails an account sends per day (1–30). Available only while warmup is active — click the three-dot (⋯) menu next to the account and select **Edit warmup frequency**. You can also select multiple accounts with active warmup and update the frequency in bulk.
        -   `Restrict access`: Limit the account to your use only (e.g., for a personal business address). Otherwise, accounts are available to anyone with edit access in your workspace.
        -   `Update send limit`: Change the daily number of emails the account can send per day
        -   `Update sender variables`: Change the sender variable values for the account
    -   **Searching and bulk actions:** Use the **search bar** and **Filter** control in `Sender accounts` to quickly find accounts by email address or name. Filter by account type (Google OAuth, Outlook, or SMTP) or status (Ready, Warming, Not warming, or Auth error). Select multiple accounts to bulk-enable warmup or remove them from the campaign at once.
    -   **Assign sender account field to lead (optional):** To route each lead to a particular inbox, [map the sender email column](#why-was-my-campaign-email-sent-from-a-different-sender-account-than-i-expected) under `Sender accounts`. Audience segment campaigns use [Sender account assignment](#how-do-i-assign-each-lead-to-a-specific-sender-or-rep-in-a-campaign-built-from-an-audience-segment).
6.  Adjust your `Schedule settings`:
    -   `Timezone`: Select the timezone to send from (we recommend matching your prospects').
    -   `Days of the week`: Choose which days emails are sent.
    -   `Start/End times`: Set sending windows within the chosen timezone.
    -   `Min time between emails (min)`: Minimum gap between consecutive sends from a single account (3–30 minutes, Custom schedule only). Shorter gaps increase daily throughput; longer gaps improve deliverability.
    -   `Max new leads per day`: Caps the number of new leads contacted daily (in addition to account send limits). Defaults to 100,000 for every schedule type and accepts any whole number of 1 or more, with no upper limit. It limits new leads only, not follow-ups to leads already in the campaign. Your value is kept when you switch schedule types.
    -   `Campaign start date` (optional): Set a future launch date, or start immediately based on your settings.
7.  Explore `Advanced settings` if needed. The first three controls require HTML to be enabled:
    -   `Track email opens (Requires HTML)`: Track the number of recipients who open your emails using a tracking pixel.
    -   `Track link clicks (Requires HTML)`: Track link clicks automatically using URL redirects.
    -   `Enable unsubscribe link (Requires HTML)`: Add a link at the bottom of every email allowing the recipient to unsubscribe.
    -   `Pause leads at the same company on reply`: When a lead replies, automatically pause other leads with the same email domain. Off by default.
    -   `Webhooks` (table-based Sequencer v1 campaigns only): Send campaign events to your own webhook endpoint instead of the campaign events table — for example, to route Smartlead campaign events to a downstream tool. Click `Add webhook`, enter a `Webhook name` and `Webhook URL`, choose the `Event types` to send (Email sent, Email reply received, Email bounced, Lead unsubscribed, Lead category updated, Campaign status changed, Manual step reached, Email opened, Email link clicked), and click `Add webhook`. Events sent to a custom webhook won't appear in your campaign events table. Each event type can go to only one custom webhook, so event types another custom webhook already uses are greyed out. Deleting a custom webhook (`Delete webhook?` → `Delete`) can't be undone and returns its event types to the campaign events table. Workspace Admins and Members with edit access to the campaign's table can add or delete webhooks at any campaign status, including while the campaign is live. People-based (Sequencer v2) campaigns don't have a Webhooks setting.
8.  Go to `Leads` to preview the messages for all people in your campaign
    -   `Send test email` to verify your template looks right
    -   Click the `Pencil` icon to spot-edit a message for a specific lead

## Launching your campaign

Once all your settings are saved, you can launch your campaign. Launching a campaign does the following:

-   Emails begin sending according to your schedule, following deliverability best practices.
-   The `Analytics` tab shows campaign-level engagement metrics — including open rate and click-through rate — as totals across your entire campaign. While a campaign is active, the `Analytics` and `Activity` tabs refresh automatically every 30 seconds while you're viewing them, so new enrollments and events appear without reloading the page. For about 18 seconds after you launch or resume a campaign, the `Analytics` tab refreshes every 5 seconds. Once you load a second page of a list in the `Activity` tab, that list stops refreshing automatically so you keep your place.
-   The `Replies` tab shows you any incoming replies and lets you respond to them directly in Clay
-   Actions are consumed for each email sent (1 Action per lead, plus standard Action and Data Credit rates for any AI snippets used).
-   Your campaign becomes live, which means:
    -   Any new leads routed into the campaign will automatically be sequenced, enabling "always-on" campaigns for inbound routing.
    -   All campaign settings become locked, except custom `Webhooks` in Sequencer v1 campaigns, which you can still add or delete.
-   In Sequencer v2, campaign events are captured in the workspace-wide [campaign events table](#campaign-events-table). In table-based Sequencer v1 campaigns, events are captured in the campaign's own events table. If you route an event type to a custom webhook, those events go to the webhook instead of the table.

At any point, you can pause or end a campaign:

-   `Pause campaign`: Stops emails from sending and allows edits to message copy and campaign settings (but not change the number of messages in the sequence). You can relaunch later without being charged additional credits for previously sequenced leads.
-   `End campaign`: Permanently ends the campaign and freezes analytics. Use this option only when you're certain you won't need to sequence leads in the campaign again.

### Spam check

Clay runs the spam check when you click `Launch sequence`, not while you edit, so the sequence editor has no `Spam check` panel. Clay generates preview emails for up to 3 sample leads in each variant that receives leads, then checks those generated emails for spam triggers and repeated copy. A score of 80/100 or higher passes.

If the score is below 80/100, Clay shows `Your emails may land in spam` with the score and the top issues it found before the launch confirmation. A low score doesn't block launch: select `Continue to launch` to launch anyway. For every option in that window, see [Spam check at launch](https://university.clay.com/docs/launch-and-manage-a-campaign#spam-check-at-launch).

### Campaign events table

In Sequencer v2, campaign events are captured in a single **global events table** shared across all campaigns in your workspace — not a separate table per campaign. This table records key actions such as sends, bounces, and replies. Because it is a standard Clay table, you can build automations on top of it. Reply events may appear with a 15–30 minute delay.

**Accessing the events table:** Click the campaign name at the top of any campaign page and select **View events** from the dropdown. Each campaign gets its own view within the shared table, pre-filtered to that campaign's events. You can also click the **Events** button in the header of the Sequencer homepage — note that the homepage Events button shows events from segment-based (Audiences-powered) sequences only; for table-based campaigns, use **View events** from the campaign menu instead.

**Campaign-specific automation:** Because all campaigns share one events table, add an `Only run if` condition to your action columns and filter on the **Campaign ID** column to target automations at a single campaign's events — for example, routing replies from a specific campaign to a Slack channel or CRM.

**Using campaign events in another table (audience-based campaigns):** For audience-based campaigns, the workspace campaign events table doesn't appear in the table picker for `Lookup rows in other table` or `Lookup single row in other table`, and it has no table name you can search for — so you can't look it up from your leads or contacts table. To use campaign events (such as replies or opens) in another table, push them out of the campaign events table instead:

1.  Open the campaign events table from the **Events** button on the Sequencer homepage, or from **View events** in a campaign's name dropdown.
2.  Select **Tools > Export > Send table data** and choose the table you want event rows written to. See [Send table data](send-table-data.md).
3.  Add an `Only run if` condition on **Event type** (for example, `EMAIL_REPLY` or `EMAIL_OPEN`) or **Campaign ID** so only the events you need are sent.
4.  Turn on `Auto-run` for the column so new events are sent as they arrive.

The destination table is a regular Clay table, so you can reference it from other tables with `Lookup rows in other table` — for example, to find contacts who replied or opened two or more emails before syncing them to HubSpot. Because one campaign events table covers every campaign in your workspace, a single Send table data column handles events from all your audience-based campaigns; you don't need a separate setup per campaign. The campaign events table also includes an `Audience record` column that looks up each lead's Audiences r