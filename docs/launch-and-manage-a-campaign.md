---
title: Launch and manage a campaign
description: Set a campaign's schedule and credit budget, launch it, and pause, resume, or complete it as leads move through the sequence.
last_synced: 2026-12-01T06:43:20.371Z
---

# Launch and manage a campaign

Set a campaign's schedule and credit budget, launch it, and manage sending as leads move through the sequence.

A campaign is ready to launch once it has a lead list, at least one sequence step, and at least one sender account. Launching starts sending on the schedule you've set and enrolls new leads as they arrive in your segment.

From there, managing a campaign comes down to three controls: pause it to make changes, resume when you're ready, and end it once you've got what you need. For the reporting side once it's live, see [Campaign analytics and replies](https://university.clay.com/docs/campaign-analytics-and-replies).

## Schedule settings

A campaign's sending window lives in its settings: click the campaign's name at the top of the page and choose `Settings`. `Schedule` is the section at the top. Start with `Schedule type` — it sets the shape of the window, and only `Custom schedule` exposes the individual fields.

`Timezone` applies to every schedule type but `As fast as possible`, which hides the field. `Custom schedule` opens four more:

| Setting | What it does |
| --- | --- |
| Timezone | Sets the clock every other schedule field is read against. Defaults to America/New_York — pick the timezone your sending accounts would normally send from. |
| Send on days | Tick any combination of Mon through Sun. At least one day is required. |
| Start time and End time | The daily sending window. The start has to be earlier than the end. |
| Min time between emails (min) | The minimum gap Clay leaves between two sends. Accepts 3 to 30 minutes, and defaults to 20. |
| Sequence start date (optional) | If set, a launched campaign only starts sending on that day. Leave it blank and sending starts as soon as you launch. |

**Note:** Picking `Optimized for deliverability` or `As fast as possible` overwrites the day, time, and gap fields with that type's preset values, and clears `Sequence start date (optional)`. Switching back to `Custom schedule` keeps those preset values rather than restoring what you had before, so re-enter your own settings after a round trip.

### Daily sending capacity

As you change these fields, the line above them updates with what the schedule adds up to — `Expected to finish in` a number of days, alongside how many emails per day your selected sender accounts can send between them. Campaigns fed lead by lead from a workflow have no lead total to project against, so they show `Sending capacity` instead.

`Max new leads per day` caps how many new leads the campaign contacts each day, whichever schedule type you've picked. It defaults to 100,000 and limits new leads only, not follow-ups to leads already in the sequence. Daily volume comes from the sender accounts you've selected and their individual send limits, which is why selecting several accounts is what makes a campaign move faster.

One setting does shape how that capacity gets spent. `Follow-up percentage`, further down in `Settings`, sets the share of emails allocated to follow-ups for leads already in the sequence before Clay reaches out to new ones.

## Setting a credit budget

A credit budget caps what a campaign is allowed to spend. Budgets live at the workspace level rather than on a single campaign, so one budget can cover several campaigns alongside other work in the workspace. To create one:

1.  Open workspace settings and go to `Budgets`.
2.  Click `Create`.
3.  Give the budget a `Budget name` and set its `Credit limit`.
4.  Choose a `Reset frequency`, if the field is shown for your workspace — `Never`, `Monthly`, `Quarterly`, or `Annual`. A resetting budget renews to its full limit on the 1st of each period.
5.  Set `Access settings` to control who can create workflows using the budget — either `Anyone in the workspace`, or `Specific people and groups`.
6.  Click `Create budget` to save it.

### Attaching and tracking a budget

You attach a budget to a campaign at launch, from the `Budget` select in the `Launch campaign` modal. If your workspace has budgets you can access, choosing one is required — `Confirm and launch` stays disabled until you do. The `Resume campaign` modal offers the same select, so resuming is also your chance to move a campaign onto a different budget.

Each budget shows how much room is left next to its name: `Less than 10% remaining` as it gets close, and `Limit reached` once it's spent. Clay emails the budget's alert recipients at both points, so nobody has to watch the number.

When a budget hits its limit, campaigns drawing on it stop spending credits, which stops new leads enrolling. Raising the limit, waiting for the next reset, or moving the campaign onto a budget with room all get it going again.

**Note:** The `Budget` select lists the budgets you have access to. If a colleague assigned a budget you can't otherwise see, it still appears by name so you can tell which budget the campaign is drawing from.

## Launching

When the campaign is ready, click `Launch campaign` at the top of the campaign page.

1.  Clay checks the campaign. If anything's missing, it takes you to the tab that needs attention with the field flagged.
2.  The `Launch campaign` modal opens. It confirms how many leads the campaign includes and shows the `Estimated total cost` in action credits and data credits. A campaign fed by a workflow has no lead total to price against, so it shows `Estimated cost per lead` in place of a total.
3.  Click `Confirm and launch` to start sending.

The checks that have to pass are:

