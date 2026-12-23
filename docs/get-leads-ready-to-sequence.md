---
title: Get leads ready to sequence
description: "Prepare leads for a Clay campaign: build a People segment in Audiences with email addresses, enrich upstream, choose segment or workflow enrollment, and set exclusions, the blocklist, and cooldowns before your first send."
last_synced: 2026-11-17T20:57:47.580Z
---

# Get leads ready to sequence

Everything a lead needs before a sequence can enroll it — a People segment in Audiences, an email address, and the enrichment your sequence draws on.

A sequence in Clay doesn't build its own lead list. It draws on the people already in your Audiences, which means the work that decides how many leads reach a send happens upstream, before you open the `Sequence` tab.

**Note:** Leads have to exist in Audiences, with an email address, before a sequence can enroll them. Enrichment happens upstream — in Audiences, in a table, or in a workflow — not inside the sequence. A sequence reads the data that is already there and enrolls whoever is ready. From a workflow, the `Add person to sequence` node saves each person to Audiences for you.

## What a sequence needs from you

Two things, and that is genuinely it:

-   **A segment of People in Audiences.** Sequences enroll from contact segments, so build a People segment with the filters that describe who you want to reach.
-   **An email address on every lead you want to send to.** A lead with no usable email address is skipped at enrollment rather than blocking the rest.

### Point a sequence at a segment

Three routes get a segment onto a sequence:

-   **While you create it** — click `Sequencer` in the left sidebar, then `New sequence`, then `People`, and pick your segment from the list.
-   **Without a segment at first** — in that same `People` tab, click `Create blank sequence` and attach one later.
-   **From the other end** — open the segment in Audiences, click `Send`, and choose `Export to email sequence`.

### What `Lead setup` shows

Once a sequence has a segment, `Lead setup` at the top of the `Sequence` tab sidebar shows which segment it is and how many people are in it. When no segment is attached yet, you get `Add leads` instead.

The 3-dot menu there gives you:

-   `View lead list` — opens the attached segment in Audiences in a new browser tab.
-   `Change lead list` — swaps in a different segment.
-   `Lead email field` — by default a sequence sends to the contact's standard email field. If your leads carry more than one email field and you want a different one, choose from this menu; the standard column is listed with `(default)` after its name.

### Readiness warnings

Clay checks readiness as you build, so you can see the gaps before you launch rather than after. When fewer than 70% of eligible leads have every field the sequence needs, `Lead setup` shows an `Only X% of leads are ready to send` warning.

Expand it for a field-by-field readout, which reports one of:

-   `None missing`
-   `Under 1% missing`
-   The percentage that is short

## Enriching before you sequence

Fill the gaps before you enroll, not after. A lead's copy is generated from its Audiences data at the moment it is enrolled and then frozen, so an email address or a job title that lands tomorrow won't reach a lead that was already enrolled today.

Three places do this work well, and all of them write back to the same records a sequence reads:

-   **Audiences** — run enrichments straight onto a segment, and filter to the slice you actually want to spend on first.
-   **Tables and workflows** — build the list, enrich it, then send the results into Audiences. Workflows suit anything that should keep running on its own.
-   **Email waterfalls** — cascade across several email-finding providers in sequence, which is the most reliable way to lift email coverage on a list.

