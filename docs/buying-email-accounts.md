---
title: Buying email accounts in Clay
description: Protect your domain reputation while scaling cold outreach — buy
  alternative domains and email accounts directly in Clay using Clay credits.
last_synced: 2026-04-26T01:39:42.909Z
---

# Buying email accounts in Clay

Protect your domain reputation while scaling cold outreach — buy alternative domains and email accounts directly in Clay using Clay credits.

Cold outbound often requires sending a high volume of emails to inboxes that may not engage — and over time, that can damage the reputation of the domain you're sending from. Buying email accounts in Clay lets you scale your sending capacity by purchasing alternative domains and email accounts directly with Clay credits, without sacrificing deliverability.

**Available on Growth and Enterprise plans.** In the `Add email accounts` modal, workspaces without purchase access see `Available on Growth+` and can select `Explore upgrade options`.

## ‍**Buying email accounts**

Open `Sequencer`, go to `Email accounts`, and click `Add email account`. Select `Buy managed accounts`, then click `Continue`.

1.  **Choose a provider and search for domains.** Select `Gmail` for Google Workspace mailboxes or `Outlook` for Microsoft 365 mailboxes. Clay starts the search with your workspace's company domain. Enter a brand term or domain variation to search for available `.com` domains, then select domains from the results. You can include up to 50 domains in one order, with up to 5 inboxes per domain.
    -   Open `How many domains do I need?` and enter `Weekly sends` to estimate how many domains to buy, or enter `Domains` to estimate weekly sends. The estimate uses the default sending schedule and the inbox count shown in the calculator tooltip, with a 5% availability buffer. Changing the inbox count in the order preview doesn't change the calculation.
    -   The order preview shows the selected domains, inbox counts, yearly domain prices, and monthly inbox prices.