-   `Sequence name is required`.
-   `Add a lead list` — the audience segment supplying leads. Campaigns fed by a workflow don't need one. [Get leads ready to sequence](https://university.clay.com/docs/get-leads-ready-to-sequence) covers building that segment.
-   `Add at least one sequence step`.
-   `Message body is required`, and `Subject is required for new threads`, for every step in every variant.
-   `Add at least one sender account`.
-   `Select a sender field or set assignment to none` — only when you've set up per-lead sender assignment.
-   `Improve your spam check score` — every variant that has copy and a share of leads needs a `Spam check` grade of `Looks good`. A variant graded `Needs work` or `High risk` blocks launch: Clay takes you to the `Sequence` tab and names the variant in the error (for example, `Variant B: Improve your spam check score`). Variants set to receive no leads aren't checked. To launch anyway, see [Launching with a low spam check score](#launching-with-a-low-spam-check-score).

### Launching with a low spam check score

If you accept the deliverability risk, you can launch a campaign even when a variant's `Spam check` grade is `Needs work` or `High risk`. Available to anyone launching a campaign from the campaign page.

1.  Open the `Sequence` tab and expand `Spam check` in the left sidebar.
2.  Tick `Launch without a passing score` at the top of the panel. The checkbox only appears while a spam check grade is blocking launch, and it's unchecked by default.
3.  Click `Launch campaign`, then `Confirm and launch` in the `Launch campaign` modal.

The checkbox skips only the spam check. Every other launch check — lead list, sender accounts, empty steps, and the rest — still has to pass. Emails with a low score are more likely to land in spam.

**Note:** `Launch without a passing score` isn't saved on the campaign. It resets to unchecked when you reload the page, so tick it again if you reload before launching.

### What launch locks

