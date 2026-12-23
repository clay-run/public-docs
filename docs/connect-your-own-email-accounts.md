---
title: Connect your own email accounts
description: How to connect Google Workspace, Microsoft 365, personal Gmail, or SMTP mailboxes you already own as Sequencer sending accounts via OAuth, a Personal Gmail app password, manual SMTP, or bulk CSV upload, how to reconnect or bulk-delete accounts with auth errors, and what happens to connected accounts when you downgrade to the Free plan.
last_synced: 2026-11-19T19:10:36.670Z
---

# Connect your own email accounts

Connect email accounts you already own — Google Workspace, Microsoft 365, or any mailbox that supports SMTP — and use them as sending accounts for your sequences.

Clay can sell you managed sending accounts, and it can also send from mailboxes you already own. Bringing your own accounts means you keep the domain, the DNS, and the mailboxes, and you connect each one to Clay once. Two paths cover almost everything: OAuth for Google Workspace and Microsoft 365, and SMTP for other providers or for migrating a batch of accounts in one go.

**Note:** Sequences send through Clay’s email integration partner, Smartlead, so the credentials you connect are shared securely with Smartlead. Accounts you connect sit at the workspace level, which means any sequence in the workspace can select them as senders. The connection modal links both the Smartlead privacy policy and Clay’s trust center if you want the detail on how that data is handled.

## When to bring your own

Two situations make connecting your own accounts the right call:

-   Sending from your real main domain — a good fit when the people you're writing to already recognize your company, and worth watching closely on bounce and spam rates.
-   Migrating mailboxes you already bought from another vendor, so you can keep using accounts that are already warmed and paid for.

Bringing your own accounts also means the surrounding infrastructure stays with you. DNS records (SPF, DKIM, and DMARC), the warmup decision, and domain-level health are yours to manage, because Clay doesn't control the accounts.