2.  **Add personas.** Use `Assign user` to link each persona to an existing Clay workspace user. Clay pulls in their first name, last name, and profile picture when available. You can edit the names and upload a different picture before checkout. Every persona needs a name and picture before you can order. The linked user receives replies for those accounts. You can [reassign the accounts](#can-i-reassign-a-purchased-email-account-to-a-different-rep) after purchase.
    -   `Auto-balance personas` is on by default. Turn it off to assign accounts manually per domain or customize email prefixes. Each prefix must be unique within a domain.
3.  **Add contact details.** Enter the email, first and last name, company name, mailing address, and phone number for the order. Set `Forwarding domain` to the website where purchased domains should redirect, usually your company's primary domain.
4.  **Review your order summary.** Check the yearly and monthly charges in Clay credits, then confirm the purchase.

![](https://cdn.prod.website-files.com/687e604972375496b891fe58/69c6b5ea48b4f4c966867201_Buying%20Email%20Accounts%20in%20Clay%20\(1\).png)

After you confirm the order, you can track provisioning in `Account orders`. When the order is `Active`, the inboxes appear in `Email accounts` and warmup starts automatically.

## **Ramping up new accounts**

When Clay manages the send limit, you can start sending when a new inbox arrives, at a reduced daily limit. Clay gradually raises the limit to 20 sends per day. Day 1 is the UTC calendar day the order is fulfilled.

| Inbox age | Daily send limit |
| --- | --- |
| Days 1 to 3 | 3 |
| Days 4 to 6 | 4 |
| Days 7 to 9 | 6 |
| Days 10 to 12 | 9 |
| Days 13 to 15 | 12 |
| Days 16 to 18 | 15 |
| Days 19 to 20 | 18 |
| Day 21 onward | 20 |

A managed account below 20 sends per day shows `Warming`. Its `Update send limit` control is disabled. If you select purchased and connected accounts together and update their send limits, Clay skips the accounts whose limits it manages.

## **Managing your orders**

In `Sequencer → Account orders`, each row tracks one domain's order. `Placing order` and `Pending fulfillment` mean that the inboxes are being set up. `Active` means the inboxes are ready in `Email accounts`. Expand a row to see its `Status history` and `Payment history`, including any failure details. For an `Active` order, the expanded row also shows `Account admin`, the email address of the admin for the order's purchased domain. If Clay can't look up the admin, `Account admin` shows `—`. The row shows `Next billing` when another charge is scheduled and `Lifetime payments` for charges so far.

If you have permission to manage the order, `Cancel order` in an active order's menu removes its email accounts and stops recurring charges. The order then shows `Canceled`. In workspaces with credit budgets enabled, use `Change budget` on an order with an upcoming charge to choose which budget will cover future payments.

## **FAQs**

### **Can I add more email accounts to a domain after I've purchased it?**

The `Buy managed accounts` purchase flow only shows new domains, even if you bought fewer than 5 inboxes on an existing Clay domain. Choose how many inboxes you need on each new domain before checkout. To increase capacity later, buy another domain or [connect a mailbox you already own](connect-your-own-email-accounts.md).

### **What happens if I cancel a domain before the year is up? Will I get a refund?**

Clay does not offer partial refunds for domains cancelled before the end of their yearly billing period.

### **What happens if I delete one email account within a domain?**

If your workspace offers individual mailbox deletion, check the confirmation dialog before proceeding. Deleting a purchased mailbox is permanent. To remove the entire domain's order, use `Cancel order` in `Account orders`. That removes all mailboxes on the order.

If someone leaves your team, consider [reassigning their mailbox](#can-i-reassign-a-purchased-email-account-to-a-different-rep) so the new assignee can receive replies.

### **Can I transfer a domain I bought through Clay?**

Clay manages DNS for purchased domains. Contact Clay support before canceling the order or deleting mailboxes to confirm whether the domain is eligible for a manual transfer and how to proceed.

### **How are credit costs calculated?**

Credit costs are calculated using your workspace's cost-per-credit (CPC) against target prices of **$4.50/account/month** and **$15/domain/year**.

Each monthly email account renewal charges for the purchased email accounts that still exist on your order when the renewal is billed, not the number you originally bought. Email accounts that have been deleted aren't included in later renewal charges.

### **What happens if I don't have enough credits when my email accounts or domains renew?**

Purchased email accounts and domains renew on their own schedule, separate from your plan's monthly credit refresh. So a renewal can come due before your new credits arrive. If your workspace doesn't have enough credits to cover a renewal:

-   The order is not cancelled. Clay records the renewal as a failed billing attempt.
-   Your purchased email accounts keep working: they still send and receive email, so replies keep coming in.
-   Clay retries the charge once a day until it succeeds. There is no limit on retries, and Clay doesn't suspend or cancel the email accounts while it retries.
-   When your workspace has enough credits again, for example after your plan's monthly credits refresh or after you buy more credits, the next daily retry charges the renewal.

**Example:** Your email account renewals are due November 18, but your plan's credits refresh November 20. The November 18 charge fails and Clay retries it once a day. Once the November 20 credits arrive, the next daily retry goes through, and your email accounts keep working the whole time.

### **Can I change the renewal date of my purchased email accounts or domains?**

No. You can't change the renewal date of purchased email accounts or domains. If a renewal is due before your monthly credits refresh, Clay retries the charge once a day until it succeeds, and your email accounts stay active in the meantime (see [What happens if I don't have enough credits when my email accounts or domains renew?](#what-happens-if-i-dont-have-enough-credits-when-my-email-accounts-or-domains-renew)).

### **What happens to my purchased email accounts if I downgrade my plan?**

Buying email accounts requires a Growth or Enterprise plan, but what happens to accounts you've already bought depends on the plan you downgrade to:

-   **Downgrading to Launch (or another plan that includes Sequencer):** Your purchased email accounts and domains stay active and keep renewing in credits. You can keep using them in campaigns and receiving replies. You just can't buy new email accounts until you upgrade back to Growth or Enterprise. Make sure your new plan gives you enough credits to cover the renewals.
-   **Downgrading to the Free plan:** The Free plan doesn't include Sequencer. All campaigns are paused, warmup is turned off, and your purchased email accounts are cancelled and deleted permanently. Their recurring charges stop and there's no prorated refund. Upgrading again later doesn't bring the deleted email accounts back.

### **Do I need to warm up purchased accounts myself?**

Clay starts warmup when it provisions your purchased accounts and manages their warmup settings. See [Ramping up new accounts](#ramping-up-new-accounts) for the managed daily send limits and [Email warmup](email-warmup.md) for the settings on accounts you connect yourself.

### **What does Clay manage for purchased email accounts?**

For email accounts purchased directly through Clay, Clay manages the core sending infrastructure for you, including:

-   Provisioning the sending domains and mailboxes
-   Configuring DNS and email authentication, including SPF, DKIM, and DMARC
-   Automatically enabling warmup during provisioning
-   Monitoring domain deliverability and mailbox reputation — visible as the **Reputation** percentage next to each account in `Sequencer → Email Accounts`

As with any outbound email program, deliverability also depends on factors such as list quality, sending volume, bounce rates, and recipient engagement.

### **How do I change the sender name or other details on a purchased email account?**

From `Sequencer → Email Accounts`, find the mailbox you want to edit. Click the **⋯** button on the far right of the account row, select **Update sender variables**, and update the **From name** (the sender display name shown to recipients), **Signature**, or any custom sender variables your workspace has configured. Click **Save** to apply the changes.

For Outlook email accounts, the **From name** is read-only and shows "This field can't be changed for Outlook." The **Signature** can still be updated.

### **Can I change the email address of a provisioned mailbox?**

No. The email address assigned to each mailbox at purchase (for example, `d.henriksen@cyberarkoselabs.com`) is permanent and cannot be changed after provisioning. You can update display-level details such as the **From name** and **Signature** using **Update sender variables** — see [How do I change the sender name or other details on a purchased email account?](#how-do-i-change-the-sender-name-or-other-details-on-a-purchased-email-account) for those steps — but the underlying email address is fixed.

The profile picture set for the persona at checkout also can't be changed after purchase.

If you need a different email address, purchase a new domain and select the desired email prefix during checkout.

### **Can I reassign a purchased email account to a different rep?**

Yes. If a rep leaves or a new rep joins, a workspace Admin can change which workspace user a purchased email account is assigned to. Replies to that email account then go to the newly assigned user.

1.  Go to `Sequencer → Email Accounts`.
2.  Click the **⋯** menu on the purchased email account's row.
3.  Select **Assign to user** and choose a member of your workspace.

Only users with the **Admin** workspace role can reassign purchased email accounts. The user you assign must already be a member of your Clay workspace — invite a new hire to the workspace first, then assign the email account to them.

Reassigning a purchased email account changes only who it's assigned to. It doesn't change the email address, **From name**, or profile picture, so a rep's email account (for example, `kyle@`) can't be renamed for a new rep (for example, `newrep@`). To send under a new rep's own name and address, buy new email accounts with a persona for that rep. See [Ramping up new accounts](#ramping-up-new-accounts) for the sending limits after provisioning.

### **Where are the purchased email accounts from?**

Clay fulfills orders through Smartlead, which in turn uses Zapmail to provision and manage the email accounts.

### **How can I look up the rep's details for a purchased account?**

Use the **Get rep data** enrichment in a Clay table. Provide the SmartSender account email address as the input — the action returns the rep's email address and full name (when available). This is useful for personalizing campaign messages with the sender's name. To send a lead's reply to a rep's inbox, see [Forward replies to a rep](automate-campaign-events.md#forward-replies-to-a-rep).

### **How do I see or download attachments from replies to my purchased email accounts?**

Files that leads attach to their replies (for example, photos or PDFs) can't be opened or downloaded in Clay. The campaign's `Replies` tab and the `Global inbox` show the reply message, but not its attached files. To view and download attachments on replies sent to an email account purchased through Clay, sign in to that mailbox directly.

**Get authentication info** is available only for email accounts purchased through Clay, and only workspace admins and owners can see it.

1.  Go to `Sequencer → Email Accounts`.
2.  Click the **⋯** menu next to the purchased email account and select **Get authentication info**.
3.  A window titled with the account's email address shows the account's **Password** and a **Security code**. The security code is one-time and expires at the time shown below it (**Expires** followed by a date and time), so use it right away. If the email account is the admin mailbox for its domain's active order, a **Domain admin** badge appears next to the email address at the top of the window. Hover over the badge to see "This mailbox is the admin for the domain." The badge doesn't appear for other email accounts, and the password and security code show either way.
4.  Sign in to the mailbox with the account's email address, the password, and the security code. Purchased email accounts are Google Workspace or Microsoft 365 mailboxes, so sign in through Gmail or Outlook on the web, depending on the account's provider.
5.  Open the lead's reply in the mailbox to view, download, or forward its attachments.

To get a fresh security code while the window is open, click **Get new code**. Once a code expires, the field shows `Code expired`. If you're signed out of the mailbox later, select **Get authentication info** again to get a new security code.

For email accounts you connected yourself through Google OAuth, Microsoft Outlook OAuth, or SMTP, open the lead's reply in that mailbox as usual to access its attachments.

### **How do I sign in to the admin account for a domain I bought through Clay?**

Workspace admins can get the sign-in details for a purchased domain's admin account from `Account orders`.

1.  Go to `Sequencer → Account orders`.
2.  Click the **⋯** menu on the domain's order and select **Get admin authentication info**. The option is disabled for orders that aren't `Active`. Admin sign-in from `Account orders` is currently available for Google Workspace domains only: for an `Active` order on a Microsoft Outlook domain, the option is disabled, and hovering over it shows `Coming soon for Outlook domains`.
3.  A window titled with the domain name, with a **Domain admin** badge, shows the admin account's **Email**, **Password**, and **Security code**. The security code expires at the time shown below it (**Expires** followed by a date and time), so use it right away. If the code shows `Code expired`, click **Get new code**.
4.  Sign in to the admin account with the email, password, and security code.

If the window shows `Admin login isn't available for this domain.`, Clay couldn't find an admin login for that domain's order.

### **Why does my sender's name appear with extra characters in Outlook?**

If a persona's first name is fewer than 4 characters (for example, "Sam"), Outlook recipients may see the name padded to 4 characters (for example, "Sama"). Zapmail, the email provisioning provider behind purchased Clay email accounts, requires all account sender names to be at least 4 characters long. Because Outlook does not allow the sender display name on a provisioned account to be updated after creation, the padded name persists for Outlook recipients.

Gmail and other email clients are not affected — they display the sender name exactly as entered in Clay.

To ensure the sender name appears as expected across all inboxes, use a first name of 4 or more characters when setting up personas for purchased email accounts.

### **Can I provision Clay inboxes on a domain I already own?**

No. The `Buy managed accounts` flow can only provision inboxes on new domains purchased through Clay — it cannot attach inboxes to a domain you already own.

If you want to send from an existing domain, create the mailbox through Google Workspace or Microsoft 365 and connect it to Clay under **Sequencer → Email Accounts** using Google OAuth, Microsoft Outlook OAuth, or SMTP. See the [Connect your own email accounts](connect-your-own-email-accounts.md) for connection instructions.

### **Can I use email aliases (like name+eventname@example.com) to scale my sending?**

No. An alias such as `name+eventname@example.com` routes to the same underlying mailbox as your primary address — it is not a separate mailbox. Because aliases share the same inbox, they do not provide independent sending reputation, daily send capacity, or warmup. Using multiple aliases does not increase your total daily throughput or protect your primary domain's reputation the way separate mailboxes do.

To scale your campaign sending capacity, buy additional email accounts directly in Clay using the `Buy managed accounts` flow described above, or connect additional mailboxes via Google OAuth, Microsoft Outlook OAuth, or SMTP. Each connected account has its own independent daily sending budget and sender reputation. See the [Connect your own email accounts](connect-your-own-email-accounts.md) for connection options.
