---
title: Campaign analytics and replies
description: Read a live campaign's lead funnel, reply sentiment, and per-lead activity feed, export sequence events to CSV, answer replies from Clay, and manage the workspace blocklist.
last_synced: 2026-11-17T20:56:43.909Z
---

# Campaign analytics and replies

Where to read the results of a live sequence — the lead funnel, reply sentiment, and the per-lead activity feed — plus how to answer replies and keep a blocklist.

A live sequence gives you three tabs for reading what came back. `Analytics` has the numbers, `Activity` has the event-by-event detail for every lead, and `Replies` is where you answer people. The `Sequencer` page adds workspace-wide versions of the first and the last of those, through the `Analytics` and `Inbox` buttons in its header, so you can also read across every sequence at once.

## Sequence analytics

Open a sequence and select `Analytics`. The date filter in the top right sets the window for the page:

-   `Today`
-   `Last 7 days`
-   `Last 30 days`
-   `This week`
-   `This month`
-   `Last month`
-   `Custom range`
-   `All time` — the default

If the sequence is running an A/B test, the `Variant` filter lets you narrow to one variant, and the `Compare` filter sets two of them side by side.

### Lead funnel

Four cards open the page. They always report the current state of every lead, whatever the date filter says.

| Card | What it counts |
| --- | --- |
| Processed | Leads that have entered the sequence, including queued and failed enrollments. |
| Enrolled | Leads that enrolled successfully and can receive emails. |
| Complete | Enrolled leads that reached a terminal state — replied, finished the sequence, bounced, or unsubscribed. |
| Paused | Leads that are paused right now. The card appears only when there are some. |

### The rest of the page

The remaining sections run down the page in this order.

| Section | What it reports |
| --- | --- |
| Lead status snapshot | Splits leads into In progress and Complete, then breaks them out further into Queued, one bar per step a lead is sitting on, Replied, Completed, Bounced, Unsubscribed, and Invalid enrollment. Paused leads stay in whichever bucket they belong to and show up as a hatched portion of it. |
| Sequence conversion | Reads across the sequence rather than across leads. For each step, how many enrolled leads received it and what happened there — Replied, Bounced, No reply yet, and Queued for sends still to come. |
| Replies | Reply volume and category, which the next two sections of this doc go into. |
| Sequence statistics | Totals Sent, Replies, Bounces, and Unsubscribes over the selected date range, adding Opens and Clicks when you have that tracking turned on, with a daily chart underneath. |
| Deliverability | Delivery and bounce rates broken down by provider, account, and domain. |

