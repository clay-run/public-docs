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
    -   **Assign sender account field to lead (optional):** At the bottom of the `Sender accounts` tab, you can optionally map a column to assign a specific sending account to each lead. When this field is set, Clay uses the email address in that column as the sender for each lead — that address must match one of the sender accounts already configured in the campaign. If the mapped column contains an email that is not a configured sender account, that lead's row in the `Sync lead data to sequence` column will fail with a validation error when it runs. Leads where the column is blank (no value) are distributed evenly across all configured sender accounts. If you are not deliberately routing leads to specific senders, leave this field empty. Campaigns built from an Audience segment use the **Sender account assignment** setting instead — see [How do I assign each lead to a specific sender or rep in a campaign built from an Audience segment?](#how-do-i-assign-each-lead-to-a-specific-sender-or-rep-in-a-campaign-built-from-an-audience-segment)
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

The **Spam check** panel in the sequence editor's right sidebar scores your message copy on a 0–100 scale and highlights phrases or patterns that commonly trigger spam filters. The panel label shows your score as a badge — green for `good`, yellow for `fair`, and red for `poor` — and expands automatically when your score is `fair` or `poor`. Before launching, open the panel to review any flagged issues and revise your copy to improve deliverability.

When you click **Launch**, Clay shows a pre-launch warning for any sequence scoring `fair` or `poor`, prompting you to review the flagged issues before proceeding.

For A/B test campaigns, each variant is scored independently. The sidebar shows a separate score badge for each variant (labeled A, B, etc.), and the pre-launch warning identifies which variant needs attention — for example, "Variant A is likely to be flagged as spam."

### Campaign events table

In Sequencer v2, campaign events are captured in a single **global events table** shared across all campaigns in your workspace — not a separate table per campaign. This table records key actions such as sends, bounces, and replies. Because it is a standard Clay table, you can build automations on top of it. Reply events may appear with a 15–30 minute delay.

**Accessing the events table:** Click the campaign name at the top of any campaign page and select **View events** from the dropdown. Each campaign gets its own view within the shared table, pre-filtered to that campaign's events. You can also click the **Events** button in the header of the Sequencer homepage — note that the homepage Events button shows events from segment-based (Audiences-powered) sequences only; for table-based campaigns, use **View events** from the campaign menu instead.

**Campaign-specific automation:** Because all campaigns share one events table, add an `Only run if` condition to your action columns and filter on the **Campaign ID** column to target automations at a single campaign's events — for example, routing replies from a specific campaign to a Slack channel or CRM.

**Using campaign events in another table (audience-based campaigns):** For audience-based campaigns, the workspace campaign events table doesn't appear in the table picker for `Lookup rows in other table` or `Lookup single row in other table`, and it has no table name you can search for — so you can't look it up from your leads or contacts table. To use campaign events (such as replies or opens) in another table, push them out of the campaign events table instead:

1.  Open the campaign events table from the **Events** button on the Sequencer homepage, or from **View events** in a campaign's name dropdown.
2.  Select **Tools > Export > Send table data** and choose the table you want event rows written to. See [Send table data](send-table-data.md).
3.  Add an `Only run if` condition on **Event type** (for example, `EMAIL_REPLY` or `EMAIL_OPEN`) or **Campaign ID** so only the events you need are sent.
4.  Turn on `Auto-run` for the column so new events are sent as they arrive.

The destination table is a regular Clay table, so you can reference it from other tables with `Lookup rows in other table` — for example, to find contacts who replied or opened two or more emails before syncing them to HubSpot. Because one campaign events table covers every campaign in your workspace, a single Send table data column handles events from all your audience-based campaigns; you don't need a separate setup per campaign. The campaign events table also includes an `Audience record` column that looks up each lead's Audiences record from the Audience ID. Table-based campaigns create their own events table in the workbook, which you can select directly in `Lookup rows in other table`.

**Campaign events table row limit:** The campaign events table keeps up to 10,000 rows for your whole workspace. Once it passes that limit, the oldest rows are removed automatically to make room for new events, so send events to another table (or your CRM) with `Auto-run` on if you need a long-term record.

Special sequencer enrichments available in the table include:

-   `Reply to lead in campaign`: Automate responses to any email reply event using a pre-built HTML template, AI-generated snippet, or booking link.
-   `Pause lead in campaign`: This can be called from any Clay table to pause a lead on an incoming event (e.g. event signup, or if the recipient filled in a form).
-   `Add email to blocklist`: Stop an email address from receiving emails across all campaigns in your workspace — including any campaigns that address is currently active in.
-   `Forward lead email in campaign`: Route an email thread from the global inbox to any email address — including addresses outside Clay (recipients do not need a Clay seat). Map Campaign ID and Lead ID from the event row, set Recipient email addresses to the column holding the target inbox, and add a run condition so it only fires on `EMAIL_REPLY` events. When using Clay-purchased SmartSender accounts, add the **Get rep data** enrichment to the campaign events table — it looks up the rep assigned to each sending account and returns their email as `repEmail`. Map that output to Recipient email addresses to route each reply directly to the recruiter's inbox without building a column on your leads table. Rep assignment is available for SmartSender accounts only — for sending accounts you connected through Outlook or Google OAuth, see [Why does Get rep email show "No rep assigned" for my Outlook or Google sending accounts?](#why-does-get-rep-email-show-no-rep-assigned-for-my-outlook-or-google-sending-accounts).

## Managing leads in campaigns

The `Leads` tab in your campaign lists every lead synced into it, along with a `Lead status` column showing where each lead sits in the sequence. What you can do to an individual lead depends on whether the campaign has launched yet.

### Removing a lead before launch

While a campaign is still a draft, you can take leads out of it completely:

1.  Go to the `Leads` tab in your campaign.
2.  Hover over the lead's row and click the three-dot (⋮) menu on the right.
3.  Select `Remove from campaign`.

To remove several leads at once, select them and click `Remove [n] leads from campaign`.

**Note:** Removal is immediate — there is no confirmation step, and it can't be undone. Leads are only removed from the campaign; their rows stay in the source table they were synced from.

### Pausing a lead in a launched campaign

After a campaign launches, `Remove from campaign` is no longer offered. Pause the lead instead:

1.  Go to the `Leads` tab in your campaign.
2.  Hover over the lead's row and click the three-dot (⋮) menu on the right.
3.  Select `Pause lead`.

Pausing stops further emails to that lead while the rest of the campaign keeps running, and the same menu shows `Resume lead` once a lead is paused. To act on several leads at once, select them and click `Pause [n] leads` or `Resume [n] leads` — that button is disabled when your selection mixes active, paused, and completed leads.

The same menu also offers `Show in leads table`, which opens the lead's row in the table it was synced from, and `Send test email`.

### Lead statuses

The `Lead status` column is populated by the sequencing provider behind the campaign, so leads don't carry a status until the campaign launches and they're handed off — there's no separate "pending launch" state to look for. Once sequencing begins, the values you'll see are `STARTED`, `INPROGRESS`, `PAUSED`, `COMPLETED`, `STOPPED`, and `BLOCKED`.

## Managing campaigns

You can view and manage all campaigns from the **Sequencer** tab in the left sidebar, under **Orchestration**. If you're looking for a "Campaigns" tab and can't find it, it was renamed to **Sequencer** — your campaigns are all still there. This view summarizes every campaign in your workspace and shows you the workbook it belongs to.