Domain deliverability monitoring is available for accounts purchased through Clay. For your own accounts, keep an eye on the bounce rate in sequence analytics and keep daily volume conservative per mailbox. [Deliverability and domain health](https://university.clay.com/docs/sequencer-deliverability) covers the numbers to watch and where to find them.

| Method | Best for | Admin authorization |
| --- | --- | --- |
| Gmail (OAuth) | Google Workspace mailboxes on a domain you administer | Yes — once per Workspace |
| Outlook (OAuth) | Microsoft 365 mailboxes on a domain you administer | Yes — once per organization |
| Personal Gmail | A personal Gmail mailbox ending in `@gmail.com` or `@googlemail.com`, connected with a Google app password | No |
| Manual SMTP setup | A single mailbox on any provider that supports SMTP and IMAP | No |
| Bulk CSV upload | Migrating many mailboxes you already bought elsewhere | No |

Every method starts in the same place:

1.  Open `Sequencer` in the sidebar and go to the `Email accounts` tab.
2.  Click `Add email account`.
3.  Under `How do you want to set up your sending accounts?`, choose `Bring your own accounts`, then click `Continue`.
    -   This step only appears if managed accounts are enabled for your workspace. If they aren't, the modal opens straight to the list of connection methods and you can skip it.
    -   If managed accounts are enabled but your plan doesn't include them, `Buy managed accounts` appears locked with an `Available on Growth+` prompt, and `Bring your own accounts` is already selected for you.
4.  On the `Connect your email accounts` step, select a method and click `Continue`.

## Connect with Google OAuth

Before the first mailbox on a domain can connect, a Google Workspace admin authorizes the Clay Sequencer app in the Admin panel. It's a one-time step per Workspace, so if a colleague has already done it for your domain, go straight to connecting the account.

1.  Select `Gmail (OAuth)` and click `Continue`.
2.  On `Have you updated your Google Workspace settings to allow Sequencer connections?`, pick the answer that matches your situation.
    -   `Yes, it's already set up` — the app was authorized previously, and clicking `Continue` takes you to sign-in.
    -   `No, I need to configure it now` — reveals the admin steps below. You'll need Workspace admin access, and the modal also includes a video walkthrough.
3.  In the `Search for Clay Sequencer` step, copy the Clay Sequencer Client ID with the copy button next to it. Your admin needs it to find the app.

### Authorize the Clay Sequencer app in Google Workspace

1.  Open your Google Workspace Admin panel — the modal links directly to it — and go to `Security` → `API Controls` → `App Access Control`.
2.  Click `Configure new app`.
3.  Paste the Client ID into the search bar and click `Search`.
4.  Select `Clay Sequencer (Web)` from the results.
5.  Choose which organizational units the authorization covers — either `All in [your org] (all users)` or the specific units holding the domains you want to send from — then click `Continue`.
6.  Under Access to Google Data, select `Trusted`, then click `Continue`.
7.  Review the summary and click `Finish`.

Google can take up to 24 hours to apply the change across the Workspace. If a connection attempt returns an access-denied error in that window, the authorization is fine — it just hasn't reached every account yet, so wait and try again.

If connecting still fails more than 24 hours after your admin finished, reach out through the `Help` button with the address you're trying to add and Clay support can look into it.

### Connect the account

1.  Back in the modal, click `Continue` to reach the `Connect your email account` step.
2.  Decide who can see the account using the `Only show to me and workspace admins` toggle. On — the default — means `This email account will only be visible to you and workspace admins`; switching it off means `This email account will be visible to all workspace editors`.
3.  Click `Connect your Google account`, sign in, and grant access.
4.  The last step is `Enable email warming to improve deliverability`. At the top, a `Do not warm your main domain` warning reads `Turn warming on for secondary domains only. Warming your main domain can harm its reputation.` The Google accounts you just connected are listed unchecked, so the button reads `Continue without warming` and clicking it leaves warmup off. To warm an account on a secondary domain, check it and the button changes to `Enable warming`. [Email warmup](https://university.clay.com/docs/email-warmup) covers how warmup works and how to turn it on later from the `Email accounts` tab.

## Connect with Microsoft OAuth

Microsoft follows the same shape, with one difference: instead of configuring the app in an admin console, Clay generates an admin consent URL for you to pass to your Microsoft 365 admin. Consent is granted once for the whole organization.

1.  Select `Outlook (OAuth)` and click `Continue`.
2.  On `Is your Microsoft 365 already configured?`, choose `Yes, it's already set up` or `No, I need to configure it now`.
3.  Under `Copy the admin consent URL`, copy the URL Clay has generated.
4.  `Share with your admin` — send the URL to whoever administers your Microsoft 365 tenant.
5.  `Admin grants consent` — the admin opens the URL and grants consent on behalf of the organization.
6.  Click `Continue`, set the `Only show to me and workspace admins` toggle, then click `Connect your Microsoft account` and sign in.
7.  Finish on the `Enable email warming to improve deliverability` step — the same last screen as the Google path, with the same `Do not warm your main domain` warning. The Microsoft accounts you just connected are listed unchecked, so the button reads `Continue without warming` until you check an account on a secondary domain, which changes it to `Enable warming`.

If the consent page returns a server error, that's usually a temporary hiccup rather than a sign the consent failed. Try connecting through OAuth anyway — and if the connection doesn't go through either, have your admin open the URL again a few minutes later.

## Connect a personal Gmail account

Use the `Personal Gmail` method to connect a personal Gmail mailbox — an address ending in `@gmail.com` or `@googlemail.com` — to Sequencer with a Google app password. Clay sets up the Gmail mail servers for you, so you don't enter any SMTP or IMAP settings, and there's no admin authorization step. For a Google Workspace address on your own domain, use `Gmail (OAuth)` instead.

Google only offers app passwords once 2-Step Verification is turned on for the Google account, so turn it on before you start if it isn't already.

1.  Select `Personal Gmail` and click `Continue`.
2.  On the `Connect personal Gmail` step, fill in `Sender name` and `Gmail address`. If you signed in to Clay with a Gmail address, both fields are prefilled with your name and email, and you can still edit them.
3.  Create an app password in your Google account. The `How to get an app password` guide next to the form links to each Google page:
    1.  Turn on 2-Step Verification (skip this if it's already on).
    2.  Open Google's `App passwords` page.
    3.  Name the app password `Clay` and click `Create`. The name helps you find and revoke it later.
    4.  Copy the 16-character app password. Google shows it only once.
4.  Paste the app password into `App password`. It works with or without the spaces Google shows.
5.  Decide who can see the account using the `Only show to me and workspace admins` toggle. On — the default — means `This email account will only be visible to you and workspace admins`; switching it off means `This email account will be visible to all workspace editors`.
6.  Click `Connect account`.
7.  Finish on the `Enable email warming to improve deliverability` step. The personal Gmail account you just connected is already checked for warming; uncheck it if you don't want to warm it. [Email warmup](https://university.clay.com/docs/email-warmup) covers how warmup works.

If Google rejects the login, the form shows `Google didn’t accept the password. Use a 16-character app password, not your Gmail password.` This usually means the normal Gmail password was entered instead of an app password — create an app password with the steps above and try again. Any other failure shows `Couldn’t connect this Gmail account. Try again.`

If you can't find the `App passwords` page in your Google account, check that 2-Step Verification is on. If you change your Google password, create a new app password for Clay.

## Connect via SMTP

SMTP is the most hands-on of the connection methods and the one to reach for when OAuth isn't an option: a provider without an OAuth path, or a batch of mailboxes you're migrating in. There's no admin authorization step, because you supply the mail server details and credentials yourself. Where Google or Microsoft OAuth is available, it's the easier route.

### Add one account manually

1.  Select `Manual SMTP setup` and click `Continue`.
2.  Fill in the `SMTP settings` and `IMAP settings` sections with the fields below.
3.  Click `Add account`, then choose whether to enable warmup on the `Enable email warming to improve deliverability` step.

| Section | Field | What goes in it |
| --- | --- | --- |
| SMTP settings (sending) | Sender name | The sender name recipients see |
| SMTP settings (sending) | Sender email | The address sequences send from |
| SMTP settings (sending) | Username | The username the mail server expects, often the address itself |
| SMTP settings (sending) | Password | The mail server password, or an app password for Gmail mailboxes |
| SMTP settings (sending) | SMTP host | Your provider’s outgoing mail server |
| SMTP settings (sending) | SMTP type | SSL, TLS, or None. The SMTP port is set from the type you choose: 465, 587, and 25 respectively. |
| IMAP settings (receiving) | IMAP host | Your provider’s incoming mail server |
| IMAP settings (receiving) | IMAP type | SSL and TLS both use port 993, and None uses 143. |

Three provider-specific details to watch for:

-   For a consumer Gmail address, Clay fills in the SMTP and IMAP hosts for you. When the `Sender email` ends in `@gmail.com` or `@googlemail.com`, the `SMTP host` field is set to `smtp.gmail.com` and the `IMAP host` field to `imap.gmail.com`. Both fields stay editable, and a host you type yourself is never overwritten. If you change the `Sender email` to a non-Gmail address, the hosts Clay filled in are cleared. Google Workspace addresses on your own domain aren't filled in automatically, so enter `smtp.gmail.com` and `imap.gmail.com` yourself for those.
-   Gmail mailboxes need an app password for SMTP access rather than the normal account password. 2-step verification has to be turned on for the Google account before you can create one, and the app password option sits under it in your Google account security settings.
-   If you enter an Outlook or Office 365 hostname, the modal points you back to Microsoft OAuth. Outlook retired IMAP access in 2022, so OAuth is the path that works for those mailboxes.

### Upload accounts in bulk

1.  Select `Bulk CSV upload` and click `Continue`.
2.  On the `Upload a CSV` step, click `Download example CSV` to get a file with the exact structure, fill it in, and upload it. A file with a column missing returns `The uploaded CSV has missing or incomplete data`, and the example file is the quickest way to check the shape.
3.  On `Select accounts to import`, tick the addresses you want — everything is ticked by default — and click `Add accounts`.
4.  Choose whether to enable warmup on the `Enable email warming to improve deliverability` step.

Your CSV needs one row per mailbox, with these columns:

| Column | What goes in it |
| --- | --- |
| from_email | The address sequences send from |
| from_name | The sender name recipients see |
| user_name | The username the mail server expects, often the address itself |
| password | The mail server password, or an app password for Gmail mailboxes |
| smtp_host | Your provider’s outgoing mail server |
| smtp_port | 465 for SSL, 587 for TLS, 25 for none |
| imap_host | Your provider’s incoming mail server |
| imap_port | 993 for SSL and TLS, 143 for none |

Any accounts that don't import are listed back to you grouped by reason, so a whole batch with the same problem can be fixed in one pass. A rejected login is the most common one, and it's usually the app password point above.

## Reconnecting a disconnected account

Google and Microsoft revoke access tokens from time to time — after a stretch of inactivity, or as part of a routine security check. When that happens, the account shows `Auth error` in the `Status` column of the `Email accounts` tab, and hovering the badge tells you which credentials couldn't be verified.

An account in `Auth error` can't send or fetch replies until it's reconnected. Reconnecting is the action to take — the sends and replies waiting behind the account come through once it's reachable again, and pausing leads by hand doesn't speed that up.

1.  On the `Email accounts` tab, find the account and open its 3-dot menu.
2.  Click `Reconnect`.
3.  Sign in again with the same mailbox. The flow only accepts the address that's already connected, which keeps you from re-authenticating into a different inbox by accident.
4.  You'll see an `Email account reconnected` confirmation when it lands.

`Reconnect` appears on OAuth accounts in `Auth error`. If Clay shows **“Could not open the reconnect window. Allow pop-ups and try again.”**, allow pop-ups for Clay and click `Reconnect` again.

If you see **`You’re reconnecting [email address], but you signed in as [other email address].`**, the sign-in used a different mailbox. Start `Reconnect` from the original inbox's menu again and choose the email address shown for that inbox in `Email accounts`.

If **Reconnect** is available for a manually connected SMTP inbox, open it from the account menu and enter the current credentials and mail server settings. If you see **“Couldn’t reconnect this mailbox. Check the address and server settings and try again.”**, confirm that the address belongs to an SMTP inbox previously connected to this workspace and check its [SMTP and IMAP settings](#connect-via-smtp) before submitting again.

For an account added through `Manual SMTP setup` or `Bulk CSV upload` without a reconnect option, delete it and add it again with current credentials. For accounts purchased through Clay, contact Clay support and they'll resolve it on their side.

### Delete many accounts with auth errors at once

You don't have to delete SMTP accounts one at a time. If a whole batch of accounts added through `Manual SMTP setup` or `Bulk CSV upload` shows `Auth error` (for example, after a CSV upload with the wrong passwords), delete them together on the `Email accounts` tab, then add them again with corrected credentials:

1.  On the `Email accounts` tab, open the `Status` filter and tick `Auth error` so only those accounts are listed.
2.  Tick the checkbox next to each account, or tick the checkbox in the column header to select them all. Shift-click selects a range. You'll see `N of M selected` at the top right.
3.  Click `Actions`, then `Delete`.
4.  Confirm with `Delete` in the dialog. Campaigns stop sending from the deleted accounts.
5.  Add the accounts again through `Bulk CSV upload` with the corrected credentials.

Any workspace role except Viewer can delete email accounts. Accounts connected through SMTP or CSV can be added again after you delete them. Accounts purchased through Clay can't be added again, and deleting one deletes every account on the same domain, so contact Clay support about purchased accounts instead of deleting them.

## FAQs

### Why does an admin have to authorize the Clay Sequencer app at all?

Sequence sending comes with inbox warmup, which sends and receives mail on the account's behalf. That puts the app outside the scope Google and Microsoft will fully verify themselves, so the decision moves to the person who administers your domain instead. Every cold email sequencer that includes warmup works this way.

The practical upside is that it's a single step per Workspace or organization. Once it's done, every mailbox on the domain can connect without involving the admin again.

### Can I connect a personal Gmail or Outlook account?

Yes for personal Gmail. A personal Gmail mailbox — an address ending in `@gmail.com` or `@googlemail.com` — connects through the `Personal Gmail` method with a Google app password, as described in [Connect a personal Gmail account](#connect-a-personal-gmail-account).

Personal Outlook or Hotmail mailboxes can't be connected. OAuth connections (`Gmail (OAuth)` and `Outlook (OAuth)`) are for business mailboxes on a domain you administer, through Google Workspace or Microsoft 365, so a personal address can't be connected through OAuth.

That lines up with what works for cold outbound anyway: a domain you control is what lets you set DNS records, spread sending across several mailboxes, and protect your reputation over time.

### Can I connect a shared Outlook inbox to Sequencer?

No. Clay Sequencer can't connect a Microsoft 365 shared mailbox (shared inbox). When you connect with `Outlook (OAuth)`, you sign in with a Microsoft account, and Clay sends from that signed-in account's own address. Connecting a shared inbox with just its email address and password isn't the path either: Outlook retired IMAP access in 2022, so `Manual SMTP setup` points Outlook and Office 365 hostnames back to Microsoft OAuth.

Sending as a shared mailbox through another user's connection isn't supported either: a connected Outlook account always sends from its own address, and there's no option to pick a different "from" address.

To send from Sequencer, connect each sender as its own Microsoft 365 mailbox that can sign in, using `Outlook (OAuth)` as described in [Connect with Microsoft OAuth](#connect-with-microsoft-oauth).

### Will campaign emails show up in my Sent folder?

For accounts connected with Google or Microsoft OAuth, yes — sequence sends land in the mailbox's `Sent` folder alongside everything else you send. For SMTP accounts it depends on the mail server, and most don't copy messages sent over SMTP into `Sent`.

Either way, replies are fetched from the mailbox over IMAP and collected on the sequence's `Replies` tab, so you can answer from the same address the email went out from.

### Clay says the address is already in use — what now?

Smartlead allows an email address to be connected to one account at a time, so an address that was previously linked to another Smartlead account has to be released there before it can connect here.

If you have access to that Smartlead account, delete the address there and connect it again in Clay. If you don't, contact Clay support with the address you're trying to add and they can remove it for you.

### What happens to my connected email accounts if I downgrade to the Free plan?

The Free plan doesn't include Sequencer, so when a workspace moves to Free (or to any plan without Sequencer access), Clay deletes the email accounts you connected yourself — through Google OAuth, Microsoft OAuth, manual SMTP setup, or bulk CSV upload — from Clay and from Smartlead, Clay's email integration partner. Connected email accounts aren't kept in the workspace with warmup turned off; they're removed, and campaigns can no longer send from them. Deletion starts as soon as the plan change takes effect, with no grace period.

Before you confirm a cancellation or a downgrade to Free, the confirmation dialog lists the connected email accounts that will be disconnected. Downgrading to a plan that still includes Sequencer keeps your connected email accounts in place.

Email accounts purchased through Clay are handled separately: they're cancelled and deleted permanently when you downgrade to Free. See [What happens to my purchased email accounts if I downgrade my plan?](https://university.clay.com/docs/buying-email-accounts#what-happens-to-my-purchased-email-accounts-if-i-downgrade-my-plan).