[Deliverability and domain health](https://university.clay.com/docs/sequencer-deliverability) covers how to read the `Deliverability` section and what to do about what you find.

**Note:** `Lead funnel` is the one section that ignores the date filter, because it answers where your leads stand right now. Everything below it is scoped to the window you picked, so the two line up most cleanly on `All time`.

## Export sequence events to CSV

`Export events` downloads the events from one sequence as a CSV file: every send, open, click, reply, bounce, unsubscribe, and reply category change. Use sequence event exports to answer questions the `Analytics` tab doesn't, such as which links a lead clicked or which sender mailbox sent a given step, without filing a support ticket. Sequence event export is available to anyone who can open the sequence in a workspace that has Sequencer.

### How to export sequence events

1.  Open the sequence and select `Analytics`.
2.  Select `Export events` in the toolbar next to the date and variant filters.
3.  In the `Export sequence events` modal, set the options:
    -   `Start date` and `End date` — leave either blank to include every event on that side. A range with both dates set can span up to 366 days.
    -   `Variants` — appears only when the sequence has more than one variant. Leave it empty to include all variants.
    -   `Event types` — all types are selected by default. Keep at least one selected.
    -   `Include email and reply text` — off by default. Turn it on to add the email body and the reply text to each row.
4.  Confirm the export. The `Export events` button reads `Preparing export…` while Clay builds the file. Large exports can take a minute.

If you stay on the page, the CSV downloads automatically when it's ready. If you leave the page, download the file from the `Exports` tab on your workspace homepage. The file stays available there for 24 hours. Sequence event exports aren't sent by email.

Times in the export use your browser's time zone. That time zone also sets where the `Start date` and `End date` boundaries fall.

### What's in the sequence events CSV

Each row of the sequence events CSV is one event. The `Event type` column uses these labels: `Sent`, `Opened`, `Clicked`, `Replied`, `Bounced`, `Unsubscribed`, and `Category changed`.

The following table lists the columns in a sequence events CSV, in order.

| Column | What it contains |
| --- | --- |
| Event time | When the event happened, in your browser's time zone. The header names the time zone. |
| Event type | One of the event type labels above. |
| Sequence | The sequence name. |
| Step | The sequence step the event belongs to. |
| Variant | The A/B variant, if the sequence has more than one. |
| Lead email | The lead's email address. |
| Lead ID | Clay's ID for the lead. |
| Sender mailbox | The email account that sent the email. |
| Send ID | The ID of the individual email send. Every event tied to the same email shares a Send ID. |
| Subject | The email's subject line. |
| Reply category | The reply category, such as `Interested` or `Out of office`. See [Reply sentiment tagging](#reply-sentiment-tagging). |
| Sentiment | Positive, Neutral, or Negative. |
| Out of office | `Yes` or `No`, filled in for replies only. |
| Bounce reason | Why the email bounced. |
| Sender bounce | `Yes` or `No`, filled in for bounces only. |
| Clicked URLs | The links the lead clicked. |
| Email body | Only when `Include email and reply text` is on. |
| Reply text | Only when `Include email and reply text` is on. |

**Note:** The sequence events CSV has one row per occurrence, so a lead who opens the same email three times produces three `Opened` rows. To match the open and click counts on the `Analytics` tab, count unique `Send ID` values instead of rows.

### Sequence event export limits

-   **One sequence per export.** To report across sequences, export each one and combine the files.
-   **Up to 1,000,000 rows per export.** If an export would be larger, Clay asks you to narrow the date range or remove event types before it starts.
-   **Up to 3 exports in progress per workspace at a time.** Wait for one to finish before starting another.
-   **No matching events.** If nothing matches your date range, variants, and event types, the export stops with `No events match these filters.` Widen the filters and try again.
-   **Full event history.** A sequence event export isn't limited to the 10,000 most recent rows kept in the campaign events table, so it can include older events that have rolled out of that table.

### Export sequence events from the Clay CLI or the global agent

The same sequence event export is available outside the `Analytics` tab:

-   **Clay CLI:** run `clay sequences events export start <sequence-id>`. Optional flags set the date range (`--start-date`, `--end-date` as `YYYY-MM-DD`), `--timezone` (an IANA time zone, `UTC` by default), `--event-types`, `--variant-id`, and `--include-content` for email and reply text. Add `--wait` and `--output <path>` to wait for the file and save it, or check on an export later with `clay sequences events export get <sequence-id> <export-id>`. See [Clay API & CLI](https://university.clay.com/docs/clay-api-cli).
-   **Clay global agent:** ask the [global agent](https://university.clay.com/docs/global-agent) to export a sequence's events, and it returns a download link.

Starting an export from the CLI or an agent may need your approval before it runs, depending on your workspace's agent approval settings.

## Workspace-wide analytics

To compare performance across every sequence, select `Analytics` in the header of the `Sequencer` page. A `Sequences` filter and a date range at the top scope the whole page.

Five cards lead the page, each pairing a rate with the count behind it: `Emails sent`, `Reply rate`, `Bounce rate`, `Sender bounce rate`, and `Open rate`.

| Section | What it reports |
| --- | --- |
| Engagement | Positive replies, Negative replies, and Neutral replies, each as a rate with the reply count beside it. The section worth the most attention. |
| Leads | People rather than emails. Total unique leads covers launched and completed sequences, First touch is leads that have had only the first email in a sequence, and Follow-up is leads that have had at least one email after that. |
| Email reach | Sending volume over time. |
| Sender bounces | Bounces by domain and by individual account. Deliverability work — the deliverability doc linked above covers that table. |

## Reply sentiment tagging

Every reply gets a category automatically, and each category carries a sentiment. That sentiment is what rolls up into the positive, negative, and neutral figures in analytics, so the categories are worth a read.

| Sentiment | Category | What it usually means |
| --- | --- | --- |
| Positive | Interested | The lead wants to keep talking. |
| Positive | Meeting request | The lead is asking for a call or a demo. The strongest signal in the set. |
| Positive | Info request | The lead is asking for pricing, detail, or material before committing. |
| Neutral | Out of office | An automatic away reply rather than a person. |
| Neutral | Wrong person | The lead isn't the right contact, and often names who is. |
| Neutral | Uncategorized | The reply didn't fit any other category clearly. Worth reading by hand. |
| Negative | Not interested | A decline, without a request to stop contacting them. |
| Negative | Do not contact | An explicit request to stop. Add these to your blocklist. |
| Negative | Sender-originated bounce | A rejection generated by the sending side rather than a reply from the lead. |

Categorization is a starting point rather than the last word. Open a reply, use `Change lead category` from its 3-dot menu, and the correction flows through into that sequence's analytics.

**Note:** `Out of office` sits in the neutral group, so a run of auto-replies never inflates your positive numbers. They are still worth something as a signal: an away reply means the email reached a real, monitored mailbox.

## The metric that matters

Raw reply rate counts every reply, which means it moves the same amount when someone asks for a meeting and when someone tells you to stop emailing. Positive reply rate counts only the replies you want more of. That is the number to optimize a sequence against, and the number to compare two sequences on.

### Where to find it

`Positive replies` under `Engagement` in the workspace-wide `Analytics` gives you the whole workspace, and the `Positive` card in the `Replies` section of a sequence's `Analytics` gives you one sequence. Filtering a sequence's analytics to a single A/B variant adds a reply-rate line with the absolute counts spelled out — replies out of leads delivered to, and how many of those were positive.

### Two denominators

Reply rate uses two different denominators depending on where you read it, which is worth knowing before you compare the two:

-   Sequence-wide `Reply rate` divides replies by emails sent.
-   A single variant's reply rate divides replies by leads delivered to, which is sends minus bounces.

The same sequence therefore reads lower sequence-wide, and Clay notes as much in a tooltip on the variant figure. Neither number is wrong — they answer slightly different questions, and the per-variant one is the fairer basis for comparing two pieces of copy.

### What can skew the number

The `Reply rate` card counts out-of-office auto-replies along with everything else. Hover it for the same figure excluding out of office, and the `Out of office` card beside it shows how many there were.

Give a cohort time before you draw a conclusion from it. Replies lag sends by days, so a sequence that started this week reads low for reasons that have nothing to do with the copy. Clay treats a send as old enough to have plausibly drawn a reply after three days, and the per-variant view reports sample size and maturity alongside the rate for exactly that reason.

## The Activity feed

`Activity` is the per-lead, per-email event stream: every send, open, click, reply, bounce, and unsubscribe, newest first and grouped by day. Sequences built from an audience don't have a separate leads tab, so this is where lead-level detail lives.

A rail on the left lists the sequence's enrolled leads with a `Search leads` box. The feed opens on `All leads` — select someone to narrow it to their events, and `View all leads` brings you back.

### Filtering the feed

Two filters sit above the feed.

| Filter | Narrows to |
| --- | --- |
| Email type | Sent, Opened, Clicked, Replied, Bounced, or Unsubscribed. |
| Lead status | Enrollment outcomes such as Enrolled, Enrollment failed, Paused, and Stopped, plus the reply categories above. |

### Where the events go

Every activity also writes back onto the person's record in Audiences, with company-level rollups alongside it. That means anything you see in this feed is also available for segment building, workflows, and reporting outside the sequence — see [Audiences](https://university.clay.com/docs/audiences).

A sequence writes its events to a Clay table as well, which is where automations get built on top of them. The `Events` button on the `Sequencer` page opens that table, covering the sequences built from a segment; for a table-based sequence, open the table linked to the sequence instead. [Automate campaign events](https://university.clay.com/docs/automate-campaign-events) covers the table itself, the actions available on it, and the automations worth setting up.

## Replying to leads

Replies come back into Clay, so you can answer without leaving the app. They go out from the exact account the original email was sent from, which keeps the thread intact on the recipient's side.

### The sequence Replies tab

The sequence `Replies` tab lists that sequence's conversations. Each row shows the lead, the sequence name, a category badge, and a dot while the thread is unread.

Select one to read the whole exchange, then use `Reply` or `Forward`. The same 3-dot menu holds `Change lead category` and a single read-state item that flips with the thread: it reads `Mark as read` while the thread is unread, and `Mark as unread` once you've read it.

### The workspace inbox

For everything at once, select `Inbox` in the header of the `Sequencer` page. It's the same reading and replying experience, with a sequence list down the side and a `Search` box for finding one.

A person filter narrows the inbox to the leads assigned to a single teammate, and defaults to `All (workspace)`.

### Who can reply

Replying and forwarding are available to workspace editors and admins. Reps invited under the `Sales Rep` role get their own inbox view, scoped to the leads assigned to them — a good fit when a sequence hands conversations off to a sales team.

**Note:** Clay can only fetch replies while a sender account is reachable. When it can't — usually an auth error or a provider rate limit — that account stops sending too, and the replies waiting on it come through once the connection is restored. An auth error is the one to act on: reconnect the account under `Email accounts`, rather than pausing leads by hand.

## Managing your blocklist

The blocklist is the set of email addresses and domains Clay will never contact from a sequence, and it applies across the whole workspace. It's the fastest way to honor a do-not-contact request, and it's also one of the first things to check when a lead never received anything.

Open the `Blocklist` tab on the `Sequencer` page to see it. Each row shows:

-   `Type` — either `Email` or `Domain`
-   `Email or domain` — the address or domain itself
-   `Date added`

`Search blocklist` and the `Type` filter narrow a long list.

### Adding entries

Select `Add to blocklist`. The modal has two tabs:

-   `Manual` — a single `Email or domain`.
-   `Import CSV` — a file with one address or domain per line, up to 1,000 entries at a time.

You can also block someone mid-conversation:

-   From a reply's 3-dot menu, `Add lead to blocklist` blocks that one address.
-   From the same menu, `Add domain to blocklist` blocks everyone at their company.
-   The `Add email to blocklist` action on the events table does the same thing as part of an automation.

### Removing an entry

Open its 3-dot menu in the blocklist, select `Delete`, and confirm with `Remove from blocklist`.