Full detail lives in the [Audiences](https://university.clay.com/docs/audiences) doc for segments and enrichment, the [Work Email waterfall](https://university.clay.com/docs/work-email-waterfall) doc for email coverage, and the [Workflows](https://university.clay.com/docs/workflows) doc for automating any of it.

## Two ways to enroll leads

A sequence gets its leads one of two ways, and you choose which when you create it.

|  | Attach a segment | Enroll from a workflow |
| --- | --- | --- |
| How leads arrive | Clay pulls from the attached segment on a repeating enrollment run | A workflow pushes one person at a time, when its own logic decides to |
| How you create it | New sequence then People, then pick a segment | From an `Add person to sequence` node: choose `Create sequence` in its `Sequence` picker, or pick an existing sequence without a lead list |
| What Lead setup shows | The segment and its lead count | Enrolled by a workflow, plus a card listing the workflow nodes enrolling into it |
| Best for | A list you have already defined, sent at volume | Enrolling off the back of a signal, a form, or an enrichment result |

Pick deliberately, because this one can't be changed after the sequence is created. Everything else about a sequence — the segment, the copy, the settings — you can revisit.

### Attach a segment

Attach a segment to enroll eligible people automatically while the sequence is `Active`. See [when segment-based enrollment runs](launch-and-manage-a-campaign.md#when-a-segment-based-sequence-enrolls-new-leads) if new members have not enrolled yet.

Eligibility is checked at each run rather than frozen at launch. A lead is enrolled when it:

-   Is in the segment
-   Is not already in this sequence
-   Is not excluded
-   Has every field the sequence needs

### Enroll from a workflow

To enroll from a workflow, create the sequence from inside the workflow, in the `Add person to sequence` node. In the node's `Sequence` picker, choose `Create sequence`: Clay creates an empty draft sequence named after the workflow (for example, `<workflow name> sequence`) and selects it on the node. You write the emails in the sequence, and the node fills it with people from the workflow. The `New sequence` modal in Sequencer no longer has a `Workflow` option — its lead sources are `People` and `Tables`.

### Add people with the `Add person to sequence` node

The `Add person to sequence` workflow node saves a person to Audiences and adds them to a sequence's lead list in one step. You don't need to upsert the person to Audiences first: the node builds the audience segment the sequence enrolls from, using the people data in the workflow. The `Add person to sequence` node requires both Sequencer and Audiences on your workspace's plan. You can also add it to a workflow from the Global Agent or the CLI.

To set up the `Add person to sequence` node:

1.  In the workflow, add an `Add person to sequence` node.
2.  Under `Sequence`, choose the sequence to add people to. Only sequences without a lead list of their own are listed. If none qualify, the node shows `No sequences can take leads from this node. Create a new sequence to add people to.`
3.  Map `Email address` (required). The `Add person to sequence` node matches existing people in Audiences by email address only. If no person in Audiences has that email address, the node creates a new person.
4.  Optionally map `Professional profile URL` and `Phone number`. The node saves them on a person it creates, but doesn't use them to find an existing person: someone who shares only a phone number or professional profile URL with a person already in Audiences is added as a new person.

By default, the `Add person to sequence` node maps the workflow's enriched data to Audiences fields automatically, and the node's footer reads `Auto-maps fields to Audiences.` With automatic mapping, the node picks up new upstream steps as you add them, and if the workflow has enriched data that doesn't line up with an existing Audiences field, the `Add person to sequence` node creates a new field in Audiences for it, so your sequence can reference that field. To choose the fields yourself, see [Edit the Audiences field mapping in the `Add person to sequence` node](#edit-the-audiences-field-mapping-in-the-add-person-to-sequence-node).

The `Add person to sequence` node returns its outcome to the workflow, including `Result`, `New person` (whether the person was newly created in Audiences), `Missing required fields`, and `Error message`, so you can branch on what happened.

#### Troubleshooting `Add person to sequence` results

| Message | What to check |
| --- | --- |
| **A valid email address is required.** The run preview may show **Not added:** before it. | The mapped `Email address` is blank or invalid for this person. Check the upstream value or select a different field, then rerun with a valid email address. The node can show a successful run status even when this person's `Result` is `not_added`. |
| **Added to lead list, missing fields:** followed by field names. | Clay added the person to the lead list. Check `Missing required fields` and fill in the named fields on the person or their primary company in Audiences. For fields on the person that should come from the workflow, check the [Audiences mapping](#edit-the-audiences-field-mapping-in-the-add-person-to-sequence-node). |
| **This sequence takes its leads from another lead list.** | The sequence already has a different lead list. In the node's `Sequence` picker, choose a draft with no lead list or use `Create sequence` to make one for this node. |
| **This sequence has no lead list, and its lead list can only be set while it's a draft.** | The sequence is past draft and the node can't attach a new lead list. Point the node at an eligible draft sequence. |
| **This sequence has finished.** | The selected sequence is completed. To add people from this workflow, choose an eligible draft or create a new sequence from the node. |
| **The sequence's lead list changed while the person was being added.** | Open `Lead setup` in the selected sequence and check its lead list. Confirm the sequence in the workflow node before retrying the affected step. |

### Edit the Audiences field mapping in the `Add person to sequence` node

You can see and change which workflow outputs the `Add person to sequence` node saves to which Audiences fields:

1.  In the `Add person to sequence` node's footer, click `Edit mapping`. The field mapping editor opens with the node's automatic mapping filled in.
2.  Change a mapping's source, remove a mapping, or add another one. `Record type` (People) and `Match field` (Email) are shown but can't be changed. `Email` isn't in the field picker, because the node's `Email address` input fills it.
3.  Save your changes. The node switches to your custom mapping, and its footer reads `Uses your Audiences field mapping.`

With a custom mapping, the `Add person to sequence` node writes only the fields in your mapping, to existing Audiences fields. It no longer creates new Audiences fields or picks up new upstream steps on its own. If you open the editor and close it without changing a field or a source, the node stays on automatic mapping.

The `Add person to sequence` node decides how each value is written, with automatic or custom mapping: a field Clay created for the node is overwritten with the new value, and any other Audiences field is filled only if it's empty.

### Enroll with the `Enroll in sequence` node

`Enroll in sequence` is the earlier workflow node for enrolling leads, and `Add person to sequence` replaces it. You can no longer add a new `Enroll in sequence` node to a workflow: it isn't in the node list, and duplicating a node, a group of nodes, or a workflow that contains an `Enroll in sequence` step fails with `Enroll in sequence (enroll-lead-in-sequence) can no longer be added to a workflow. Use Add person to sequence (add-person-to-sequence) instead.` Existing `Enroll in sequence` steps stay in your workflows and remain editable. To enroll from a new workflow, use the `Add person to sequence` node.

An existing `Enroll in sequence` node identifies each lead by an `Entity ID` from Audiences, which you map in from an earlier node's output. Any node upstream of it will do. The ID has to come from somewhere above the enroll node in the graph, but not necessarily from the node immediately above it.

An existing `Enroll in sequence` node is set up like this:

1.  Upstream in the workflow, a node puts the person in Audiences — an `Upsert segment records` node or a `Search Audiences` node. This is also how the lead's sequence activity gets tracked back onto their record.
2.  Somewhere after it sits the `Enroll in sequence` node.
3.  Choose the sequence from the picker. The sequence has to be live, so publish it first — a node pointing at a draft sequence returns `The campaign is not active.` rather than queuing the lead.
4.  Set the record to enroll, taken from that Audiences node's output.

**Note:** The `Entity ID` has to come from a node upstream of the `Enroll in sequence` node — a mapping that points anywhere else is rejected with `This input must reference an upstream node.` Upstream is the whole of the constraint, so the two nodes don't have to be adjacent. An enrichment, a conditional, or a delay can sit between the Audiences node and the enroll node without breaking the mapping.

**Launching a draft sequence when you publish the workflow:** With `Add person to sequence`, you don't have to launch the sequence before publishing the workflow. When the workflow you're publishing has an `Add person to sequence` node pointing at a campaign that's still a draft, the publish dialog shows a `Launch sequence after publishing` checkbox (`Launch sequences after publishing` when there's more than one draft campaign). The checkbox is unchecked by default, and it doesn't appear when none of the campaigns are drafts.

-   **Checked** — once the publish completes, Clay launches each of those draft sequences.
-   **Unchecked** — the workflow publishes and the sequences stay drafts.
-   **If a sequence fails to launch** — the workflow stays published. The dialog switches to `Workflow published` and lists each sequence that didn't launch, with the reason and a link to the sequence so you can launch it from its own page.

The node reports its outcome back into the workflow, so you can branch on it. Re-running it for someone already in that campaign is safe: it reports them as already enrolled instead of enrolling them twice.

When it does decline a lead, the reason is specific:

-   The contact was missing data the sequence requires
-   The contact had no usable email address
-   The contact was enrolled in a related sequence too recently
-   The workspace was short on credits

If the error says **The campaign snippets could not be generated**, review the sequence's AI snippets and the fields they use. [Preview the copy with sample values](build-your-sequence.md#sample-data) so you can spot missing inputs or an instruction that needs revision before retrying.

If the error says **The campaign provider result could not be confirmed** or **The enrollment result could not be confirmed**, check the lead in the sequence's **Activity** tab before trying again. These messages mean Clay couldn't confirm the outcome. If the lead already shows as enrolled, it can continue on the sequence's sending schedule.

On the sequence side, `Lead setup` reads `No lead list` until an `Enroll in sequence` node enrolls someone, then switches to `1 workflow node` or `N workflow nodes` and lists each node with the number of contacts it has enrolled and an info tooltip explaining what that count covers.

## Setting up exclusions before your first send

Exclusions are worth ten minutes before your first send, because they are the cheapest way to keep a sequence off the people who shouldn't hear from you. In `Lead setup`, the `Exclusions` row shows how many leads are currently being filtered out and by what — `Audiences, cooldown, blocked`. Click the pencil to open `Configure exclusions`.

The row appears once a segment is attached, so on a blank sequence you'll see `Add leads` first.

### Exclude by segment

Under `Exclude by segment`, use `Select a segment to exclude` to add a People segment whose members should never be enrolled. The usual candidates:

-   Do-not-contact lists
-   Existing customers
-   Accounts already in a live conversation

You can add more than one, and each row shows how many leads it removes on top of the ones above it, with a running total at the bottom of the modal.

Exclusions are editable while a sequence is `Draft` or `Paused` and become view-only once it is live, so set them before you launch. On a live sequence the pencil becomes an eye and the modal header reads `Exclusions` instead of `Configure exclusions`, so you can still check what is filtering without changing it.

### Add to the blocklist

If you don't have a segment for it — or the list is simply a pile of addresses someone sent you — the blocklist is faster. It works across every sequence in the workspace and is applied at the moment of enrollment.

1.  Go to `Sequencer` in the left sidebar, then the `Blocklist` tab.
2.  Click `Add to blocklist`.
3.  In `Add to global blocklist`, use `Manual` for a single `Email or domain`, or `Import CSV` for a list.
4.  For a CSV, put one email address or domain per line, up to 1,000 entries per import. `Download example CSV` gives you the shape.
5.  Once the file is read, Clay reports how many valid entries are ready to add. Duplicates are collapsed, and rows that aren't valid addresses or domains are listed as ones that will be skipped rather than failing the import. Go over 1,000 and the import is blocked with `Too many entries` until you remove the excess.
6.  Confirm with the add button, which names the number of entries it is about to add.

Blocking a domain covers everyone at it, which makes a short list of competitor and customer domains a good first pass.

## Cooldowns and cross-sequence rules

Within a single sequence, each lead is enrolled once and receives its emails once. If you want to reach the same person again, build a second sequence — and as a rule of thumb, leave a couple of months between attempts unless the offer is genuinely different.

### Set a cooldown window

Across sequences, the spacing is yours to set. Where you set it depends on how the sequence enrolls:

-   **Segment sequences** — open `Configure exclusions` from the `Exclusions` row in `Lead setup`.
-   **Workflow sequences** — these have no `Exclusions` row, because there is no attached segment to filter. Instead, `Lead setup` carries its own `Cooldown` row, subtitled `Cooldown, blocked`, which opens `Configure cooldown`. Once the sequence is live the pencil becomes an eye labelled `View cooldown` and the header reads `Cooldown`.

Either way, choose a `Cooldown window`:

-   `None`
-   `30 days`
-   `60 days`
-   `90 days`
-   `Custom`, where `Custom cooldown window in days` takes anything up to 365

It is the number of days to wait before a lead can be sequenced again, and it is set per sequence — so a sequence with a 60-day window skips anyone enrolled elsewhere in the last 60 days.

### Choose which sequences trigger a cooldown

Which sequences count toward that window is controlled by `Trigger cooldowns`, under `Enrollment` in the sequence's `Settings` (click the sequence's name at the top of the page, then `Settings`). It is on by default, meaning enrolling a lead in a sequence makes them ineligible for other sequences during those sequences' cooldown windows. Turn it off on a sequence whose enrollments shouldn't hold anyone back — a small internal test, say.

**Note:** A new campaign starts with `Cooldown window` set to `30 days`, so it skips anyone enrolled in the last 30 days in another of your workspace's campaigns that has `Trigger cooldowns` on. Choose `None` if you don't want that. Older campaigns that never had a window saved stay at `None` until you set one. Duplicating a campaign copies its saved window, including `None`; if the original never had a window saved, the copy starts at `30 days`. If you want a lead in only one campaign at a time, set a window on each campaign and leave `Trigger cooldowns` on across the board.

## FAQs

### What makes a field required, and why does a blank one stop a send?

Every field your sequence references becomes required for enrollment, and the lead's email field is required too. Clay generates each lead's copy once, at enrollment, so a variable with nothing behind it would go out as a hole in the email — skipping that lead instead is the safer outcome. A field counts as blank if it is empty or contains only whitespace.

Two details are easy to miss:

-   Fields that come from the lead's company are read from their primary account in Audiences, so a lead can be missing a required field without anything looking wrong on the person.
-   When a sequence is running an A/B test, readiness is judged against the union of the fields both variants reference, because a lead could be assigned to either one.

### How do I stop sending to someone mid-sequence?

Pause them. An enrolled lead can't be deleted, but pausing stops the remaining emails while keeping their history and analytics intact.

Some of that happens for you. `Pause lead on segment exit`, under `Enrollment` in the sequence's `Settings`, is on by default: when a lead drops out of the attached segment, Clay pauses them in the sequence. That makes editing your segment filters a practical way to pull a group out at once.

Adding an address to the blocklist stops future enrollments rather than stopping a sequence already in flight, so pause first and blocklist second if you want both.

### Can I sequence a segment of companies?

Not directly — sequences enroll people, so a sequence reads from a People segment. That is also why `Export to email sequence` appears on People segments and not on Companies ones, and why an exclusion segment has to be a People segment too.

Target accounts by working from the people at them instead. Build a People segment filtered on the company attributes you care about — industry, headcount, tech, a signal on the account — and the sequence follows your account list without ever leaving the person level.
