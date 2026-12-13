---
title: Enrichment in Workflows
description: Guided workflow for enriching an Audiences segment with third-party data, with pre-configured trigger and write-back steps, test panel, and scheduling options.
last_synced: 2026-12-08T18:11:11.124Z
---

# Enrichment in Workflows

Enrich an Audiences segment through a guided workflow that opens with its trigger and write-back step already configured.

Enrichment in Workflows is the guided way to add third-party data to a segment in Audiences. Because the trigger and the write-back are already in place when you start from a segment, the first thing you do is pick an enrichment — and you can test it on real records before it touches the whole segment.

**Note:** The guided enrichment experience is in beta and comes with Audiences. If a segment's `Enrichments` panel has no `+` button, or `+` doesn't offer `Create enrichment workflow`, check your role: workspace admins and members can create enrichment workflows, viewers can't.

## Before you start

The guide builds the enrichment from data you already have in Audiences, so the segment needs to exist first.

1.  **Connect your sources in Audiences.** Whatever the enrichment should read from — your CRM, your warehouse, a CSV — see [Audiences](https://university.clay.com/docs/audiences) to get set up.
2.  **Build the segment you want to enrich.** Keep the first one small, so you can read every result while you're still tuning the setup.
3.  **Spot-check the fields the enrichment needs.** The guide maps enrichment inputs from segment fields, so a record with a blank company domain or email has nothing to map from.

## Building the enrichment

The guide runs in four steps — `Source`, `Enrich`, `Map fields`, and `Review & run`.

1.  Open the segment you want to enrich and go to its `Enrichments` panel. Click `+`, then choose `Create enrichment workflow`.
2.  On `Source`, confirm the segment you started from. Add more segments here if the same enrichment should cover several.
3.  On `Enrich segment`, pick what to run: an enrichment from the catalog, a waterfall, a Claygent, or a function. For a waterfall, pick a ready-made one under `Waterfalls` or choose `New waterfall` to build your own from providers Clay tries in order until one finds a result.
    -   Clay fills in most of the input mapping for you from the segment's fields. It's worth checking before you run, especially on enrichments that take more than one input.
    -   Placement and wiring are handled for you. You pick the spot — the `Enrich segment` placeholder at the end of the flow, or an insertion point before, after, or in parallel with a step that's already there — and Clay inserts the step and reconnects whatever sat on either side of it.
    -   You can drag steps anywhere on the canvas, and when you add one, Clay makes room around that spot so nothing overlaps.
4.  On `Map fields`, point each `Workflow output` at the `Segment field` it should land in. Suggested pairings arrive already filled in, and `Add field` creates a new segment field when nothing existing fits.

Moving on from `Map fields` adds the `Upsert segment record` step that writes the data back.

### Testing as you build

The test panel gives you one row per record and one column per step, so every intermediate output is visible rather than just the field that lands in the segment. It's the fastest way to see what an enrichment actually returned for a particular person or company.

-   `Add` → `From a segment` pulls records in from the segment. Include a few thin ones on purpose — the records missing a domain or a title — since those are where mappings tend to break.
-   To iterate on one step, change its settings and run just that node, on a single record if you like. Nothing upstream has to run again.
-   The run log for a row shows why a step returned nothing.

### Switching to the manual builder

The guide covers the common shape: read a segment, enrich it, write the results back. For anything more involved, the utility steps are where the orchestration lives, and you can add them at any point in the guide rather than switching editors.

If you'd rather build the rest by hand, `Guide actions` → `Switch to manual builder` hands the workflow over to the standard editor. Your steps stay exactly as they are, but the guide doesn't come back for that workflow, so finish the field mapping before you switch. `Close guide` only hides the panel, and you can reopen it.

## Reviewing and running

`Review & run` summarizes what you built, and it's where the workflow goes live. `Credit cost` estimates what a run will spend, and once there are runs to count, `Status` fills in `Completed rows`, `In-progress rows`, and `Errored rows`. `View runs` opens the full run history.

The `Run` button gives you two ways to finish, and the one you pick decides whether you spend credits now.

-   `Publish and run` opens the publish dialog. Keep `Run workflow after publishing` checked and click `Next` to see the credit estimate on `Run after publishing`, then click `Publish and run` to start the run. To put the workflow and its triggers in place without spending credits yet, uncheck it and click `Publish`.
-   `Test on …` runs against the rows in the test panel instead of going wide, so you can keep iterating.

### Keeping the segment enriched over time

Two settings under `Manage runs` on `Review & run` decide whether the enrichment keeps working after that first run:

-   `Auto-enrich new records` enriches records in the background as they join the segment.
-   `Recurring enrichments` re-enriches everything in the segment on a schedule. This is the setting that keeps the data fresh: without it, an enriched field holds whatever was true on the day it ran, while titles, headcount, and funding keep moving.

Either one can be switched off and back on later, and `Pause` on `Review & run` stops both at once. A paused workflow shows `Resume` or `Resume all` there, and resuming asks whether to also continue runs that stopped partway, which can use credits.

## Where the enrichment lives afterward

What you built is a workflow, so it's reachable from Audiences and from Workflows both — the same enrichment, three ways in.

| Where to find it | What you can do there |
| --- | --- |
| The segment's Enrichments panel | Read its status at a glance, open View runs or View workflow, rename it, or delete it. Each card also shows which segments it's Operating on. |
| Data hub → Workflows | See every workflow that runs on a segment, enrichment workflows included, in one table with its Status and Segments. |
| Workflows | Everything the standard editor gives you: the Graph, and Runs for tracing a single record across every step. |

See [Workflows](https://university.clay.com/docs/workflows) for how runs, versions, and publishing work more generally.

## FAQs

### Why doesn't the guide appear on a workflow I already have?

The guided stepper is attached to a workflow when it's created from a segment's `Enrichments` panel — it isn't a mode you can switch on afterward. A workflow built in the standard editor opens in the standard editor, and so does one where someone has chosen `Switch to manual builder`, since that choice is permanent for that workflow. To get the guide back, create a new enrichment workflow from the segment.

### Can I change the field mappings after the enrichment has run?

Yes, and nothing has to be rebuilt. Reopen the workflow from the segment, go back to `Map fields`, and repoint an output or add a new segment field. Adding a whole enrichment step works the same way — the `Upsert segment record` step picks up the new output as soon as you map it.

### How do run conditions and formulas from tables translate here?

They become steps rather than column settings, but you don't have to build them on the canvas. For a run condition, open the enrichment's setup panel and go to `Run settings`. Under `Run condition`, describe when the step should run or choose `Build manually` — either way, Clay adds a `Conditional` in front of that step and connects it, and records that don't meet the condition stop there rather than running the enrichment. Come back to the same section later and it offers `Edit run condition` instead.

A formula becomes a `Code` step returning the value you want mapped. It's the same logic expressed a different way, so give yourself a bit more time on the first one than a table column would take.

### Is this the same as bulk enrichment?

They're separate things that both sit under `+` in the `Enrichments` panel. `Create enrichment workflow` builds what this doc describes, while `Create enrichment table` is labeled `Legacy bulk enrichment` in-product and gives you the older table-shaped setup. Some workspaces see only the workflow option.

There's also a separate `Bulk enrichment` product, created from `New` on the homepage. That one sends results straight out to a destination like Salesforce or Snowflake instead of writing back to Audiences, and it deletes enriched rows once the export succeeds — see [Bulk enrichment](https://university.clay.com/docs/bulk-enrichment) for that one.