In the Sequencer homepage, you can access the `Global inbox` which centralizes replies across all campaigns, giving you one place to review and manage every response. `Global analytics` shows you how all of your campaigns are performing. On Launch, Growth, and Enterprise plans, the **Events** button opens the workspace-wide [campaign events table](#campaign-events-table) for Audiences-powered sequences. Filter by **Campaign ID** to view events or build automations for a specific campaign.

Check out the `Email accounts` tab to manage your fleet of sender accounts and the `Blocklist` tab to add or remove entries on your workspace's global blocklist.

To remove multiple entries from your global blocklist at once:

1.  Go to **Sequencer** in the left sidebar and click the `Blocklist` tab.
2.  Check the box next to each entry you want to remove — or click the header checkbox to select every entry that matches your current search and type filters. Clay shows how many entries you have selected, for example `3 of 40 selected`.
3.  Click **Remove from blocklist**.
4.  Confirm in the dialog (titled, for example, `Remove 3 entries?`). The removed entries disappear from the blocklist.

To remove a single entry, open the `...` menu on its row and click **Delete**. Removing blocklist entries is available to workspace members who can create resources.

To duplicate a campaign — for example, to reuse your message sequence and settings for a new persona or messaging variant — open the campaign you want to copy and click its name in the breadcrumb at the top. Select **Duplicate campaign** from the dropdown. Clay creates a new draft campaign named "<original name> (copy)" with the same message sequence, settings, and AI context, then opens it immediately for editing.

To delete multiple draft campaigns at once, hover over any campaign row to reveal a checkbox on its left edge, then check each row you want to remove — or click the header checkbox to select all visible rows. Shift+click a row to extend your selection to a contiguous range. With campaigns selected, click **Actions** → **Bulk Delete**. Only delete-eligible campaigns are deleted: draft V2 people campaigns are permanently deleted, and draft V1 table campaigns you have permission to delete are moved to Trash. The confirmation dialog shows how many selected campaigns are eligible and how many will be skipped. The checkbox controls are available to workspace members who can create resources.

## Best practices

The golden rule of outreach: send emails the way you'd want to receive them. Your ultimate goal is to land in the prospect's main inbox—if your message goes to Spam or Promotions, it's unlikely to be read. Deliverability (your ability to reach that primary inbox) depends on both the quality of your messaging and the way you send it.

📖 For a deeper dive, check out [Za-zu's Cold Email Handbook](https://za-zu.com/docs/handbook/intro).

Key practices to follow:

-   Don't spam. Spam is high-volume, low-quality, and generic. Instead, use Clay to research leads at scale and send hyper-targeted, personalized offers.
-   Don't deceive. Tricks may get you a click once, but they damage trust. Instead, be upfront about your value and what you're offering.
-   Send plaintext for cold outreach. Bold text, fonts, inline images, and hyperlinks rely on HTML, which ESPs often block to fight phishing. Unless you already have an email history with the recipient, stick to plaintext.
-   Warm up your inbox. ESPs flag sudden spikes in email volume as suspicious. Gradual inbox warmup builds trust and reputation before you scale.
-   Vary your copy. Avoid sending the same message repeatedly. Use AI, Spintax, and lead-specific variables to keep your outreach fresh and personal.
-   Mimic human sending patterns. Pace emails as if each were written individually—spread them throughout the day (e.g., one every 10 minutes) with some randomness, rather than blasting them all at once.

## FAQs

### What if I already have a Smartlead account? Can I use my API key?

Our sequencer is powered by Smartlead, but everything runs on Clay credits. You don't need a Smartlead account, and you can't use an existing Smartlead API key with the sequencer. If you have a key, you can still use it with our in-table enrichments.

### Why does my campaign only show 10 leads after launching?

When a campaign is created, the `Sync lead data to sequence` column pushes 10 rows so you can preview and configure your messages. After launching, the rest of your source table is not pushed automatically. To add all remaining rows, open your source table (the table where you created the campaign — not the campaign events table) and run the `Sync lead data to sequence` column manually — click the run button in the column header.

### Why did my campaign stop sending before reaching all my leads?

The daily send limit is set at the **email account level**, not per campaign. If you have multiple active campaigns using the same email account, they all share that account's daily sending budget.

**Example:** If your email account has a limit of 20 emails per day and you're running two campaigns from the same account, those 20 sends are distributed across both campaigns — not 20 per campaign. Once the account's daily limit is reached, sending pauses for that account until the next sending window.

To increase your total daily sending capacity:
-   **Add more email accounts** — each additional account has its own independent daily budget. With two accounts you can send up to twice as many emails per day.
-   **Increase the send limit** on an existing account — open the campaign's `Sender accounts` tab, click the three-dot (⋯) menu next to the account, and select `Update send limit`.

Keep in mind that sending high volumes of cold email from a single inbox puts your domain at risk. Starting near the default (20 emails/day) and scaling by adding accounts rather than increasing individual limits is safer for deliverability.

### Why are my emails queued up but not sending yet?

Several factors work together to pace delivery over multiple days rather than sending all at once:

-   **Daily send caps**: Each sender account has a configurable daily sending limit. Once an account reaches that limit, it pauses and resumes only when the next sending window opens (typically the next day). If most of your sender accounts are already at their daily limit when new leads are added, those emails won't go out until the following day.
-   **Sending window**: Your campaign's schedule settings restrict when emails can go out (timezone, start/end times, and days of the week). A narrow window — like 9 AM to 5 PM in one timezone — caps how many emails can be sent per day across all accounts.
-   **Multiple campaigns sharing sender accounts**: If the same sender accounts are used across multiple active campaigns, all those campaigns share the same daily sending budget. Adding leads to a new campaign doesn't create additional capacity — it competes for the same pool.

**To speed up delivery, you can:**

-   **Increase the send limit on existing accounts** — open the campaign's `Sender accounts` tab, click the three-dot (⋯) menu next to the account, and select `Update send limit`. Keep in mind that raising individual limits aggressively can hurt deliverability; adding more accounts is generally safer for long-term inbox health.
-   **Add more sender accounts** — each additional account has its own independent daily budget.
-   **Widen your sending window** — a broader time range gives more hours per day for sends to go out.

If all your sender accounts have hit their daily limit, the campaign resumes automatically when the next sending window opens.

### How often does a segment-based campaign enroll new segment members?

A Sequencer campaign that uses an Audiences segment as its lead source does not enroll new segment members continuously. It enrolls them in the following ways:

-   **When you launch or resume the campaign:** Clay runs an enrollment pass right away and enrolls every eligible member currently in the segment.
-   **During the first hour after you launch or resume:** a one-time catch-up run enrolls members who join the segment in that hour, once Audiences next refreshes the segment.
-   **After that first hour:** the campaign runs its enrollment once every 24 hours. New segment members wait until that daily run to be enrolled.

The 24-hour enrollment interval doesn't depend on your plan. There is no campaign setting to change it or to turn on continuous enrollment.

**Pausing and resuming resets the daily run.** The daily enrollment run doesn't happen at a fixed time of day. Pausing a segment-based campaign cancels the scheduled run. Resuming the campaign starts a new enrollment pass right away, and the next daily run is scheduled about 24 hours after that pass. If you pause and resume a campaign often, the daily run keeps moving later.

**Example:** a table adds one new person to your segment every morning at 07:00, and you resume the campaign at 09:40. That morning's person is enrolled at 09:40 by the enrollment pass that runs on resume. The next morning's person joins at 07:00 and is enrolled by the daily run at about 09:40, roughly 2 hours and 40 minutes later.

**To enroll new members soon after they join the segment:** resume the campaign once, shortly after the time your new members usually land in the segment. Then leave the campaign running, without pausing it, so the daily run keeps landing at that time.

### What does "provider_rejected" mean when a lead fails to enroll?

A lead shows the `provider_rejected` failure reason when the sending provider behind the Sequencer refuses to add that lead to the campaign. In the campaign, the lead shows this message: "We couldn't add this lead to the campaign. The email may be invalid, on a blocklist or suppression list, or the assigned sender account isn't connected. Check the address and sender account, then re-enroll."

Clay doesn't store or show the provider's original rejection message, so Clay support can't look up a more specific reason after the enrollment attempt. To fix a `provider_rejected` lead:

1.  Check that the lead's email address is valid.
2.  Check that the address isn't on your [Global Blocklist](#what-happens-if-i-manually-add-a-lead-to-the-global-blocklist-while-theyre-already-in-an-active-campaign) or a suppression list.
3.  Check that the sender account assigned to the lead is connected.
4.  Re-enroll the lead.
### How many email accounts can I connect to Clay Sequencer?

There is no limit on the number of **self-connected accounts** (Google Workspace OAuth, Microsoft Outlook OAuth, or SMTP) you can add to the sequencer. Each account has its own independent daily sending budget, so your total daily sending capacity scales with the number of accounts you connect.

For **accounts purchased through Clay** (SmartSenders, currently in beta on Growth and Enterprise plans), each domain supports up to 5 email accounts. See [Buying email accounts](buying-email-accounts.md) for details.

For guidance on how many inboxes to connect to hit your target daily send volume, see [How many emails can I send per day?](#how-many-emails-can-i-send-per-day-and-is-the-sequencer-right-for-large-volume-campaigns)

### How many emails can I send per day, and is the sequencer right for large-volume campaigns?

The daily send limit is set at the **email account level** and varies by account type:

-   **Self-connected accounts** (Google Workspace OAuth, Microsoft Outlook OAuth, or SMTP) default to 20 emails per day and can be adjusted from 10 to 500. Go to your campaign's `Sender accounts` tab, click the three-dot (⋯) menu next to an account, and select `Update send limit`.
-   **SmartSenders accounts** purchased through Clay (currently in beta; available on Growth and Enterprise plans) have a maximum of 30 emails per day. Newly provisioned accounts start at a lower send limit and can be increased up to 30 via `Update send limit`. See [Buying email accounts](buying-email-accounts.md).

Total daily throughput scales with the number of connected accounts — each account has its own independent daily budget.

To estimate how many inboxes you need, divide your target daily send count by 20–30 — the recommended per-inbox range for cold outreach. For example, to send 200–300 emails per day, connect roughly 8–15 inboxes, each sending 20–30 emails per day. While self-connected accounts can technically be raised up to 500 emails per day, distributing volume across multiple inboxes at 20–30 each is safer for long-term deliverability than maxing out a single inbox. If you are adding new inboxes to increase capacity, [warm them up first](#what-is-email-account-warmup) — warmup typically takes 3 weeks before a new account reaches full sending capacity.

Clay's sequencer is built for **targeted, personalized sales outbound** — high-quality sequences to well-researched lists. For very large-scale sends (e.g., 1M+ contacts), a dedicated bulk or marketing email platform is generally a better fit for delivery volume. Clay works well as the enrichment and list-building layer in that setup.

### Does Clay limit how many emails go to the same company or domain per day?

No — Clay's email sequencer has no daily cap on how many emails go to recipients at the same company or the same recipient email domain. This applies to both self-connected accounts and SmartSenders accounts purchased through Clay. The only daily sending caps are set **per email account (inbox)** — the value you set with `Update send limit` for that inbox.

**Example:** If an inbox has a limit of 30 emails per day and every eligible lead queued for it works at the same company (for example, `@jpmorgan.com`), the inbox can use all 30 of its daily sends on contacts at that company. Some other sales engagement tools cap sends per target company per day; Clay's sequencer does not.

To stop emailing other contacts at a company once someone there replies, use the `Pause leads at the same company on reply` campaign setting. When this setting is on and a lead replies, Clay pauses the other leads in that same campaign who share the replying lead's email domain. The setting is configured per campaign, is off by default, and does not pause leads in your other campaigns.

### Why is the expected campaign completion time so long?

The campaign completion estimate shown at the top of Schedule settings (**Expected to finish in N days**, or **Expected time to complete campaign** in table-based campaigns) estimates how many days it will take to reach all leads based on your sending window, per-account limits, schedule, and **Max new leads per day** setting. The estimate uses whichever is lower: what your sender accounts can send per day, or your **Max new leads per day** value.

The biggest lever is the **Min time between emails (min)** setting (Custom schedule only). It controls the minimum gap between consecutive sends from a single sender account, which caps that account's maximum daily output:

**Max sends per sender per day ≈ sending window (minutes) ÷ min time between emails (minutes)**

For example: an 08:00 AM–07:00 PM window is 660 minutes. With the minimum set to 20 minutes, each sender account can send at most 33 emails per day. At that rate, reaching 1,000 leads with one sender account takes roughly 30+ weekdays.

To shorten the estimated time:
-   **Lower the min time between emails** — a smaller gap increases daily sends per account. Shorter intervals can raise spam risk; the [Best practices](#best-practices) section recommends pacing sends throughout the day.
-   **Add more sender accounts** — each account adds its own independent daily capacity.
-   **Increase the account send limit** — in `Sender accounts`, click the three-dot (⋯) menu next to an account and select `Update send limit`.
-   **Raise Max new leads per day** — if this value is lower than what your sender accounts can send per day, it caps how many new leads are contacted each day and lengthens the estimate.

### How do I set my sequence's sending pace to "as fast as possible" (ASAP)?

In the new sequence page — the one with the `Sequence`, `Sender accounts`, `Analytics`, `Activity`, and `Replies` tabs — there is no separate `Settings` tab like in legacy sequences. The sequence's schedule and sending pace live in the **Settings** modal, which you open from the sequence name menu. The new sequence page is currently in beta and may not be enabled for your workspace yet; contact support if you don't see it.

To set the sending pace to as fast as possible:

1.  Open the sequence.
2.  Click the sequence name at the top left (next to the status badge, such as `Draft`) to open the dropdown menu.
3.  Select **Settings**.
4.  In the **Schedule type** field, choose **As fast as possible**. Clay describes this option as: *"Send emails 24/7 as soon as possible based on email account limits. Recommended for inbound or transactional use cases only."*
5.  Save your changes.

The **Schedule type** field has three options:

-   **As fast as possible**: Sends all 7 days, 00:00–23:59, with a 3-minute minimum between emails from each sender account.
-   **Optimized for deliverability**: Sends Monday–Friday, 9:00–17:00, with a 20-minute minimum between emails from each sender account.
-   **Custom schedule**: You choose the days, start and end times, timezone, min time between emails (3–30 minutes), and an optional start date.

**As fast as possible still respects each sender account's daily send limit.** Once an inbox reaches its limit, it stops sending until the next day. To send more emails per day, raise the limit on each inbox: go to the `Sender accounts` tab, click the three-dot (⋯) menu next to the account, select `Update send limit`, and enter a value in the **Limit** field (10 to 500 emails per day for self-connected accounts; up to 30 for SmartSenders accounts). The send limit belongs to the email account, so it applies across every sequence that uses that inbox — not just this one. Repeat this for each sender account in the sequence.

For cold outreach, a fast schedule and high per-inbox limits can hurt deliverability — see [Best practices](#best-practices) and [How many emails can I send per day](#how-many-emails-can-i-send-per-day-and-is-the-sequencer-right-for-large-volume-campaigns).

### My "Sync lead data to sequence" column is showing a warning. What does it mean?

This usually means the Clay table that the column points to was deleted. Hover over the warning icon to confirm — the error reads *"Destination table was deleted. Please either restore that table from the trash, or create a new Send table data column."*

To fix it, open `Trash` from the bottom-left of your workspace sidebar, find the deleted table, and click `Restore`. The column will reconnect once the table is back.

If the table was permanently deleted from Trash and can't be recovered, create a new campaign: click `Tools` → `Exports` → `Create Clay email sequence` in your source table.

Deleting a campaign through the column header's settings (the **Delete campaign** option) is permanent — it removes the campaign from the sending platform and all associated columns with no recovery option.

### Why does a lead in my campaign show "This lead could not be sequenced" or "missing the following required inputs"?

In your campaign's `Leads` tab, a warning icon next to a lead means the email sequencer didn't add that lead to the sequence. Hover over the warning icon to see why. The tooltip can show one or both of these messages:

-   **"This lead could not be sequenced."** — Clay tried to add the lead to the campaign, but the lead wasn't added.
-   **"This lead is missing the following required inputs: …"** — one or more variables used in your campaign's message sequence are empty for this lead. The message lists each missing input by name, for example `Follow-Up Email 2 Body` or `Third Follow-Up Email Subject`.

**What counts as a required input:** Every variable you insert into the subject or body of any email step in the `Message sequence` — including every follow-up step — is required for every lead. A value that is empty or contains only spaces counts as missing. Clean variables are the exception: they aren't treated as required inputs, because the campaign uses their Fallback text when the value is empty. A lead with a missing required input is skipped and isn't sequenced; the other leads in the campaign continue normally.

**Why a lead shows missing inputs even though the columns in my table are filled in:** The campaign checks each lead's data as it was when the `Sync leads to campaign` column in your source table last synced that lead — not the live values in your source table. If you filled in, regenerated, or renamed columns after the leads were synced, the campaign still has the old values until you sync again. Renamed columns cause the same warning: if a step in your message sequence still references the old column (for example, `Follow-Up Email 2 Body`) but your copy now lives in a new column (for example, `Follow-Up Email 2 Body (Cleaned)`), the campaign keeps flagging the old input as missing.

**To fix missing required inputs on campaign leads:**

1.  Open the campaign's `Message sequence` and check that the variables in every step, including each follow-up, point to the columns that hold your final email copy. Update any variable that references an old or renamed column. If the campaign is live, pause it before editing the message sequence (see [Why can't I see or edit the Message sequence section?](#why-cant-i-see-or-edit-the-message-sequence-section)).
2.  In your source table, re-run the `Sync leads to campaign` column for the affected rows so the current values reach the campaign.
3.  Go back to the campaign's `Leads` tab and hover over the warning icon again. If the warning is gone, the lead is ready to be sequenced.
4.  If the warning is still there after the sync, re-run the `Validate lead input` column and then the `Add lead to campaign` column for those leads in the table behind the campaign. Depending on that table's auto-run settings, these columns may not re-run on their own after a sync.

### I updated my campaign, but the changes didn't save.

Be sure to press `Save settings` after making edits. Note: deleting a campaign step saves immediately without requiring a manual save click—all other edits require pressing `Save settings`.

If you added or edited a **Clean variable** and it is not appearing in your message, check that the **Fallback** field ("Simple text to display if variable is empty") is filled in — this field is required, and the variable will not save if left blank.

### What does "Fix these sections to launch: Messages" mean when I click Launch campaign?

When you click `Launch campaign`, Clay checks that each part of the campaign is complete. If anything is missing, a toast appears that starts with "Fix these sections to launch:" and lists every section that needs attention, separated by commas — for example, "Fix these sections to launch: Messages" or "Fix these sections to launch: Messages, Sender accounts".

The following table lists each section name that can appear in the "Fix these sections to launch" toast and what you need to fix for it:

| Section in the toast | Why the campaign can't launch |
|---|---|
| `Messages` | The message sequence has no messages, or the first message is set up as a reply to an existing email thread. The first message in a sequence must start a new email thread. |
| `Leads` | No `Lead email address` column is selected in the campaign setup. |
| `Sender accounts` | No sender accounts are selected for the campaign. |
| `Schedule settings` | No timezone is selected, no sending days are selected, the start time is not earlier than the end time, or `Min time between emails (min)` is outside 3–30 minutes. |
| `Advanced settings` | HTML is enabled and the unsubscribe link is turned on, but the unsubscribe text is empty. |

**Messages made entirely of variables can launch.** The `Messages` check does not require typed text in the message editor. A message whose subject is only a variable (such as an `email_subject` column from your lead data) and whose body is only a variable (such as an `email_body` column) passes the check — you don't need to add a placeholder line or static text to launch a fully personalized campaign.

If your first message is drafted and saved and the toast still lists `Messages`, contact Clay support and include the campaign URL.

### Why doesn't my Claygent or AI column appear as a variable in the email template?

Claygent (web research AI) columns store their output as a structured object with multiple sub-fields — Response, Reasoning, Confidence, Steps Taken, and others. Even if the column appears in the email template's variable picker, its value renders as raw JSON rather than the clean text you want. To get just the response text as a usable personalization variable, extract it to a standalone plain-text column first.

To use the AI output as a personalization variable in your message sequence:

1. In your source table, click a populated cell in the Claygent column to open the cell details panel.
2. Hover over the **Response** value — an **Add to column** button appears.
3. Click **Add to column** and give the new column a name (for example, "First Name").
4. Re-run the `Sync lead data to sequence` column in your source table so the new column's data is pushed to the campaign.
5. Open the campaign's **Message sequence**, type `/` where you want the personalization, select **Clean variable**, and pick the new column from the list.

**Editing a live campaign:** If your campaign is already running, you must pause it before changing the message template — open the campaign's `Setup` tab and click **Pause**. Make your edits to the message sequence, then relaunch the campaign.

### Why is a source table column showing under a different name in the campaign variable picker?

The campaign variable picker shows columns using the labels assigned in the **Sync lead data to sequence** column's field mapping — not necessarily the original column names in your source table. When you set up the mapping, each selected field has an editable label. If a field's label was left as the default placeholder ("New Column") or was manually renamed to something else, the variable picker shows that label instead of the source column name.

For example, if your source table has a "First Name" column but its label was set to "New Column" during mapping setup, the variable picker lists it as "New Column" — not "First Name."

**To fix this:**

1. In your source table, click the **Sync lead data to sequence** column header and select **Edit column**.
2. In the field mapping section, find the field showing the unexpected name.
3. Click the edit icon next to it and update the label to the name you expect to see in the variable picker (for example, "First Name").
4. Click **Save**, then re-run the `Sync lead data to sequence` column to push the updated label to the campaign.
5. If you already referenced the old label as a variable in your message template, update those variable references in the campaign's **Message sequence** to use the corrected name.

### Can I delete or remove an email step from a launched campaign?

No — once a campaign has launched, the number of email steps in the sequence is locked. You cannot add, remove, or reorder steps even while the campaign is paused. Pausing a campaign only allows you to edit message copy, senders, schedule, and other settings.

To run a shorter sequence, create a new campaign with just the emails you want. You can include up to 4 messages per campaign.

### Can I switch my campaign from plaintext to HTML (or vice versa) after launching?

No. The plaintext or HTML mode you choose in the campaign `Setup` tab is locked when the campaign launches and cannot be changed afterward. The `Enable HTML` toggle can only be changed while a campaign is still a draft — once the campaign leaves draft, the toggle is disabled in the campaign's settings, including while the campaign is paused.

To use HTML features — including images in sender signatures, bold text, or hyperlinks — create a new campaign and enable HTML in the **Setup** tab before launching it. Your sender account and signature settings carry over automatically and do not need to be recreated.

### Can I attach files (such as a PDF or image) to Sequencer campaign emails?

No. Clay's email sequencer can't send file attachments — PDFs, PNGs, or any other files — with campaign emails. Each email step is sent as a subject line and message body only, and this applies to every sender account type, including Google OAuth, Microsoft Outlook OAuth, and SMTP accounts.

To share a file with your leads, host it somewhere they can open it (for example, a file-sharing or document link) and include the link in your message. Hyperlinks require HTML to be enabled in the campaign `Setup` tab before launch; in plaintext campaigns, paste the full URL into the message instead.

The files you can add in a campaign are used only as context for AI drafting — they aren't sent to leads as attachments.
### Why am I not seeing email opens or clicks in my campaign?

Email open and link click tracking is off by default in Clay's email sequencer. A campaign only records opens and clicks if tracking was turned on in the campaign's settings, under **Email format**:

-   `Enable HTML`: New campaigns send plaintext, so this toggle is off by default.
-   `Track email opens`: Tracks opens with a tracking pixel. Off by default and requires HTML.
-   `Track link clicks`: Tracks clicks with URL redirects. Off by default and requires HTML.

If `Enable HTML` is off, the `Track email opens` and `Track link clicks` toggles are disabled, and the campaign doesn't record any open or click events. In that case, the campaign's `Activity` tab shows no results when you set the `Email type` filter to `Opened` or `Clicked` (the other `Email type` options are `Sent`, `Replied`, `Bounced`, and `Unsubscribed`), and the `Analytics` tab has no opens or clicks to report.

To check a campaign's tracking settings, open the campaign's settings and look at the **Email format** section.

### Can I turn on open or click tracking after my campaign has launched?

It depends on whether the campaign was launched with HTML enabled:

-   **HTML was enabled before launch:** Pause the campaign, turn on `Track email opens` or `Track link clicks` in the **Email format** section of the campaign's settings, save, and relaunch the campaign. While a campaign is paused, you can also change its schedule settings and enrollment settings such as `Pause leads at the same company on reply`.
-   **HTML was off at launch (plaintext campaign):** You can't turn on open or click tracking for this campaign. Tracking requires HTML, and `Enable HTML` can only be changed while a campaign is a draft — the toggle stays disabled after launch, even if you pause the campaign. To track opens and clicks, create a new campaign (or use **Duplicate campaign** to copy this one into a new draft), turn on `Enable HTML` and the tracking toggles, and then launch it.

Keep in mind that HTML can hurt deliverability for cold outbound — see [Best practices](#best-practices).

### Why can't I see or edit the Message sequence section?

If your campaign is active, all settings — including the Message sequence — are locked. To make edits, open the campaign's `Setup` tab and click `Pause`. Once paused, you can edit message copy and campaign settings. Note that you cannot change the total number of messages while paused — to add or remove messages, end the campaign and create a new one.

### Why is the three-dot menu on my campaign messages greyed out after pausing?

If you've paused a campaign but the options to add or remove messages are still greyed out, it's because structural changes — adding or removing steps — are disabled once a campaign moves past draft status. Pausing only re-enables edits to message copy and campaign settings; it does not restore the ability to add or remove messages from the sequence.

**To add follow-up messages:** Create a new campaign and set up your full sequence — including all follow-up messages — from the start. You can include up to 4 messages per campaign.

### Which plans include the Clay email sequencer?

The Clay email sequencer (Sequencer) is available on the Launch plan or higher, including Growth and Enterprise. It's also available during the 14-day free trial. The Clay email sequencer is **not** included on the Free plan.

### Why do I see "upgrade your plan" when I open the Sequencer on the Free plan?

If your workspace is on the Free plan, clicking **Sequencer** in the left sidebar (or choosing **Create Clay email sequence** from a table's export options) opens an upgrade prompt instead of the Sequencer. This is expected — the Clay email sequencer isn't included on the Free plan, so the prompt doesn't mean something is wrong with your account. This also applies if your 14-day trial has ended and your workspace has moved to the Free plan.

To use the Clay email sequencer, upgrade to the Launch plan or higher: click your profile picture in the top-right corner, select `Settings`, go to `Plans & billing`, and click `Switch plan`. See [Plans & billing](plans-and-billing.md#upgrade-your-plan) for details.

### How much does the sequencer cost?

The Clay email sequencer is available on the Launch plan or higher (not on the Free plan). Each lead sequenced consumes 1 Action (platform orchestration work). If you use AI snippets in your messages, those consume 1 Action per run and Data Credits for AI generation in addition to the Action for sending the email.
### What happens to my leads when I relaunch a paused campaign?

When you relaunch a paused campaign, leads resume from where they left off in the sequence. Leads whose wait period between emails has elapsed during the pause become eligible for their next email when the campaign is relaunched — they are not pushed back further. For example: if you paused after the 1st email was sent to two batches of leads on consecutive days, and both batches' follow-up delay has passed by the time you relaunch, both batches become eligible for the 2nd email at once. Clay sends them according to your campaign's daily sending limits and pacing, so they may not all go out on the same day.

You will not be charged additional credits for leads that were already sequenced before the pause.

**Note:** Emails that were already queued in the underlying delivery system immediately before you paused may still go out. If a batch was in transit when the pause took effect, those sends may complete regardless.

### How much does the sequencer cost?

Table-based campaigns are available on Launch, Growth, and Enterprise plans, and on legacy Explorer and Pro plans.

Each lead sequenced consumes 1 Action (platform orchestration work). If you use AI snippets in your messages, those consume 1 Action per run and Data Credits for AI generation in addition to the Action for sending the email.

### Can I send multiple sequences to the same email address?

Each lead can only be sequenced once per campaign. To send multiple sequences to the same email address (like [bob@example.com](mailto:bob@example.com)), create a separate campaign for each sequence. Best practice: wait at least a couple of months between sequences to the same person unless you have a completely different offer.

### What happens if my source table has two leads with the same email address?

If two leads in the same campaign share a recipient email address, Clay automatically enrolls only one of them to prevent duplicate outreach. The other lead is permanently skipped and will not be retried in future enrollment runs. In the `Leads` view, skipped contacts show the status: "Another lead with this email address is already enrolled in this campaign, so we skipped this one." Leads without an email address are not affected — they pass through to standard enrollment validation.

To avoid losing losing leads this way, deduplicate your source table before launching. Click any email column header → **Dedupe** to remove rows with identical email values before starting the campaign.

### My sender account got disconnected. What happened?

Email providers like Google and Microsoft occasionally revoke access due to inactivity, security checks, or suspicious activity detection. To fix this, delete the disconnected account from your sequencer settings and re-authenticate it.

### Can I manually make my campaign check for replies?

No — Clay's email sequencer has no button, action, or API to manually run a reply check or force a campaign to look for new replies. Reply detection in the sequencer is automatic: replies are read from the connected sender account's mailbox, and each detected reply appears in the campaign's `Replies` tab, the `Global inbox`, and the [campaign events table](#campaign-events-table) as an `EMAIL_REPLY` event. Reply events can appear in the campaign events table with a 15–30 minute delay.

If you can see a reply in your own inbox but the campaign still hasn't recognized it well after that window (for example, hours later), the reply is not waiting for a manual check — Clay has not received it from the sender account. To troubleshoot a reply the sequencer hasn't detected:

1. Go to `Sequencer` → `Email accounts` and check the sender account's status. **Auth error** means the account's sending (SMTP) or receiving (IMAP) connection failed.
2. If the sender account was connected with SMTP, check its IMAP connection — the sequencer uses IMAP to detect replies on SMTP accounts. See [Why aren't replies being detected for my SMTP email account?](#why-arent-replies-being-detected-for-my-smtp-email-account-the-sequence-keeps-sending-follow-ups-even-after-leads-reply) for how to fix a misconfigured IMAP connection.

### Why aren't replies being detected for my SMTP email account? The sequence keeps sending follow-ups even after leads reply.

For SMTP email accounts, Clay uses the **IMAP connection** to detect incoming replies. If the IMAP settings were not filled in correctly when the account was first added — or were left blank — replies are not tracked, and sequences continue sending follow-up emails as if no reply occurred. This can happen even if the account shows as **Ready** and outgoing emails are sending without errors: SMTP handles sending and IMAP handles reply detection independently.

**The IMAP settings on an SMTP account cannot be viewed or edited after the account is created.** To fix a misconfigured IMAP connection:

1. **Pause all active campaigns** that use the affected email account — open each campaign, go to `Setup`, and click **Pause**.
2. **Delete the email account** — go to `Sequencer` → `Email Accounts`, find the account, click the ⋯ menu, and select **Remove**.
3. **Re-add the account** via `Add email accounts` → `SMTP`. When filling in the form, carefully enter the **IMAP settings** (IMAP host, port, and encryption type) provided by your email provider — Clay uses these to detect replies. If these fields are blank or wrong, reply detection will not work.
4. **Resume your paused campaigns** once the account is reconnected and shows as **Ready**.

Your email provider's documentation lists the correct IMAP host, port, and encryption type (for example, Google Workspace uses `imap.gmail.com` on port 993 with SSL; Microsoft 365 uses `outlook.office365.com` on port 993 with SSL). If you are unsure, contact your email provider's support.

### How do I switch my campaign's sending email to a new provider or address?

If you've moved to a new email provider (for example, switching from a third-party address to Google Workspace), update your Clay campaigns in these steps:

1.  **Connect the new email account.** Go to `Sequencer` → `Email Accounts` → `Add email accounts` and choose the connection method for your new provider:
    -   Google Workspace: select `Gmail (OAuth)`. If you see an "Access blocked" error, your Google Workspace admin must first authorize Clay Sequencer for your domain — follow the steps in [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth).
    -   Microsoft Outlook: select `Microsoft Outlook OAuth`.
    -   Other providers (including third-party email hosting): select `SMTP` and enter your SMTP and IMAP credentials.
2.  **Enable warmup on the new account.** The new account starts warmup from scratch — the initial phase typically takes 3 weeks before the account shows as **Ready**. Enable warmup right after connecting to start building sender reputation.
3.  **Update your campaigns.** Open each active campaign that used the old sending account. In the `Sender accounts` tab, add the new account, then use the ⋯ menu next to the old account to remove it. New leads are distributed across the accounts still in the campaign, but leads already assigned to the old account aren't moved to it — see [What happens to in-progress leads when I remove a sender account from a campaign?](#what-happens-to-in-progress-leads-when-i-remove-a-sender-account-from-a-campaign)

### What happens to in-progress leads when I remove a sender account from a campaign?

Removing a sender account from a campaign does not hand its leads over to the campaign's other sender accounts. This matters most when a coworker leaves and you want to take their address out of running campaigns without breaking their email chains.

In Clay's email sequencer, each lead is assigned to one sender account when it's enrolled in a campaign, and every step of that lead's sequence — the first email and all follow-ups — is sent from that same account so the email thread stays together.

When you remove a sender account from a campaign (in the campaign's `Sender accounts` tab, click the ⋯ menu next to the account and select **Remove from sequence**):

-   **Leads already assigned to that account stay assigned to it**, including leads that are mid-send. Their remaining follow-up steps do not move to your other sender accounts automatically.
-   **New leads** added to the campaign afterward are distributed only across the sender accounts still in the campaign.
-   **You can't move an existing lead or email thread to a different sender account.** Follow-ups to leads already sequenced from the removed address can't be sent from another address.

Removing a sender account from a campaign is not the same as deleting it. Deleting the mailbox in `Sequencer` → `Email accounts` fully disconnects it:

-   Leads assigned to the deleted mailbox, including in-progress ones, stop receiving further emails from the campaign.
-   Re-adding the same mailbox later does not reconnect it to those leads. SmartSender accounts purchased through Clay can't be re-added at all once deleted.
-   Until you delete it, a connected mailbox stays active in the sequencer, including warmup.

If a coworker has left and you don't have a replacement mailbox, the safest order is:

1.  Open each campaign that uses their address, go to the `Sender accounts` tab, and select **Remove from sequence** from the ⋯ menu next to the account.
2.  Then go to `Sequencer` → `Email accounts` and delete the mailbox.

Neither step gets that mailbox's existing leads picked up by your remaining sender accounts. If you do have a replacement address, see [How do I switch my campaign's sending email to a new provider or address?](#how-do-i-switch-my-campaigns-sending-email-to-a-new-provider-or-address)

Changing a campaign's sender accounts only affects leads enrolled after the change. Leads that were already enrolled stay assigned to the old sending account and aren't moved to the new one. See [What happens to my campaign if a sender leaves the company mid-campaign?](#what-happens-to-my-campaign-if-a-sender-leaves-the-company-mid-campaign)

### What happens to my campaign if a sender leaves the company mid-campaign?

When someone who sends a campaign's emails leaves your company, their sender account is usually deleted or disconnected. What happens next depends on whether a lead was already enrolled with that sender account.

**Leads already enrolled with the departed sender's account stop receiving emails.** Clay assigns each lead to one sender account when the lead is enrolled. People-based (Sequencer v2) campaigns always do this. Table-based (Sequencer v1) campaigns do it when `Assign sender account field to lead` is mapped. If a lead's sender account is later deleted or disconnected, the lead isn't moved to another sender account (even if the campaign has several) and it stops receiving the rest of its sequence. Clay doesn't have an in-product option to move already-enrolled leads to a different sender account. Pausing the campaign and changing its sender accounts only affects leads enrolled afterward.

**Leads enrolled after the sender account is deleted or disconnected aren't assigned to it** (people-based campaigns). If `Assign sender account field to lead` isn't mapped, new leads are spread across the campaign's remaining active sender accounts. If it is mapped, a lead whose sender column still holds the departed sender's address isn't enrolled.

**How to tell a sender account is disconnected:** the campaign header shows a red badge such as `1 sender auth error`, and the account's status in `Sequencer` → `Email accounts` shows **Auth error**.

**To replace a departed sender in a campaign:**

1.  **Connect the replacement sender account** and enable warmup. See [How do I switch my campaign's sending email to a new provider or address?](#how-do-i-switch-my-campaigns-sending-email-to-a-new-provider-or-address)
2.  **Pause the campaign** (`Pause` in the campaign header) and add the replacement account in the campaign's `Sender accounts` tab.
3.  **If you use `Assign sender account field to lead`,** update that column in your source table so leads that haven't been enrolled yet point to the replacement sender's address. Then re-run the `Sync lead data to sequence` column for those rows.
4.  **Resume the campaign.**
5.  **Delete the departed sender's account (optional).** Go to `Sequencer` → `Email accounts`, click the ⋯ menu on the account's row, and select `Delete account`. The confirmation warns that sequences will no longer send emails from this account.

**To keep new leads flowing when a sender leaves:** If you don't need specific reps to own specific leads, add several sender accounts to the campaign (for example, 2–3) and leave `Assign sender account field to lead` empty. In people-based campaigns, new leads then keep enrolling through the remaining active accounts when one sender account is deleted or disconnected.

### What is email account warmup?

Warmup is the process of automatically sending and receiving emails from other inboxes in Smartlead's warmup pool so your actual campaign traffic looks similar to the emails you're already sending. We recommend you keep warmup on at all times for email accounts in the sequencer to maximize deliverability.

The initial warmup phase typically takes **3 weeks**, during which the account's status shows as **Warming** in Sequencer → Email Accounts. Once the initial phase completes, the status switches to **Ready**. Warmup emails continue to run in the background even after the status shows **Ready** — the Ready label means the account has been warming for at least 3 weeks and is ready for campaigns, not that warmup has stopped.

When you add accounts via OAuth, we will automatically set up labels and filters to make it clear what emails are warmups and reduce clutter in your inbox. Your workspace has a unique two-word filter key (e.g., `clever-rocket`) that marks all warmup emails so you can apply these labels and filters.

During warmup, your inbox will receive emails from other accounts in Smartlead's warmup pool. These emails often look random or spam-like in content — this is intentional, as the warmup engine simulates natural human email activity. They are automatically filed under your warmup label (named **Clay sequencer warmup email**), so they won't clutter your main inbox. Receiving them is not a sign of unauthorized account access or phishing activity.

Warmup is enabled during the account connection flow: after connecting your email account, Clay shows a prompt with all newly added accounts pre-selected for warmup. Clicking **Enable warming** activates it — warmup emails will then appear in your inbox (filed under your warmup label/filter) even if you haven't launched a campaign yet. If you enabled warmup by accident or want to stop it, go to `Sequencer` → `Email Accounts`, find the account, click the ⋯ options menu, and select **Disable warming**.

### What does the "Warming" status mean in my campaign's Analytics tab?

The orange **Warming** badge next to a sender account means email warmup is turned on for that account and it is still in its initial 3-week warmup phase. It is a warmup status, not an error or a warning (the label reads "Warming", not "Warning").

In a campaign, the badge appears in the `Analytics` tab: scroll to the **Deliverability** section and open the **Email accounts** table, which lists each sender account under **Account** with its badge under **Status**. The same badge appears in `Sequencer → Email Accounts`. The possible statuses are:

-   **Warming**: warmup is on and it was enabled less than 3 weeks ago.
-   **Ready**: warmup is on and the account has been warming for at least 3 weeks.
-   **Not warming**: warmup is turned off for the account.
-   **Auth error**: the account's sending (SMTP) or receiving (IMAP) connection failed and needs to be fixed before the account can send reliably.

A **Warming** account can still send campaign emails. Once 3 weeks have passed since warmup was enabled, the status changes to **Ready** automatically. See [What is email account warmup?](#what-is-email-account-warmup) for how warmup works.

### What does the Reputation percentage mean?

The **Reputation** percentage shown next to each email account in `Sequencer → Email Accounts` is the percentage of warm-up emails from that mailbox that landed in the inbox — not in spam or promotions. It reflects how successfully that specific warmed mailbox is delivering warm-up emails through Smartlead's warmup pool.

A high Reputation score (for example, 100%) means the vast majority of warm-up sends for that mailbox are reaching the inbox. This is a useful directional health signal for the warmup process itself. It is **not** an authoritative, provider-level domain-reputation score from Google Postmaster Tools, Microsoft SNDS, or similar services — those reflect your actual campaign traffic, not the simulated warmup activity.

### Why did warmup turn itself off?

Warmup automatically disables when your emails are being throttled by your email provider. This protects your sender reputation. You can manually turn warmup back on from the `Sender Accounts` tab once the throttling issue is resolved.

### Can I send campaign emails from an inbox that shows "Warming"?

Yes — a **Warming** inbox is not blocked from campaign sending. However, it is not recommended. The 3-week warmup period builds your sender reputation with email providers; sending before warmup completes risks lower deliverability and emails landing in spam. If you do send before warmup finishes, keep daily volume low to minimize the impact on your domain reputation.

The only status that triggers a warning in the campaign UI is **Auth error** — that indicates a connection problem that needs to be resolved before that inbox can send reliably. **Warming** and **Not warming** inboxes carry no campaign-level block or warning.

Once the 3-week warmup period is complete, the status automatically changes to **Ready**, signaling the inbox is ready for full campaign volume.

### How can I tell how much longer my inbox needs to warm up?

There is no countdown timer or progress indicator in the UI showing time remaining in warmup. To estimate when warmup will complete, note the date you connected the account and enabled warmup — the initial warmup phase is 3 weeks from that point. Once that window passes, the status automatically switches from **Warming** to **Ready**.

### I see an error: "This email address is already connected to Smartlead." What do I do?

Clay's email sequencer runs on shared Smartlead infrastructure, and Smartlead only allows each email address to be connected once across the entire system. This means the email you're trying to add is already registered in Clay's sequencer — most commonly because it was connected in a different Clay workspace. You do not need a personal Smartlead account to resolve this. You have two options:

-   **If the email is connected in a Clay workspace you have access to:** Go to that workspace's `Sequencer → Email Accounts`, find the email address, click the ⋯ menu next to it, and select **Delete account**. Once removed, you can add it to your current workspace.
-   **If you're not sure which workspace has the email, or you no longer have access to that workspace:** Contact Clay support with the email address you want to connect, and we'll locate and remove it from our system so you can reconnect it.

### Why was my campaign email sent from a different sender account than I expected?

If your emails are going out from an unexpected account, the most likely cause is that the **Assign sender account field to lead** setting has not been configured in the campaign's **Sender accounts** tab. When this field is not set, Clay distributes leads evenly across all configured sender accounts — even if your source table has a column that specifies which sender each lead should use, that column has no effect on the campaign until you explicitly map it here.

**To route each lead to a specific sender:**

1. Open the campaign's **Sender accounts** tab.
2. Scroll to the bottom and find **Assign sender account field to lead (optional)**.
3. Click the field and select the column in your source table that contains the sending account's email address for each lead. The values in that column must match one of the sender accounts already configured in the campaign.
4. Click **Save settings**. Future sends will use each lead's designated sender account. Leads whose column value is blank are distributed evenly across all configured accounts.

### How do I assign each lead to a specific sender or rep in a campaign built from an Audience segment?

Sequencer campaigns that use an Audience segment as their lead source have a **Sender account assignment** setting in the campaign's sender account settings. It controls which sender account (inbox) each lead is sent from, and has three options:

-   **No per-lead assignment**: Leads are distributed evenly across all sender accounts selected in the campaign.
-   **Assign sender directly to each lead**: Pick a field that holds the exact sender email address to use for each lead.
-   **Round robin rep assignment to lead**: Pick a field that holds a rep's email address. Clay spreads that rep's leads across the rep's email accounts.

**The sender assignment field must contain an email address.** The field dropdown lists every email or text field on the segment — you don't need a special Clay record owner field. If your CRM stores the lead owner as an ID rather than an email (for example, the Salesforce record owner is stored as a Salesforce user ID like `005...`), that ID won't match any sender account or Clay user, so it can't be used as-is. Instead, add a field that holds the owner's email address to the records in your Audience — for example, a Salesforce formula field that returns `Owner.Email` — and select that field in the dropdown.

Which email address the field should contain depends on the option you choose:

-   **Assign sender directly to each lead:** the email address of a sender account that is connected and selected in this campaign. If a rep sends from an inbox on an alternate domain, use that inbox's address, not the rep's primary email. Matching ignores capitalization and leading or trailing spaces.
-   **Round robin rep assignment to lead:** the email address the rep uses to log in to Clay. Each of the rep's inboxes must have that rep assigned and be selected in the campaign. Clay picks one of the rep's inboxes for each lead — the split across inboxes is roughly even rather than a strict rotation — and each lead stays with the same inbox for the whole sequence.

**Round robin rep assignment works only with inboxes purchased through Clay.** Assigning a rep to an inbox is supported for SmartSender accounts bought in Clay only (see [Buying email accounts](buying-email-accounts.md)). Inboxes you connected yourself through Google OAuth, Microsoft Outlook OAuth, or SMTP can't have a rep assigned, so they can't be part of a rep's round robin. If a rep sends from their own connected Google or Outlook inbox, use **Assign sender directly to each lead** for those leads, with the exact inbox address in the field.

**Leads without a matching sender:** The **Skip lead if sender is not present in selected email accounts** toggle controls what happens when a lead's field has a value that doesn't match a selected sender account (or a rep with selected inboxes):

-   **On:** the lead is not enrolled in the campaign.
-   **Off:** the lead is assigned a random sender from the campaign's selected accounts.

Leads whose sender assignment field is empty use the campaign's default distribution across all selected sender accounts, whether the toggle is on or off. We recommend turning the toggle on and testing a few records before launch, so leads without a matching sender aren't sent from an unexpected inbox.

**Example:** Three SDRs each own 3–5 inboxes purchased through Clay. Assign each inbox to its SDR, select all the inboxes in the campaign, choose **Round robin rep assignment to lead**, and pick the segment field that holds each lead's owner email (the SDR's Clay login email). Each SDR's leads are then spread across that SDR's inboxes.
### Why was my campaign email sent from a different sender account than I expected?

If your emails are going out from an unexpected account, the most likely cause is that the **Assign sender account field to lead** setting has not been configured in the campaign's **Sender accounts** tab. When this field is not set, Clay distributes leads evenly across all configured sender accounts — even if your source table has a column that specifies which sender each lead should use, that column has no effect on the campaign until you explicitly map it here.

**To route each lead to a specific sender:**

1. Open the campaign's **Sender accounts** tab.
2. Scroll to the bottom and find **Assign sender account field to lead (optional)**.
3. Click the field and select the column in your source table that contains the sending account's email address for each lead. The values in that column must match one of the sender accounts already configured in the campaign.
4. Click **Save settings**. Future sends will use each lead's designated sender account. Leads whose column value is blank are distributed evenly across all configured accounts.

**If the Assign sender account field is already mapped and emails are still going out from an unexpected account**, the assigned sender may have had a connection or authentication problem at the time the email was scheduled. When an assigned sender account has an auth issue, Smartlead may use another active account from the campaign rather than holding the email. Check `Campaigns → Email Accounts` for any account showing an **Auth error** status — the campaign builder also shows a generic **Email auth error** badge when at least one account in the campaign has an authentication failure, but does not identify which specific account is affected. Reconnect any accounts showing **Auth error** to restore correct sender routing for future emails in the sequence.

### Why are some leads failing with "Sender email address is not a configured sender account in this campaign"?

This error fires in the `Sync lead data to sequence` column when the **Assign sender account field to lead** setting (in the `Sender accounts` tab) is mapped to an email column, and the email address in that column for a lead does not match any of the sender accounts configured in your campaign.

Two common causes:

-   **Wrong column mapped:** The field is mapped to a column that contains your leads' own email addresses (such as a "Personal Email" column) rather than a column that holds one of your configured sender email addresses.
-   **Case mismatch:** The column contains the correct sender address but with different capitalization — for example, `John.Smith@example.com` in your table vs. `john.smith@example.com` as the registered account. Matching is case-sensitive, so even a single capital letter causes this error.

**To fix it:**

-   **If you do not intend to route specific leads to specific senders:** Remove the field mapping — open the `Sender accounts` tab, scroll to the `Assign sender account field to lead` section, and clear the selection. Leads will then be distributed evenly across all your configured sender accounts. After clearing it, re-run the `Sync lead data to sequence` column for the affected rows to re-enroll them.
-   **If you are using the wrong column:** Make sure the column you selected contains one of your configured sending account email addresses — not the lead's own email. Add those sender accounts to the campaign first if they are not already there, then re-run the `Sync lead data to sequence` column.
-   **If the issue is a case mismatch:** Add a formula column in your source table — enter `{{Your Sender Email Column}}.toLowerCase()` — and select that column in **Assign sender account field to lead** instead. Re-run the `Sync lead data to sequence` column for the affected rows.

### Can I connect a third-party email provider (such as LiteMail) as a sender account?

Yes — Clay's email sequencer sends campaigns directly and supports any email provider that supplies SMTP credentials, not just Google Workspace or Microsoft Outlook. The **Sender accounts** tab in your campaign is where you add all sending inboxes.

To connect a provider like LiteMail:

1.  In your campaign, go to the **Sender accounts** tab (or `Sequencer → Email Accounts` globally).
2.  Click **Add email accounts** and select **SMTP**.
3.  Enter the SMTP credentials your provider supplies: host, port, username, and password.
4.  Enter your **IMAP credentials** (host and port) — Clay uses these to surface replies from recipients inside the platform. Most business email providers include IMAP access alongside SMTP.
5.  Click **Add account**. The inbox appears in your Sender accounts list with its own independent daily sending limit.

Use **SMTP** for any provider that isn't Google Workspace (use Google OAuth) or Microsoft Outlook (use Outlook OAuth). See [What fields does the SMTP connection form require?](#what-fields-does-the-smtp-connection-form-require) for the full list of required fields.

### What fields does the SMTP connection form require?

The manual SMTP form requires credentials in two sections:

-   **SMTP settings** (for sending): SMTP host, port, username, password, and encryption type (SSL, TLS, or None).
-   **IMAP settings** (for receiving): IMAP host, port, and encryption type.

Both sections must be filled in before you can add the account. Clay does not provide a built-in inbox — IMAP credentials must come from an IMAP-capable mailbox you already have with a provider such as Google Workspace, Microsoft 365, Zoho, or Fastmail. Clay uses the IMAP connection to surface replies from recipients inside the platform, but the inbox itself stays with your email provider.

If your sending service is SMTP-only and does not include IMAP (for example, SendGrid or another transactional email relay), you must pair it with a separate IMAP-enabled mailbox under your domain.

### Can I use SendGrid as a sending account?

Yes. SendGrid provides an SMTP relay that works with Clay's manual SMTP connection. In the manual SMTP form, enter:

1.  **SMTP host**: `smtp.sendgrid.net`
2.  **SMTP port**: `587`
3.  **SMTP type**: TLS
4.  **Username**: `apikey` — type this literally; it is not your SendGrid account name or email address.
5.  **Password**: your SendGrid API key with the **Mail Send** permission enabled.

Because SendGrid is a send-only relay, you must also fill in the **IMAP section** with credentials from a separate IMAP-capable mailbox under your domain (for example, a Google Workspace or Microsoft 365 inbox). Without an IMAP connection, Clay cannot track replies from your recipients.

### How do I add multiple email accounts at once?

Use the `Bulk CSV SMTP & IMAP upload` option on the `Add email accounts` screen (it's a top-level choice, not nested under SMTP). Download the example template from the modal and fill in one row per account with eight columns: `from_email`, `from_name`, `user_name`, `password`, `smtp_host`, `smtp_port`, `imap_host`, `imap_port`.

For Google Workspace accounts on adjacent or alternate domains, you'll need to:
1. Enable SMTP access for each domain in your Google Workspace Admin panel (Apps → Google Workspace → Gmail → End User Access → Enable IMAP and SMTP).
2. Generate an app password for each email alias (Google Account → Security → 2-Step Verification → App passwords) and use it as the `password` column value.

**For Microsoft 365 / Outlook accounts:** Bulk CSV upload transmits SMTP/IMAP credentials, which only work if your Microsoft 365 admin has enabled SMTP AUTH for your tenant. Microsoft 365 disables SMTP AUTH by default in modern tenants. If your admin can enable it, fill in the CSV with each account's SMTP and IMAP credentials as you would for any other provider. If SMTP AUTH is not available, use `Microsoft Outlook OAuth` to connect accounts instead — OAuth requires connecting each account one at a time, with no bulk option available for OAuth-connected accounts.

### Does connecting via OAuth automatically add my email aliases?

No — connecting a mailbox via OAuth only adds the specific email account you authenticate with. Email aliases associated with that account are **not** automatically connected as separate sender accounts. Warmup and campaign rotation apply per connected account, so aliases you haven't explicitly added do not participate in sending or warmup. For example, if `name@yourcompany.com` is warming up in Clay and `name@otherdomain.com` is an alias on the same Google Workspace mailbox, warmup covers only `name@yourcompany.com`.

Signing in to Google OAuth again with the same Google account does not add the alias — Clay reconnects the primary mailbox address, and no second account appears in `Sequencer` → `Email accounts`.

To use an alias as a distinct sender, connect it as its own account:

-   **SMTP:** Go to `Sequencer` → `Email accounts` → `Add email account` → `Bring your own accounts` → `Manual SMTP & IMAP setup`. Set **Sender email** to the alias address, set **Username** to your primary mailbox's login address, and enter your primary account's server credentials (password, SMTP host, and IMAP host). For Google Workspace aliases, see [Connecting a Google Workspace alias via SMTP](#connecting-a-google-workspace-alias-via-smtp) below.
-   **Bulk CSV upload:** Use the `Bulk CSV SMTP & IMAP upload` option to add multiple aliases at once. Set each row's `from_email` to the alias address and fill in the remaining SMTP and IMAP fields using your primary account's server settings.

**For Microsoft 365 aliases:** The SMTP and bulk CSV paths work with Microsoft 365, provided your tenant has SMTP AUTH enabled and the alias has "Send As" permissions configured in your Microsoft 365 admin settings.

**Note:** If your aliases are simple forwarding addresses that route to the same underlying mailbox (rather than independent inboxes with their own SMTP access), connecting them separately does not increase your total daily sending capacity — they share the same inbox. To scale sending volume, add accounts that each have a dedicated inbox. See [Buying email accounts](buying-email-accounts.md) for a faster path to additional inboxes.

### Connecting a Google Workspace alias via SMTP

To warm up and send from a Google Workspace alias (for example, an address on a second domain in the same Google Workspace), add the alias in Clay through the manual SMTP form, authenticating with the primary mailbox's Google login and a Google app password. Clay does not prefill Gmail server settings, so enter them yourself:

1.  Go to `Sequencer` → `Email accounts` → `Add email account` → `Bring your own accounts` → `Manual SMTP & IMAP setup`.
2.  **Sender name**: the name recipients should see.
3.  **Sender email**: the alias address (for example, `name@otherdomain.com`).
4.  **Username**: the primary mailbox address you sign in to Google with (for example, `name@yourcompany.com`).
5.  **Password**: a Google app password for the primary mailbox — not your normal Google password. Generate one in your Google Account under `Security` → `2-Step Verification` → `App passwords` (2-Step Verification must be turned on).
6.  **SMTP host**: `smtp.gmail.com`. Set **SMTP type** to `SSL` (port 465) or `TLS` (port 587) — Clay fills in the port based on the type you choose.
7.  **IMAP host**: `imap.gmail.com`. Set **IMAP type** to `SSL` (port 993).
8.  Submit the form. On the next screen, the new SMTP account is pre-selected for warmup — click **Enable warming**.

The alias now appears as its own account in `Sequencer` → `Email accounts` and warms up independently of the primary address; the initial warmup phase typically takes **3 weeks**.

If Clay shows **"Login was rejected. Check the password — Gmail accounts need an app password, not your normal password."**, Google rejected the credentials. Generate a new app password for the primary mailbox and confirm **Username** is the primary mailbox address, not the alias.

If the alias is actually a separate Google Workspace mailbox with its own login (not an alias), connect it through `Google OAuth` instead by signing in as that mailbox directly.

### Are personal email accounts supported (e.g., Gmail, Hotmail)?

No, only business accounts (Google Workspace, Microsoft Outlook) are supported for OAuth. Personal Gmail accounts can be connected through a legacy SMTP method (see [these docs](https://helpcenter.smartlead.ai/en/articles/4-connect-gmail-with-smtp)), but this workaround may stop working if Google discontinues it.

### I saw an error toast pop up. What should I do?

Often errors in the app are transient. We're calling Smartlead APIs under the hood, and sometimes the request has an issue—usually you can retry the operation and it will succeed (especially if it says a 502 error code). If you keep running into an error, contact support.

### How do I write campaign event data back to my CRM (HubSpot or Salesforce)?

Because the campaign events table is a standard Clay table, you can add CRM enrichment columns directly to it to log activity back to HubSpot, Salesforce, or any other connected CRM. There is no separate native sync — you configure it column by column using Clay's standard CRM actions. Here are best practices for a clean, reliable write-back:

1.  **Filter by event type before writing.** Not every event needs to hit your CRM. Add an `Only run if` condition to your CRM action column to trigger write-backs only on meaningful events (e.g., replies or bounces) — this keeps your CRM clean and avoids noise from every send.

2.  **Look up the contact first.** Before creating or updating a record, use a `Lookup record` action (by email) to find the existing CRM contact. This prevents duplicates and ensures the activity is logged to the right record. For Salesforce contact or lead records, `Upsert object` can find and update in a single step (requires an external ID field on the Salesforce object).

3.  **Map your key fields.** Recommended mappings from the events table to your CRM:
    -   `Event Type` → Activity Type / Task Subject
    -   `Event Timestamp` → Activity Date
    -   `Campaign Name` → Campaign / Custom Field
    -   `Reply Body` → Notes / Description

4.  **Use Create record (not Update) when logging activity events.** Each event should become its own activity entry in your CRM — this preserves the full engagement history. Updating a single record would overwrite prior events.

5.  **Account for reply delays.** Reply events can appear in the campaign events table with a [15–30 minute delay](#campaign-events-table), so avoid automations that depend on real-time reply data.

6.  **Enable Auto-run for ongoing campaigns.** Turn on `Auto-run` on your CRM action column so new events continuously trigger write-backs as the campaign runs — otherwise, the column only processes rows that are manually triggered.

7.  **Test before scaling.** Turn off `Auto-run` and manually run 5–10 rows first to validate your field mappings before enabling full automation.

### Why does the Campaign ID in the campaign events table differ from the cam_ ID in my campaign's URL?

A Clay email campaign has two IDs: the native Clay campaign ID that starts with `cam_` (shown in the campaign's URL in your browser), and the sequencing provider's numeric campaign ID. The **Campaign ID** column in the campaign events table shows the numeric provider ID, not the `cam_` ID.

Every event row also carries the native `cam_` ID in a top-level `clay_campaign_id` field inside the raw event data in the **Campaign events** column. Clay adds this field to sent, open, link click, bounce, reply, unsubscribe, and lead category updated events whenever it can match the event to a Clay campaign. Use the `cam_` ID if your integration or CRM tracking record needs to match events back to Clay campaigns by the ID in the campaign URL:

1.  Open the campaign events table (click the campaign name at the top of the campaign page and select **View events**).
2.  Click any cell in the **Campaign events** column to open the Cell details panel, and find the `clay_campaign_id` field.
3.  Click **Add as column** to extract it into its own column, or reference it in a formula as `{{Campaign events}}?.clay_campaign_id`.
4.  Map that column (instead of **Campaign ID**) in your `Only run if` conditions, `HTTP API` columns, or CRM write-back columns.

### How do I send Sequencer campaign data to Snowflake or another data warehouse?

Clay's email sequencer has no native scheduled export or sync of campaign analytics to Snowflake or any other data warehouse. To report on Sequencer activity in your own warehouse and BI tool, send the data out of the [campaign events table](#campaign-events-table), which records every send, open, click, bounce, reply, and reply category across all campaigns in your workspace. Because the campaign events table is a standard Clay table, you can add an action column to it that runs on each new event row.

**Option 1: Write Sequencer events directly to Snowflake (Enterprise plans only).** Add a Snowflake action column to the campaign events table — `Insert row`, `Create or update row`, or `Update row` — and map the event fields you want to report on (for example, event type, Campaign ID, campaign name, lead email, and event timestamp) to columns in a dedicated Snowflake table. Each event is its own row in the campaign events table, so `Insert row` logs one Snowflake row per event. Snowflake write actions require an Enterprise plan. See [Snowflake integration](snowflake-integration.md) for connection setup and action details.

**Option 2: Send Sequencer data to Snowflake without giving Clay write access.** If your security or data team doesn't allow Clay to write to your Snowflake database, use one of these alternatives:

-   **HTTP API to a webhook or middleware service:** Add an `HTTP API` action column to the campaign events table that sends each event row as JSON to an HTTPS endpoint your team controls — for example, a webhook in an approved middleware, ETL, or internal service. That service then writes the data into Snowflake with its own credentials, so Snowflake access stays outside Clay. The `HTTP API` action is available on Growth and Enterprise plans (Explorer and above on legacy plans). See [HTTP API](http-api-integration-overview.md).
-   **Google Sheets as an intermediary:** Add a Google Sheets `Add row` action column to the campaign events table to append each event to a Google Sheet, then load the sheet into Snowflake with an approved ETL process. Google Sheets actions are available on all plans. This works well for testing or lower-volume reporting. See [Google Sheets integration](google-sheets-integration-overview.md).
-   **CSV export:** Open the campaign events table and download it as a CSV (**Export** → **Download CSV**), then load the file into Snowflake through your existing file-ingestion process. The CSV includes only the rows and columns visible in your current view, and downloading it doesn't consume Actions or Data Credits. CSV export is a manual, point-in-time batch rather than a continuous sync. See [Exporting your Clay table as CSV](csv-import-overview.md#exporting-downloading-your-clay-table-as-csv).

**Keep the export running as events arrive.** The campaign events table keeps up to 10,000 rows for your whole workspace; once it passes that limit, the oldest rows are deleted automatically. A later CSV export or backfill only includes the events still in the table, so turn on `Auto-run` for your Snowflake, `HTTP API`, or Google Sheets column to send each event as soon as it's recorded. To export events from specific campaigns only, add an `Only run if` condition that filters on the **Campaign ID** column. Reply events can appear in the campaign events table with a 15–30 minute delay.

### How do unsubscribes work in the sequencer?

When HTML is enabled, you can turn on an unsubscribe link in `Advanced` settings. This adds a hyperlinked phrase at the bottom of every email (default text: "Not interested? Click here to unsubscribe."). You can customize this text in the `Advanced` section.

**Note on test emails:** When you use `Send test email` to preview your campaign, the unsubscribe link text appears at the bottom of the email but is not an active link — the real unsubscribe URL is only injected when an actual campaign email is sent to a recipient. This is expected behavior. To confirm the unsubscribe link works, send a live campaign email to a test address you control rather than using the test email feature.

**What happens when a recipient clicks unsubscribe:**

-   Their email address is automatically added to your workspace's global blocklist.
-   They are removed from all active campaigns.
-   Future emails to that address from any campaign in your workspace are blocked.

To view and manually manage your blocklist—including adding individual email addresses or domains—go to the **Sequencer** tab in the left sidebar and click the `Blocklist` tab. You can also block leads programmatically using the `Add email to blocklist` enrichment in the campaign events table.

**What about leads who reply asking not to be contacted?**

If a lead *replies* to your email — rather than clicking an HTML unsubscribe link — their response is categorized by Smartlead (e.g., as `Do Not Contact` or `Not Interested`), but they are **not** automatically added to the blocklist. The `Add email to blocklist` column in the campaign events table is a button by default: you can click it manually for a specific row, or automate it by setting an `Only run if` condition on the column. To trigger the blocklist action for reply-based opt-outs, set the condition to run when `Event type` equals `LEAD_CATEGORY_UPDATED` — this event fires whenever Smartlead categorizes a lead's reply. See [How are replies categorized in the Campaign Events table?](#how-are-replies-categorized-in-the-campaign-events-table) for the full list of reply categories.

### My tracking links are being blocked by corporate email security tools. What should I do?

When open/click tracking is enabled, Clay rewrites every link in your emails to pass through a tracking redirect domain before landing on your destination URL — this is how clicks get counted. By default, those redirect links use a shared tracking domain. Some corporate email security tools flag and block this shared domain, showing recipients a "blocked" page instead of your link destination. When tracking is disabled, links go out unmodified, which is why they work correctly with tracking off.

**The fix: set a custom tracking domain on each sender inbox.** Routing tracking redirects through your own subdomain uses your domain's reputation instead of the shared one.

1. In your DNS provider, add a CNAME record on a subdomain of your sending domain — for example, `track.yourdomain.com` pointing to `emailstats.clay-mail.com`.
2. Once the record has propagated (usually within an hour), go to **Campaigns → Email Accounts**, click the **⋮** menu on the sender inbox, and select **Set custom tracking domain**. Enter the subdomain you created (for example, `track.yourdomain.com`).
3. **Repeat step 2 for every sender inbox used in your campaigns.** The custom tracking domain is set per inbox — any inbox you skip will continue to send tracking links through the shared domain.

A custom tracking domain reduces the likelihood of link blocking, but some corporate email security systems may still block tracking links regardless of the domain. If you previously disabled tracking as a workaround, you can re-enable **Track email opens** and **Track link clicks** in your campaign's **Advanced settings → Email tracking** once the custom domain is configured. If links continue to be blocked, disabling click and open tracking entirely means links go out unmodified and won't be flagged.

### What happens if I manually add a lead to the Global Blocklist while they're already in an active campaign?

Adding an email address to the Global Blocklist stops that address from receiving emails from **all** campaigns in your workspace — including leads already mid-campaign. No separate pause step is required. Emails already in Smartlead's immediate outgoing queue at the moment you add the address (typically within the next few minutes before a scheduled send time) may still be delivered, but no further emails are queued after the blocklist takes effect.

### Can Clay check with my own system right before each Sequencer email is sent?

No. Clay's email sequencer has no send-time hook or webhook that calls your system for approval right before each individual email goes out. After a lead is enrolled in a launched campaign, the campaign's schedule decides when each email is sent, and no outside eligibility check runs before each send.

To control who receives Sequencer emails, use these options instead:

-   **Filter leads before they enter the campaign:** Add an `Only run if` condition to the `Sync lead data to sequence` column in your source table so only eligible leads are synced into the campaign.
-   **Global Blocklist:** Add an email address or domain to the Global Blocklist to stop it from receiving emails from all campaigns in your workspace, including leads already mid-campaign. See [What happens if I manually add a lead to the Global Blocklist while they're already in an active campaign?](#what-happens-if-i-manually-add-a-lead-to-the-global-blocklist-while-theyre-already-in-an-active-campaign)
-   **Pause leads:** Pause individual leads from the campaign's `Leads` tab (see [Pausing a lead in a launched campaign](#pausing-a-lead-in-a-launched-campaign)), or automatically with the `Pause lead in campaign` enrichment, which can run from any Clay table.

To send campaign outcomes back to your own system, add an `HTTP API` action column to the [campaign events table](#campaign-events-table), which records sends, opens, clicks, bounces, replies, and unsubscribes. See [How do I send Sequencer campaign data to Snowflake or another data warehouse?](#how-do-i-send-sequencer-campaign-data-to-snowflake-or-another-data-warehouse) for setup details.

### What happens when an email to a lead bounces?

A bounce is recorded as an `EMAIL_BOUNCE` event in your campaign events table, but the sequence does **not** automatically stop or pause for that lead — bounces do not trigger the same auto-stop behavior as replies. Remaining emails in the sequence continue to send unless you take action.

To handle bounces automatically, add an `Only run if` condition to the relevant enrichment columns in your campaign events table:
- **Pause lead in campaign** — set the condition to `Event type = EMAIL_BOUNCE` to automatically pause a bounced lead's remaining sequence steps.
- **Add email to blocklist** — use the same condition to prevent future emails to that address across all campaigns in your workspace.

### What is a cold lead? What is a warm lead?

A cold lead is someone who doesn't already know about your business and you. A warm lead is someone who has already responded to your email or expressed interest in some other way. The kinds of emails you send to each type are completely different—you can send a lot more emails from your main domain to warm leads than you can to cold leads.

### What exact Gmail permissions does sequencer require?

These are disclosed when you add your account via OAuth. Clay requests the following scopes:

-   `openid` — OpenID Connect identity token
-   `https://www.googleapis.com/auth/userinfo.email` — read the user's email address
-   `https://www.googleapis.com/auth/userinfo.profile` — read the user's basic profile (name, avatar)
-   `https://mail.google.com/` — full Gmail access (read, send, delete, manage)
-   `https://www.googleapis.com/auth/gmail.settings.basic` — read/manage Gmail settings (filters, send-as aliases, etc.)

Clay does not request access to Google Drive, Calendar, Docs, or any other Google Workspace service — only the Gmail-specific scopes listed above. Additionally, you will need to have a Google Workspace admin authorize our app to request these permissions for the domain(s) you want to add to the sequencer.

### Does Clay offer a Business Associate Agreement (BAA) for HIPAA compliance?

Clay does not sign Business Associate Agreements (BAAs) and does not support workflows in which Protected Health Information (PHI) is sent to or accessible by Clay. This applies to all connected integrations, including Gmail. Clay's Terms of Service (Section 17.3.1) state that PHI may not be included in data processed through Clay unless separately permitted under a BAA.

If your Google Workspace contains PHI and your organization operates under HIPAA, connect a **separate email address** that does not receive PHI to the sequencer — rather than your primary business inbox. Clay's Gmail integration requires full Gmail access (see the OAuth scopes listed above), so connecting an inbox where PHI may be present would be inconsistent with Clay's Terms of Service.

For Clay's broader privacy and security practices, visit the [Trust Center](https://trust.clay.com/).

### Does Clay store email content? Where is it stored?

Yes. While a campaign is active, email content is stored in two places:

-   **Your Clay workspace**: The email body and event history (sends, opens, replies) are stored in your workspace and are visible in the campaign events table.
-   **Smartlead**: Clay's sequencer runs on Smartlead infrastructure, which processes and retains email content to deliver your campaigns and handle replies.

Clay does not access or store Gmail content outside of emails sent as part of a campaign, replies to campaign emails, and warmup-related emails. No other inbox content is read or stored.

For details on Smartlead's data storage and security practices, see [Smartlead's privacy policy](https://www.smartlead.ai/new-privacy-policy).

### I'm seeing "Access blocked: clay.com has not completed the Google verification process" when I try to connect my Google account. What does this mean?

This error is expected — Clay's sequencer uses automated warmup sends, which prevents it from passing Google's standard app verification process. Google verification has not been completed, and there is currently no announced ETA. It does not mean Clay is broken or untrustworthy. The fix is for your **Google Workspace admin** to authorize Clay Sequencer as a Trusted app in your Google Admin panel. Until they do, all users in your domain will see this error when attempting to connect via OAuth.

To resolve it, have your admin follow the steps in [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth). Changes can take up to 24 hours to apply.

If you need to start sending right away while waiting for the admin change to take effect, you can connect your email account via **SMTP** instead — go to your campaign's `Settings` → `Add email accounts` → `SMTP`.

If your admin has already completed those steps and you still see the error, see [I followed the admin setup steps but still see "Access blocked"](#i-followed-the-admin-setup-steps-but-still-see-access-blocked-claycoms-has-not-completed-the-google-verification-process-what-should-i-do).

### How do I authorize Clay's app in the Google Admin panel?

Follow the steps in [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth) to complete the authorization. **Important:** Searching by the app name "Clay Sequencer" in the Google Admin Console returns no results — your admin must paste the Clay Sequencer **Client ID** into the search bar instead. Get the Client ID from within Clay: go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Google OAuth` and copy the ID shown in the **Search for Clay Sequencer** step of the modal. After pasting the Client ID and clicking Search, the app appears as **Clay Sequencer (Web)** — the `(Web)` suffix indicates the web client type and refers to the same Clay Sequencer app. Have your admin set it to `Trusted` — not `Specific Google Data`. Selecting `Specific Google Data` will not grant all the permissions Clay needs, and the access error will persist. Despite its name, `Trusted` only allows Clay to request Gmail-specific permissions (full email access, basic email settings, OpenID, and your profile) — it does not grant access to Google Drive, Calendar, Docs, or any other Google service. It can take up to 24 hours for Google to recognize the update; once it's taken hold, all accounts in your domain (e.g., [example.com](http://example.com)) can now add themselves to the clay sequencer.

### Why does Google Admin show "No results" when I search for the Clay Sequencer Client ID?

If your Google Workspace admin pastes the Clay Sequencer Client ID into the `Configure new app` search bar in Google Admin and sees **No results**, the pasted Client ID most likely contains extra hidden characters (such as an invisible zero-width space or a line break). This often happens when the ID is copied from an email, chat message, or formatted document. Google Admin only finds Clay Sequencer when the Client ID matches exactly.

To fix the "No results" search:

1.  In Clay, go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Google OAuth`.
2.  If you're asked whether Clay Sequencer is already configured, choose `No, I need to configure it now`. Then, in the **Search for Clay Sequencer** step of the modal, click the copy icon next to the Client ID. You'll see a "Copied to Clipboard" confirmation.
3.  In Google Admin (`Security` → `API Controls` → `App Access Control` → `Configure new app`), clear the search bar, paste the Client ID, and click `Search`.
4.  Select **Clay Sequencer (Web)** from the results and continue with the steps in [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth).

If the search still shows **No results**, paste the Client ID into a plain-text editor first to remove any formatting, then copy it again from there into Google Admin.

### Does the Trusted admin setting give Clay access to all Google accounts in my domain?

No — the Trusted setting is not domain-wide delegation. Marking Clay Sequencer as Trusted in the Google Workspace Admin Console removes the verification block that would otherwise prevent users in your domain from connecting their accounts, but it does not give Clay access to any mailbox automatically. Each person who wants to use the sequencer must still connect their own Google account individually: go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Google OAuth` and complete the OAuth flow for their own account. Clay can only access a mailbox after that individual user explicitly authorizes it.

### Does choosing "Yes, it's already set up" skip the Google Workspace admin approval?

No. When you add a Google account in Clay Sequencer (`Sequencer` → `Email accounts` → `Add email account` → `Google OAuth`), the `Add email accounts` modal asks **Is your Google Workspace already configured?** and notes that "This setup only needs to happen once per Workspace." Your answer only controls what the Clay modal shows you:

-   `Yes, it's already set up` — goes straight to the Google sign-in step when you click `Continue`.
-   `No, I need to configure it now` — shows the four admin setup steps (open the Google Workspace Admin Panel, click `Configure new app`, search for Clay Sequencer by its Client ID, and set the app to `Trusted` for the email domain(s) you want to send from), then goes to the same Google sign-in step when you click `Continue`.

Choosing `Yes, it's already set up` doesn't change anything in your Google Workspace and doesn't get around your Google Workspace admin's app access controls. Google decides whether the connection is allowed during sign-in. If Clay Sequencer hasn't been set to `Trusted` for your domain, Google shows the "Access blocked" error no matter which option you chose in Clay.

**How to confirm the Google Workspace setup is complete:** If Google sign-in finishes and your mailbox appears in `Sequencer` → `Email accounts` with the type `Gmail` and source `OAuth`, the connection worked and you can start using that account in Clay Sequencer. If teammates on other email domains will connect accounts later, have your admin confirm that Clay Sequencer is set to `Trusted` for each of those domains — each domain needs its own Trusted configuration.

### I followed the admin setup steps but still see "Access blocked: clay.com has not completed the Google verification process." What should I do?

This error is expected — Clay's sequencer uses automated warmup sends, which prevents the app from passing Google's standard verification process. Admin approval in your Google Workspace Admin panel is the intended workaround; Clay's app will not become Google-verified.

If your IT team says they already allowed Clay Sequencer but you still see this error, have your Google Workspace admin confirm these three things in Google Admin → Security → API Controls → App Access Control:

1.  **The exact Clay Sequencer Client ID is the one configured.** The app entry must match the Client ID shown in Clay's `Google OAuth` modal (`Sequencer` → `Email Accounts` → `Add email accounts` → `Google OAuth`, **Search for Clay Sequencer** step). Marking a different Clay app or any other "Clay" entry as Trusted does not unblock the sequencer.
2.  **The access level is `Trusted`**, not `Specific Google Data`.
3.  **The mailbox you're connecting is inside a configured org unit.** If the Clay Sequencer app shows `Configured for 1 Org Unit` (or any specific org units), only users in those org units are covered — a mailbox in a different org unit still sees "Access blocked." Either move the mailbox into a configured org unit, or set the app to `Trusted` at the top-level organization (`All in [your org] (all users)`).

If the error persists more than 24 hours after your admin marked the app as `Trusted`, confirm that they approved the app for the exact domain of the email account you're connecting (e.g., for `ryan@company.com`, the admin must approve for `company.com` specifically — not a different domain they manage). If you're connecting accounts from multiple domains, each domain requires its own separate Trusted configuration — having one domain approved does not automatically cover the others. Your admin can verify which org units are currently configured by going to Google Admin → Security → API Controls → App Access Control and checking the Clay Sequencer app's org unit count. If it's still blocked after verifying the domain, contact support.

If you need to start sending the same day while your admin's Google changes take effect, connect the inbox via SMTP instead of Google OAuth: go to `Sequencer` → `Email accounts` → `Add email account` → `Bring your own accounts` → `Manual SMTP & IMAP setup`. For Google Workspace inboxes, use a Google app password — see [Connecting a Google Workspace alias via SMTP](#connecting-a-google-workspace-alias-via-smtp) for the Gmail server settings.
### I see multiple "Clay" apps when searching in Google Admin. Which one do I need for the sequencer?

Searching for "clay" in Google Admin returns many results because Clay uses more than one Google OAuth app. For the Campaigns Gmail OAuth connection, the only app you need to mark as `Trusted` is **Clay Sequencer (Web)**.

To make sure you select the correct one, use the Client ID shown in Clay's modal rather than searching by name. In Step 2 of the [Connecting Google Workspace via OAuth](#connecting-google-workspace-via-oauth) setup, copy the Client ID from the `Search for Clay Sequencer` step in the modal — then paste that ID into the Google Admin search bar (Step 5). Searching by Client ID returns exactly one match and eliminates any ambiguity about which app to configure.

### What exact Microsoft permissions does sequencer require?

These are disclosed when you add your account via OAuth. We request: offline\_access, openid, email, profile, Mail.Send, Mail.Send.Shared, Mail.ReadWrite, Mail.ReadWrite.Shared, [User.Read](http://User.Read), MailboxSettings.ReadWrite.

### Microsoft 365 admin consent showed an error page (such as 502 Bad Gateway). Was consent recorded?

An error on the page you land on after granting Microsoft 365 admin consent for Clay Sequencer doesn't by itself mean the consent failed. When your Microsoft 365 admin grants tenant-wide admin consent, Microsoft processes the consent first and then redirects to a confirmation page hosted by Clay's email-sending partner — not by Clay. The app appears in your tenant as **Clay Sequencer - Smartlead (prod)**. If that confirmation page returns an error such as a 502 Bad Gateway, check the consent in Microsoft Entra before repeating it.

To confirm Microsoft 365 admin consent and finish connecting mailboxes to Clay Sequencer:

1.  In the [Microsoft Entra admin center](https://entra.microsoft.com), go to `Enterprise applications` → `Clay Sequencer - Smartlead (prod)` → `Permissions` and check that admin consent shows as granted. If it doesn't, have your admin grant admin consent again.
2.  Have each person who will send from Clay Sequencer connect their own mailbox: in Clay, go to `Sequencer` → `Email accounts` → `Add email account` and choose Microsoft Outlook OAuth.
3.  When the `Add email accounts` modal asks **Is your Microsoft 365 already configured?**, choose `Yes, it's already set up` and click `Continue`.
4.  Click `Connect your Microsoft account` and sign in with the Microsoft 365 mailbox you want to send from.

If someone sees an error during Microsoft sign-in, contact Clay support with the exact error message.

### Does Clay Sequencer need application permissions or access to every mailbox in my Microsoft 365 tenant?

No. Clay Sequencer's Microsoft Outlook OAuth connection uses delegated permissions only — it doesn't need application (app-only) permissions. Each user signs in and connects one mailbox at a time, and Clay Sequencer only gets access to mailboxes whose users have signed in themselves. Granting admin consent doesn't connect any mailbox automatically. See [What exact Microsoft permissions does sequencer require?](#what-exact-microsoft-permissions-does-sequencer-require) for the permissions requested.

If your Microsoft 365 admin has set the Clay Sequencer app to require user assignment in Microsoft Entra, only the users assigned to the app can connect their mailboxes. Microsoft blocks sign-in for anyone else in your tenant.
### Does Microsoft 365 admin consent give Clay access to all mailboxes in my organization?

No — admin consent is not domain-wide mailbox access. Granting consent for the Clay Sequencer app in your Microsoft 365 tenant authorizes the app to request the listed permissions in your organization, but it does not give Clay access to any mailbox automatically. Each person who wants to use the sequencer must still individually connect their own Outlook account: in Clay, go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Microsoft Outlook OAuth` and complete the OAuth sign-in for that specific mailbox. Clay can only access a mailbox after that individual user explicitly authorizes it through that process. Mailboxes that have not been individually connected are not visible to Clay, regardless of admin consent status.

### Can admin consent be restricted to specific mailboxes or email addresses?

No. Microsoft's OAuth delegated permissions apply at the tenant and application level, not the mailbox level — admin consent cannot create an allowlist limited to specific email addresses. What you can control is which mailboxes your team explicitly connects to Clay: only mailboxes that go through the individual OAuth sign-in are accessible. Any mailbox that has not been connected through that process is not accessible to Clay.

If your IT policy requires a strictly send-only integration, note that the Microsoft Outlook OAuth connection requests read and write mail permissions — these are used to process campaign replies, bounces, and related mailbox activity. For a send-only setup, the `SMTP` connection option is an alternative: SMTP credentials let you configure Clay to send from a mailbox without the broader OAuth mail permissions. Note that SMTP AUTH must be enabled on your Microsoft 365 tenant for this to work, as it is disabled by default on modern tenants.

### My IT admin got a 502 error when opening the Microsoft admin consent URL. What should I do?

The 502 error appears on the redirect page that loads after Microsoft processes the consent step — it originates from the OAuth callback service, not from Microsoft itself. Because Microsoft records the consent grant before redirecting, the authorization may have already landed in your Azure tenant even if the redirect page shows an error.

1. **Check whether consent was already recorded.** In the [Microsoft Entra Admin Center](https://entra.microsoft.com), go to `Enterprise applications` and search for "Clay Sequencer – Smartlead". If the app appears with granted permissions, consent is complete — do not re-run the consent URL.
2. **Try connecting the mailbox in Clay.** Go to `Sequencer` → `Email Accounts` → `Add email accounts` → `Microsoft Outlook OAuth`. On the "Is your Microsoft 365 already configured?" screen, select **Yes, it's already set up** and click **Continue**. Complete the OAuth sign-in for the mailbox you want to connect.
3. **If the mailbox connects successfully**, no further action is needed from your IT admin.
4. **If the connection still fails**, have your admin re-run the consent URL from a different network using a private browser window signed in with their Microsoft 365 administrator account. After the admin completes the consent step, try connecting the mailbox again.
5. **If the issue continues**, contact Clay support with the approximate time of the failed attempt.

### How can I tell if a lead has finished a campaign sequence?

Clay's campaign events table doesn't include a dedicated "sequence completed" event type. You can infer whether a lead has finished the sequence using two signals:

-   **They replied** — when a lead replies to any email, an `EMAIL_REPLY` event is recorded and the sequence automatically stops for that lead. Check whether any row in the campaign events table for that lead has `Event type = EMAIL_REPLY`.
-   **They received all emails** — each `EMAIL_SENT` event includes a `sequence_number` value nested inside the Campaign event data. When this number equals the total steps in your campaign, the lead has received all emails without replying. Click a Campaign event cell, find the `sequence_number` field in the Cell details panel, and click **Add as column** to extract it into a standalone column you can filter on.

To check this from your leads table, add a **Lookup rows in other table** column pointing to your campaign events table, matching on email address. You can then use a formula column to evaluate whether any matched event has `Event type = EMAIL_REPLY`, or whether the extracted sequence number equals your campaign's total step count. This works for table-based campaigns, whose events table appears in the Lookup rows table picker. For audience-based campaigns, the workspace campaign events table isn't available in Lookup rows — first send the events to another table with **Send table data**, then point Lookup rows at that table (see [Using campaign events in another table](#campaign-events-table)).

### Can I access Campaign Analytics data via Clay's API or a third-party tool?

The Campaign Analytics dashboard — which shows aggregated engagement metrics such as open rates, click-through rates, and reply rates — is not accessible via Clay's public API. There is no API endpoint that returns the data shown on that page.

To access campaign activity data for reporting, use the **Campaign Events table**. It records sends, bounces, replies, and other activity as individual rows. Because it is a standard Clay table, you can export it or build automations on top of it.

**For batch reporting across campaigns:** Open each campaign's events table, click `Tools` → `Export` → `Download CSV`. The export includes all rows visible in the current view and does not consume credits. Combine the exports from multiple campaigns in a reporting tool (Google Sheets, Excel, or a BI tool) for aggregated analysis.

**For automated reporting on Audiences-powered sequences:** On Growth and Enterprise plans, add an `HTTP API` action column to the workspace-wide events table and turn on `Auto-run` to send each event row to your reporting endpoint. See [How do I send Sequencer campaign data to Snowflake or another data warehouse?](#how-do-i-send-sequencer-campaign-data-to-snowflake-or-another-data-warehouse).

**For automated reporting on table-based Sequencer v1 campaigns:** Configure a custom webhook under `Advanced settings`.

### I ran Pause lead in campaign, but my table still shows the lead as INPROGRESS. Did the pause work?

Check the `Pause lead in campaign` cell for that row. If it shows a ✅ message, the pause went through, even if a status column in your table still says `INPROGRESS`. The Clay Sequencer `Pause lead in campaign` action pauses the lead in the campaign but doesn't re-run or update any other column in your table. A column that tracks lead status keeps the value from its last run (for example, `INPROGRESS`) after the lead is paused, so the table can look like nothing happened.

The `Pause lead in campaign` cell shows one of these success messages:

-   `✅ Lead paused in campaign`: the lead was paused in the campaign you selected.
-   `✅ Lead paused in N/M campaigns`: you selected `All campaigns`, and the lead was paused in N of the M campaigns they're enrolled in.

The `Pause lead in campaign` action takes two inputs: `Campaign` (a dropdown of your campaigns, including an `All campaigns` option that pauses the lead in every campaign they're in) and `Lead email address`. Any other inputs you map to the action, such as a static `paused = true` field, are ignored.

### Can I see open rate, click-through rate, or bounce rate broken out per email step in my sequence?

The **Analytics** tab shows open rate, click-through rate, and other engagement metrics as campaign-level totals only — there is no per-step breakdown in that view.

For per-step analysis, use the campaign events table. Each event includes a `sequence_number` value identifying which email in the sequence it came from:

-   **Bounce rate per step**: `EMAIL_BOUNCE` events always carry `sequence_number`. Filter the events table by `sequence_number` and compare sent versus bounced counts for that step.
-   **Open rate and click-through rate per step**: `EMAIL_OPEN` and `EMAIL_LINK_CLICK` events also carry `sequence_number`, but only appear when HTML email tracking is enabled (`Advanced settings` → `Track email opens (Requires HTML)` and `Track link clicks (Requires HTML)`). With tracking on, filter by `sequence_number` to calculate open and click rates per step.

To extract `sequence_number` as a standalone column, click any Campaign event cell, find `sequence_number` in the Cell details panel, and click **Add as column**.

### Why is the Bounce rate in my campaigns list different from the Sender and Recipient bounce rates in the Analytics tab?

The **Bounce rate** column in the Sequencer campaigns list and the bounce cards in the **Deliverability** section of a campaign's `Analytics` tab count bounces differently, so the numbers often won't match. The campaigns list combines every bounce into one rate, while the Deliverability section splits bounces into sender-side and recipient-side rates.

The Sequencer bounce metrics are calculated as follows:

-   **Bounce rate** (campaigns list): all bounces for the campaign — sender bounces plus recipient bounces — divided by emails sent. It's shown as a percentage with the total bounce count in parentheses, for example `2.2% (4)`. This column always uses the campaign's lifetime totals and isn't affected by any date range.
-   **Sender bounce rate** (Deliverability section): emails that bounced for sender-side reasons, such as mailbox authentication or reputation problems, divided by emails sent — shown as, for example, "2 of 180 sent". The email provider flags which bounces are sender-originated.
-   **Recipient bounce rate** (Deliverability section): emails that bounced on the recipient side, such as bad or unreachable addresses, divided by emails sent. This is every bounce that isn't a sender bounce.
-   **Delivery rate** (Deliverability section): emails sent minus all bounces, divided by emails sent. The number under it is the total bounce count.

The Deliverability section reflects the date range selected in the campaign's `Analytics` tab; the campaigns list Bounce rate does not.

**Example:** A campaign has sent 180 emails, with 2 sender bounces and 2 recipient bounces. The Deliverability section shows a Sender bounce rate of 1.1% (2 of 180 sent) and a Recipient bounce rate of 1.1% (2 of 180 sent). The campaigns list shows a Bounce rate of `2.2% (4)`, because 4 total bounces ÷ 180 sent = 2.2%. If the numbers still don't line up, check the date range in the `Analytics` tab — the campaigns list always counts the campaign's full history.

The separate Sender bounce rate and Recipient bounce rate cards appear in the Analytics tab of people-based (V2) campaigns; table-based (V1) campaigns don't show this sender/recipient split.

### How are replies categorized in the Campaign Events table?

Each time a reply is categorized, a `LEAD_CATEGORY_UPDATED` event is written to the campaign events table. Categorization happens two ways: a user or teammate selects a category from the dropdown in the campaign's **Replies** tab or global inbox, or AI auto-categorization assigns a label automatically (enabled for all campaigns by default). Sends and sequence steps do not trigger this event — it only fires when a reply's category is set or changed.

Smartlead assigns leads into one of the following categories:

1.  Interested
2.  Meeting Request
3.  Not Interested
4.  Do Not Contact
5.  Information Request
6.  Out Of Office
7.  Wrong Person
8.  Uncategorizable by Ai
9.  Sender Originated Bounce

### How do I handle replies from leads?

Replies are available in the `Replies` tab of your campaign and in the campaign events table. You can reply directly from Clay using the `Reply to lead in campaign` enrichment in the campaign events table.

### Can I set a different reply-to address for my Clay Sequencer emails?

No. Clay Sequencer doesn't have a reply-to setting, so you can't set a reply-to address that's different from the sending account. Replies to a Sequencer campaign email always go back to the mailbox that sent it. For example, if a rep sends from `joel@yourdomain.com`, a lead's reply arrives in the `joel@yourdomain.com` inbox — you can't have it go to a shared inbox such as `recruiter@yourdomain.com` instead.

To get every lead reply into a shared inbox while the rep's sending account still sends the campaign emails, forward replies automatically with the `Forward lead email in campaign` enrichment:

1.  Open your campaign's events table (click the campaign name at the top of the campaign page and select **View events**).
2.  Add the `Forward lead email in campaign` enrichment.
3.  Map **Campaign ID** and **Lead ID** from the event row, and set **Recipient email addresses** to the shared inbox — you can type an address such as `recruiter@yourdomain.com` directly or map a column. Recipients don't need a Clay seat.
4.  Add an `Only run if` condition so the column only runs on rows where `Event type` is `EMAIL_REPLY`.
5.  Run the column on one `EMAIL_REPLY` row and confirm the reply arrives in the shared inbox, then turn on `Auto-run`.

You can also answer leads directly from Clay in the campaign's `Replies` tab or with the `Reply to lead in campaign` enrichment. To forward each reply to the rep assigned to the sending account instead of one shared inbox, see [Why does Get rep email show "No rep assigned" for my Outlook or Google sending accounts?](#why-does-get-rep-email-show-no-rep-assigned-for-my-outlook-or-google-sending-accounts).

### Why does Get rep email show "No rep assigned" for my Outlook or Google sending accounts?

The **Get rep data** enrichment (the `Get rep email` column in the campaign events table) only returns a rep for SmartSender accounts purchased through Clay. Assigning a rep to a sending account is supported for SmartSender accounts only — sending accounts you connect yourself through `Microsoft Outlook OAuth` or `Google OAuth` can't have a rep assigned. For those accounts, the `Get rep email` column shows **No rep assigned**, so a `Forward lead email in campaign` column that uses its output has no recipient to forward replies to.

If a connected sending account is the rep's own inbox, replies already arrive in that inbox and no forwarding is needed. To forward replies from connected Outlook or Google sending accounts to each rep's primary email, build your own sender-to-rep mapping:

1.  Create a separate Clay table with two columns: `Sender email` and `Rep primary email`. Add one row for each sending account. If a rep owns several sending accounts, map each one to the same primary email.
2.  In the campaign events table, add a **Lookup single row in other table** column that matches the event's `Sender email address` column (the sending account — not the lead's email) to the `Sender email` column in your mapping table.
3.  In your `Forward lead email in campaign` column, set **Recipient email addresses** to the `Rep primary email` value returned by the lookup, instead of the `Get rep email` output. Keep Campaign ID and Lead ID mapped from the event row.
4.  Run the forward column on one `EMAIL_REPLY` row and confirm the email reaches the correct rep's inbox.
5.  Add an `Only run if` condition so the forward column only runs on `EMAIL_REPLY` events where the lookup returned a primary email, then turn on `Auto-run`. Replies from sending accounts that aren't in your mapping table are skipped instead of forwarded.

### Why are forwarded Sequencer replies landing in spam or showing a "Be careful with this message" warning?

When you forward a lead's reply from Clay Sequencer, whether with a `Forward lead email in campaign` column or the forward option in the global inbox, the forwarded email is sent **from the sending account** that received the reply. That's the inbox on your sending domain (for example, `joel@yoursendingdomain.com`), not Clay or your rep's primary address. The forward also uses that sending account's sender name. Clay doesn't have an option to change the from address or sender name on forwarded emails.

If your sending accounts are on a different domain from your company's primary email, and their sender name matches a person in your organization, your company's email security can treat the forward as possible impersonation. In Gmail, the rep sees a yellow **"Be careful with this message"** banner saying the sender "isn't part of your organization but is using the same name as an account in your organization." Depending on how your email admin has configured this protection, these messages are kept in the inbox with the warning, moved to spam, or quarantined. This comes from your organization's email security settings. It doesn't mean your campaign emails to leads are being flagged as spam.

To stop forwarded replies from being flagged:

1.  **Ask your email admin to trust your sending domains.** In Google Workspace, the relevant protection is **Protect against spoofing of employee names** under Gmail's **Safety** → **Spoofing and authentication** settings in the Admin console. Your admin decides how that protection treats mail from your Clay sending domains, for example by adding those domains as approved senders so forwards reach reps' inboxes.
2.  **Or change the sender name on the sending account** so it doesn't exactly match the rep's name in your organization's directory. For purchased email accounts, see [How do I change the sender name or other details on a purchased email account?](buying-email-accounts.md#how-do-i-change-the-sender-name-or-other-details-on-a-purchased-email-account). Leads see this sender name too, so weigh this against how you want your campaign emails to appear.

After the change, forward one `EMAIL_REPLY` row to a rep and confirm it arrives in their inbox without the warning.

### Why does the reply body show HTML instead of plain text?

This is expected. When a lead replies using an HTML-capable email client like Microsoft Outlook, the reply arrives in HTML format. The `Reply Message` field in your campaign events table includes two sub-fields:

-   `Html`: the raw HTML body as sent by the lead's email client
-   `Text`: a plain text version of the same content

To work with the reply as clean text — for example, when mapping it to a CRM note or passing it to an AI action — use the `Text` sub-field instead. If you prefer to use `Html` and strip the tags, add a formula column to do so.

**To read an HTML reply the way the lead's email looked:** click the cell to open the Cell details panel, then click **View HTML** next to the `Html` value. The **HTML preview** window shows the email rendered as it would appear in an inbox. Scripts in the email don't run, and links open in a new tab. To see the raw HTML source, turn off the **HTML viewer** switch (it's on by default); a **Copy** button appears so you can copy the source.

The **View HTML** button appears in the Cell details panel for any field whose name contains "html" (for example, `Html` or `body_html`) and whose value starts with `<` and ends with `>`. This includes HTML in bounce notifications and other campaign event data, not only replies.

### Useful links

-   [Smartlead documentation](https://helpcenter.smartlead.ai/)
-   [Buying email accounts in Clay](buying-email-accounts.md)
-   [Clay email sequencer pricing](https://www.clay.com/pricing)
-   [Clay community forum](https://community.clay.com/)
