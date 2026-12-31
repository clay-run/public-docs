---
title: Sequencer FAQs and best practices
description: Answers to common Sequencer questions on costs, limits, sequences, and leads, plus deliverability best practices and troubleshooting.
last_synced: 2026-11-06T22:48:34.763Z
---

# Sequencer FAQs and best practices

Answers to common questions about Clay's Sequencer, plus the best practices that keep cold sequences landing in the primary inbox.

Answers to common questions about Clay's Sequencer, plus the best practices that keep cold sequences landing in the primary inbox.

Sequencer is Clay's cold email product: you attach a set of leads to a sequence — either a segment of People from Audiences or rows from a Clay table in a workbook — and Clay sends up to four emails to every lead that enters it. This page is the catch-all for questions that span the whole product — costs and limits, behavior you can't change, and what to check when something looks off. It also collects the practices that separate sequences landing in the inbox from sequences that don't.

## Best practices

Five habits do most of the work here.

-   **Send emails the way you'd want to receive them.** The golden rule of outbound: your goal is the recipient's primary inbox, and a message that lands in Spam or Promotions is unlikely to be read. Whether you get there depends as much on what you write as on how you send it. Two habits carry most of the weight — keep the offer specific to the person receiving it, and be straightforward about who you are and what you want. For a deeper treatment of cold email as a craft, [Za-zu's Cold Email Handbook](https://za-zu.com/docs/handbook/intro) is the best external guide we know of.
-   **Vary your copy.** An identical message sent thousands of times is easy for spam filters to recognize and easy for recipients to spot. Vary it at the sentence level with spintax and per-lead variables, and let AI snippets write the parts that genuinely differ from lead to lead. One thing to know about spintax: it randomizes wording, but it isn't tracked as a test arm, so Clay doesn't measure which variation performed better. When you want a measurable comparison between two versions of your copy, set up an [A/B test](https://university.clay.com/docs/ab-test-sequence-copy) instead.
-   **Mimic human sending patterns.** Pace your sends the way a person would — spread across the working day with some randomness, rather than all at once. Clay defaults to a 20-minute minimum gap between emails from the same account, which is a sensible starting point. When you need more volume, add sender accounts rather than raising the per-account limit: more accounts means faster pacing across the sequence without asking any single inbox to send more than it comfortably can.
-   **Warm up before you scale.** A brand-new inbox that suddenly sends hundreds of emails looks suspicious to email providers. Warmup builds reputation gradually by exchanging mail with other inboxes, and accounts purchased in Clay take roughly three weeks to become fully warmed. Plan for about 20 emails per day per inbox and 3 inboxes per domain — 5 at the most — once you're at steady state. Keep warmup on at all times. Clay shows a deliverability warning if you set a connected inbox's send limit above 20 per day. For purchased inboxes, see [Ramping up new accounts](buying-email-accounts.md#ramping-up-new-accounts).
-   **Iterate across many small sequences.** Launching locks a sequence's structure — you can edit copy and step timing while the sequence is paused, but you can't add, remove, or reorder steps, because that would break the analytics underneath. Smaller sequences are easier to learn from for exactly that reason: you find out whether a sequence works before you've committed a large segment to it. A lead can go through each sequence only once, so running several narrower sequences leaves you room to come back later with a genuinely different angle.

**Note:** Warmup is enabled and managed for you on accounts purchased in Clay. On accounts you connect yourself it's opt-in — turn it on from the 3-dot menu next to the account, where you'll also find advanced settings like warmup emails per day.

## General FAQs

### What's the difference between table-based and segment-based sequences?

The main difference is where leads come from. A table-based sequence syncs rows from a Clay table in a workbook. A segment-based sequence uses a segment of People in [Audiences](https://university.clay.com/docs/audiences) and enrolls eligible people on [enrollment passes](launch-and-manage-a-campaign.md#when-a-segment-based-sequence-enrolls-new-leads).

Because every lead in a segment-based sequence is an Audiences record, sequence activity writes back onto that person — and rolls up to their company — so replies and bounces become data you can segment and act on later.

|  | `Table` sequences | `People` sequences |
| --- | --- | --- |
| Lead source | Rows synced from a Clay table in a workbook | A segment of People in Audiences |
| Enrollment | Rows you sync into the sequence | At launch or resume, on the daily schedule, and on eligible catch-up passes |
| Scale | Bounded by the size of the source table | Up to 500,000 leads per sequence |
| Activity tracking | Not available | Every event written back to the person and company in Audiences |
| Lead-level detail | The Leads tab | The Activity tab |

On the `Sequencer` page, table-based sequences are labeled `Table` and segment-based sequences are labeled `People`. See [plan availability](#which-plans-include-segment-based-sequences) for both types.

### What happens to my existing table-based sequences?

Existing table-based sequences keep running on [plans that support them](#which-plans-include-segment-based-sequences). On other plans, sending and editing stop. Your leads, messages, and sequence history stay available.

Use segment-based sequences for new campaigns to get the latest features. See [Table-based campaigns](https://university.clay.com/docs/email-sequencer) for the table-based flow.

### Which plans include segment-based sequences?

Segment-based sequences are available on Flex, Launch, Growth, Enterprise, and legacy Starter, Explorer, and Pro. Table-based sequences are available on Launch, Growth, Enterprise, and legacy Starter, Explorer, and Pro.

Buying email accounts in Clay is a step up from there: it needs Growth or Enterprise. On Launch and Flex, connect email accounts you already own and send your sequences from those.

### How does Sequencer charge credits?

Each lead enrolled in a sequence spends 1 action credit. AI snippets add data credits per lead on top of that, varying with the model you choose, and the sequence shows you an estimate before you launch.

Relaunching a paused sequence doesn't re-charge for leads that were already sequenced. [Launch and manage a campaign](https://university.clay.com/docs/launch-and-manage-a-campaign) covers how credits are charged at enrollment. Table-based sequences use their workbook's [credit budget](https://university.clay.com/docs/credit-budgets).

### How many leads can one sequence hold?

Up to 500,000. Enrollment is paced rather than everyone starting at once: each sequence's `Max new leads per day` setting caps how many new leads it contacts on any single day. That cap defaults to 100,000, and you can set it lower to slow a sequence down without changing its schedule.

At the default, your sender accounts' daily limits set the real pace, well below that cap.

### Is there a monthly lead limit on the Flex plan?

Yes. On the Flex plan, a workspace can enroll up to 1,000 leads per billing month, counted across all of its sequences. The limit resets at the start of each billing period.

When a Flex workspace reaches 1,000 enrollments, new leads stop enrolling until the limit resets, and enrollment attempts show: "Your workspace has reached its monthly limit of 1,000 lead enrollments. Upgrade or try again next billing month." Leads already in sequences keep receiving their remaining emails.

Flex workspaces can track the monthly lead limit in two places:

-   **On the Sequencer page:** Clay shows how many of the 1,000 lead enrollments the workspace has used this month and the reset date. At 800 enrollments this becomes a "You’re approaching your monthly lead limit" warning, and at 1,000 it changes to "You’ve reached your monthly lead limit".
-   **By email:** when the workspace reaches 800 enrollments, every workspace admin gets an email with the subject "You’re approaching your monthly Sequencer lead limit". If the workspace is already at 1,000 when Clay checks, the subject is "You’ve reached your monthly Sequencer lead limit" instead. The email shows usage, the reset date, and a link to your sequences. Admins get at most one of these emails per billing month.

### What's the difference between a cold lead and a warm lead?

A cold lead doesn't know you or your company yet. A warm lead has replied to you, or shown interest some other way.

The distinction matters because it changes how much you can send, and from where. You can send far more email to warm leads from your main domain than you can to cold leads — which is why cold sequences usually run from separate, brand-adjacent domains, either [purchased in Clay](https://university.clay.com/docs/buying-email-accounts) or brought in yourself.

### Is Sequencer built on Smartlead?

Yes. Smartlead is the sending infrastructure behind sequences, and Clay provides the data, personalization, and orchestration around it. Everything is billed in Clay credits, and you don't need a Smartlead account of your own.

You can't connect your own Smartlead API key to a sequence. If you have a key, you can still use it with Clay's table enrichments.

### Can I sequence channels other than email, like professional network outreach?

Sequencer is a cold email product today — a sequence sends email, and everything in it is built around that. Sequencer can't send professional network connection requests or messages, and it doesn't run multichannel outreach on its own. It isn't a sales engagement platform: there's no dialer, and no assignment of manual tasks to reps.

For professional network outreach and follow-ups, use Clay to find and enrich your leads, then add them to a professional network outreach tool with one of Clay's integrations and run those steps in that tool:

-   **HeyReach:** the `Add lead to campaign` action adds a lead to an existing HeyReach campaign from the lead's profile URL. You need your own HeyReach account and API key, and you create the campaign in HeyReach first. See [HeyReach integration](https://university.clay.com/docs/heyreach-integration-overview).
-   **La Growth Machine:** the `Create or update lead` action adds a lead to an existing La Growth Machine audience. See [La Growth Machine integration overview](https://university.clay.com/docs/la-growth-machine-integration-overview).

If your motion spans more than email, drive the other steps from sequence events. Every send, reply, and bounce from a segment-based sequence lands in the `Campaign events` table, so you can trigger another tool, notify a rep, or create a task elsewhere the moment something happens. [Automate campaign events](https://university.clay.com/docs/automate-campaign-events) covers what's available there.

## Sequence FAQs

### Why is HTML turned off by default?

Cold email performs better as plaintext. Email providers filter HTML aggressively because it's the vehicle for most phishing, so an HTML message from an address the recipient has never seen before is more likely to be held back.

`Enable HTML` unlocks links, images, formatting, and open and click tracking. That trade is often worth making when you already have an email history with the recipient, and rarely worth making for cold sends — [Build your sequence](https://university.clay.com/docs/build-your-sequence) walks through the setting itself.

### Why aren't open and click tracking recommended?

`Track email opens` and `Track link clicks` both work by embedding tracked resources in the message, which is the pattern spam filters look hardest for on cold mail. They've also become unreliable: providers like Apple Mail prefetch images and follow links on the recipient's behalf, so opens get recorded for people who never saw the message.

Replies are the signal worth optimizing for. They're unambiguous, and measuring them costs you nothing in deliverability.

### What happens when a lead is out of office?

Clay recognizes out-of-office auto-replies and doesn't count them as a real reply, so one won't end a lead's sequence. If steps remain, the next one waits until after the return date stated in the auto-reply and then sends as normal — a delay rather than a recorded pause, so there's nothing for you to resume. If that date is more than 30 days out, the sequence ends for that lead.

Out-of-office replies are counted in your reply rate, and the `Reply rate` card's tooltip also shows the figure excluding them. They're tagged neutral, so they never move your positive reply rate — and they do confirm you reached the inbox, which is worth something on its own.

### Can a lead go through the same sequence twice?

No — each lead can enroll in a sequence only once. Once a lead finishes or stops, they can't enroll in that sequence again.

Sequences end on their own in two ways: every email has been sent, or the lead replies. Out-of-office replies are the exception, as above.

### What's the maximum message size?

Each message in a sequence supports up to 8 KB of text. That's more room than a cold email should ever need, so the limit mainly comes up when an AI snippet is generating a whole message body and the output length isn't constrained.

### How do unsubscribes work?

With HTML enabled, `Enable unsubscribe link` appends a link to the bottom of every message, using wording you set in `Unsubscribe text`. Unsubscribes then appear alongside your other sequence metrics.

On plaintext sequences — the default — handle it directly instead, in one of two places:

-   The `Add email to blocklist` action in the `Campaign events` table.
-   The `Blocklist` tab on the `Sequencer` page, where you add the address yourself.

Either route excludes that address from every future sequence, not just the current one.

## Lead FAQs

### Why can't I delete a lead that's already enrolled?

At enrollment a lead is handed to the sending infrastructure with its copy already generated, so there's no draft record left to remove. Pausing is the equivalent action: it stops any remaining emails to that person while the rest of the sequence keeps running, and it's reversible.

Two related behaviors are worth knowing:

-   Emails that have already gone out can't be recalled.
-   If a lead leaves the attached segment mid-sequence, `Pause lead on segment exit` pauses them for you automatically.

### I fixed a lead's data in Audiences — will their next email use it?

No. Copy is generated from the lead's Audiences data at the moment of enrollment and then frozen, AI snippets included, so every remaining email uses the data as it stood then. That's deliberate: it means a mid-sequence data change can't produce a message that contradicts the one before it.

Leads enrolled after your fix pick up the corrected data. To reach an already-enrolled person with the corrected version, pause them and enroll them in a different sequence.

### How do I send someone a second sequence?

Build a separate sequence and enroll them there — a lead can run through a given sequence only once. To control the gap between one sequence and the next, set a `Cooldown window` on each sequence and keep `Trigger cooldowns` on. A new sequence starts with `Cooldown window` set to `30 days`. Older sequences that never had a window saved have no cooldown, so until you set one on those, nothing prevents the same person being live in two sequences at once.

As a rule of thumb, wait a couple of months before sequencing the same person again, and only when the offer is genuinely different from the one they didn't respond to.

### How do I build a re-engagement sequence for leads who haven't been contacted in 30 days?

A re-engagement sequence in Sequencer is a separate segment-based sequence that picks leads up again once they've had a rest period, such as 30 days. You can't send the same lead back through the original sequence, because a lead can only be enrolled in a given sequence once.

1.  In Audiences, build the People segment for your re-engagement sequence. To surface leads who haven't been in a sequence recently, add the `Campaign statuses activity` filter with `not in the last` and set it to `30` days.
2.  Create a new sequence and attach that segment.
3.  In `Lead setup`, click the pencil on the `Exclusions` row to open `Configure exclusions`, and check that `Cooldown window` is set to `30 days`, the default for a new sequence (or choose `Custom`, for any number of days up to 365). The cooldown skips anyone enrolled in another of your workspace's sequences within that window.
4.  Launch the sequence. Clay checks the attached segment on [enrollment passes](launch-and-manage-a-campaign.md#when-a-segment-based-sequence-enrolls-new-leads), so people who qualify after the cooldown can enroll automatically.

Neither setting looks at individual email sends. The `Cooldown window` counts from when a lead was last enrolled in a sequence, and the `Campaign statuses activity` filter looks for any campaign status event (such as enrolled, paused, or stopped) within the window. A new sequence starts with `Cooldown window` set to `30 days`, so check it matches your rest period before you launch.

## Troubleshooting

**Note:** Accounts purchased in Clay are the quickest to diagnose, because Clay manages the domain, its DNS records, and the inbox directly and can trace a send end to end. The checks below apply to both sending paths.

### Emails aren't going out

Check the lead's status in **Activity** before changing the sending settings.

-   **The lead has not enrolled.** Check that the lead is in the segment, its email and required fields are present, and it passes [exclusions and cooldown rules](get-leads-ready-to-sequence.md#setting-up-exclusions-before-your-first-send). Check the workspace **Blocklist**, duplicate addresses, and any per-lead sender assignment. If the details are correct, check [when the next enrollment pass can run](launch-and-manage-a-campaign.md#when-a-segment-based-sequence-enrolls-new-leads).
-   **Activity shows Enrollment failed.** Open the lead's entry and fix the **Failure reason**. Then [retry the enrollment](launch-and-manage-a-campaign.md#retrying-a-failed-enrollment). If the lead enrolls through a workflow, check the enrollment action in that workflow instead.
-   **The lead is enrolled but has no send yet.** Check that the sequence is active and its sending window is open. Check the selected [sender accounts' daily limits](launch-and-manage-a-campaign.md#daily-sending-capacity) and look for an **Auth error** in **Email accounts** or **Deliverability**.

For a table-based campaign, see [queued emails in table-based campaigns](email-sequencer.md#why-are-my-emails-queued-up-but-not-sending-yet).

### A sender account disconnected

Google and Microsoft revoke access periodically — after a stretch of inactivity, or when their own security checks flag something.

-   Reconnect the account: open `Email accounts`, find the account, and select `Reconnect` from its 3-dot menu. The item appears once the account shows `Auth error`, and reconnecting clears that status in place.
-   If it keeps failing after that, delete it and re-authenticate from scratch — the more reliable route. Accounts you connected over SMTP take that route too, since `Reconnect` covers the Google and Microsoft sign-in flows.

[Connect your own email accounts](https://university.clay.com/docs/connect-your-own-email-accounts) has the full connection flow for each method.

### Replies or events aren't appearing

Events reach Clay within five minutes for 99% of sends on accounts purchased in Clay.

-   When they're slower, it's usually the inbox: mail processing has backed up, or the inbox is briefly unreachable because of an auth error or a provider rate limit.
-   Check `Email accounts` for an `Auth error` on the account in question. That's the case you can act on — reconnect it, and the events waiting behind it come through.
-   A rate limit or a backed-up mailbox clears on its own, and the events land once it does. Pausing leads by hand doesn't speed that up.

### A test send failed

Check the error message and which account you picked under **Send from**. See [Test sends](build-your-sequence.md#test-sends) for sender selection and connection errors.

### An error appeared and the action didn't complete

-   Retry the operation. Most errors of this kind are transient, particularly anything reporting a 502.
-   If the same error keeps returning, contact support with the sequence name and roughly when it happened.

### Can I turn off Sequencer access for Sales Reps?

In **Settings → Sequencer**, turn on **Disable Sales Rep sequencer access**. This hides Sequencer controls from Sales Reps across the workspace, including reps who have already connected a mailbox. This setting applies to the workspace as a whole.