Launching fixes the shape of the sequence. The number of steps and their order are set for the life of the campaign, because emails already rendered and sent are tied to that structure — so a campaign you might want to run with five steps instead of three is a new campaign rather than an edit to this one. [Build your sequence](https://university.clay.com/docs/build-your-sequence) is where that structure gets set in the first place.

Everything else reopens when you pause. Message copy, subject lines, the wait between steps, sender accounts, and schedule settings are all editable in `Paused`, and your changes apply to the leads that haven't been sequenced yet.

**Note:** The audience field supplying each lead's email address is the one setting that stays locked after launch, in `Paused` too. Leads already enrolled were deduplicated and sent against that field, so switching it would quietly retarget the ones still queued. Set it before you launch.

## What happens to an enrolled lead

Enrollment is the moment a lead's copy gets written. Clay reads that lead's fields from Audiences, renders every step of the sequence — variables, AI snippets, spintax, conditional blocks — and hands the finished emails to the sending infrastructure. From then on, that lead's messages are fixed.

That's what makes post-launch edits apply only to leads that haven't been sequenced yet: rewrite step 3 while the campaign is paused, and leads enrolled after you resume get the new copy, while leads already enrolled keep the version generated for them. It also means a lead's data is a snapshot taken at enrollment — a field that fills in later, or a value that changes in Audiences, won't rewrite an email that's already been rendered, so it's worth checking that a segment is enriched the way you want before you sequence it.

From there, an enrolled lead:

-   Runs to the end of the sequence if it's left alone.
-   Stops early when the lead replies. An out-of-office auto-reply is recognized as such, so it doesn't end the lead's sequence the way a genuine reply does.
-   Stays in the campaign for good. You can pause it, and pausing is how you stop sending to someone, but you can't remove it.

### Following a lead's status

Each lead's progress is written to its feed on the `Activity` tab, and the `Lead status` filter narrows the feed to one kind of entry. Before a lead's first email goes out, its feed shows where enrollment stands:

| Status | What it means |
| --- | --- |
| Pending enrollment | The lead has been picked up from the segment and is waiting to be added to the campaign. |
| Enrolled | The lead’s emails are rendered and it’s in the campaign, sending on schedule. |
| Enrollment failed | The lead couldn’t be added, so it isn’t receiving emails from this campaign. The entry’s Failure reason says why, and the lead is marked with an icon in the lead rail. Once you’ve fixed the cause, you can retry the enrollment — see [Retrying a failed enrollment](#retrying-a-failed-enrollment). |
| Retry requested | Someone retried the lead’s failed enrollment from the `Activity` tab. The lead is eligible to enroll again, and Clay attempts the enrollment again on a later run. |
| Paused | The lead has stopped receiving emails, for example after leaving the segment. |

Once sending starts, the lead's email events follow in the same feed: `Sent`, `Opened`, `Clicked`, `Replied`, `Bounced`, and `Unsubscribed`. For counts across the whole campaign rather than one lead, the `Lead status snapshot` on the `Analytics` tab groups every lead by where it stands. [Campaign analytics and replies](https://university.clay.com/docs/campaign-analytics-and-replies) walks through its buckets.

### Retrying a failed enrollment

A lead marked `Enrollment failed` has used up its enrollment attempts, so Clay stops trying to add it to the campaign. After you fix whatever the Failure reason points to, you can retry the enrollment from the campaign's `Activity` tab. Retrying makes the lead eligible to enroll again, and Clay attempts the enrollment again on a later run.

To retry one lead:

1.  Open the campaign's `Activity` tab and select the failed lead in the lead rail.
2.  Click `Retry enrollment` in the header of the lead's feed.

To retry several leads at once:

1.  On the `Activity` tab, tick the checkbox next to each failed lead in the lead rail, or click `Select all failed (N)` to tick every failed lead.
2.  Click `Retry enrollment` in the footer that shows how many leads are selected. `Clear` unticks them all.
3.  Confirm in the `Retry enrollment for N leads?` dialog, which shows the exact number of leads.

While Clay processes the retry, the lead shows `Retrying enrollment` until its status changes. A lead that's no longer failed by the time the retry is processed is skipped rather than failing the whole batch, and after a multi-lead retry the toast tells you how many leads were no longer failed.

Each lead that Clay reopens for enrollment gets a `Retry requested` entry in its feed on the `Activity` tab, whether you retried it on its own or as part of a multi-lead retry. Leads skipped because they were no longer failed don't get one. To see only `Retry requested` entries, choose `Retry requested` in the `Lead status` filter.

**Note:** `Select all failed` only ticks the failed leads loaded in the lead rail. If the rail has more leads to load, scroll down to load them before selecting all.

Retry controls only appear for people who can manage the campaign. They aren't shown on `Completed` campaigns, or on campaigns that receive their leads from a workflow, since those leads enroll through the workflow.

## Pause, resume, and end

The controls for a launched campaign sit in the same place as `Launch campaign` did, at the top of the campaign page. Which ones you see depends on where the campaign is in its lifecycle, shown as a badge next to its name.

| State | What you can do | What’s happening |
| --- | --- | --- |
| Draft | Configure everything — sequence, leads, senders, schedule, settings. Send test emails once the campaign is valid. | Nothing is sending. |
| Active | Monitor Analytics, Activity, and Replies. Pause to make changes, or end the campaign. | Emails are going out on schedule, and new leads are enrolled as they arrive. |
| Paused | Edit copy, senders, schedule, and settings, then resume or end. Sequence steps can’t be added, removed, or reordered. | Sending has stopped. Lead data and statuses are preserved. |
| Completed | View Analytics, Activity, and Replies. | The campaign has ended permanently. No new leads are enrolled and no further emails go out. |

Three controls move a campaign between those states. Each one opens a confirmation modal you have to confirm — `Pause campaign`, `Resume campaign`, or `End sequence` — so a campaign never changes state on a single click.

| Control | What it does |
| --- | --- |
| Pause | Stops new emails going out. Leads already in progress finish their current step, and everything else waits until you resume. Pausing is also how you get back into a campaign — it’s the state where copy, senders, schedule, and settings become editable again. |
| Resume | Starts sending again. New leads get sequenced, and paused leads continue from where they left off. |
| End | Ends the campaign permanently, and it can’t be undone. Leads still in the sequence stop receiving emails and no new leads are enrolled. Analytics, Activity, and Replies all stay available afterwards. |

**Note:** Edits you make while a campaign is paused need `Save` before they take effect. `Save` sits alongside the status buttons and only lights up when there are unsaved changes, so it doubles as a quick check on whether anything is still pending.

## Pausing an individual lead

Pausing works at the lead level too, independently of the campaign around it. A paused lead in an `Active` campaign stops receiving the rest of its sequence while every other lead keeps going. The way to pause one person is through the segment feeding the campaign: take them out of it, and Clay pauses them in the campaign for you. That happens as long as `Pause lead on segment exit` is on, which it is by default.

A pause doesn't undo a lead's progress. Clay records it as a flag alongside the lead's position in the sequence, so resuming picks up at the next step rather than starting the sequence over. The pause is written to the lead's feed on the `Activity` tab as `Paused`, and you can filter the feed down to it with the `Lead status` filter.

Audience-based campaigns don't have a `Leads` tab — lead-level detail lives on `Activity`, which has a lead rail with `Search leads` for finding one person and `View all leads` for getting back to the full feed.

### Automatic pauses

Two settings under `Settings` → `Enrollment` pause leads for you:

-   `Pause lead on segment exit`: pauses a lead in this campaign when they leave the segment. It's on by default — when someone stops matching the segment feeding the campaign, the rest of the sequence doesn't go out to a lead who no longer belongs in it.
-   `Pause leads at the same company on reply`: when a lead replies, pauses other leads with the same email domain. Useful when you're sequencing several people at one account and want the conversation to happen once.

**Note:** `Pause lead on segment exit` only appears on campaigns fed by a segment. A campaign that receives its leads from a workflow has no segment to leave, so the setting isn't shown.

## FAQs

### Does relaunching a campaign charge credits again?

Credits are charged when a lead is enrolled, and a lead that's already been sequenced isn't enrolled a second time. Pausing and resuming therefore doesn't re-charge for the leads already in the campaign.

New leads arriving in the segment after you resume are charged as they enroll, at 1 action credit per lead plus any data credits your AI snippets use.

### Can I reuse a campaign after ending it?

`Completed` is a final state. A completed campaign can't be moved back to `Active` and won't enroll new leads, so reaching those people again means building a new campaign and pointing it at the segment you want.

Renaming is allowed in every state, including `Completed`, so it's worth retitling a finished campaign with something you'll recognize later once it's sitting in the list next to its replacement.
