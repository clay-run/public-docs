---
title: Workflow FAQs
description: "Answers to common questions about Clay Workflows, including access and plans, run failures, costs and credit limits, pausing triggers, list handling, and how Workflows works with Audiences and tables."
last_synced: 2026-12-08T18:08:16.136Z
---

# Workflow FAQs

Answers to common questions about access, scale, list handling, and how Workflows sits alongside Audiences and tables.

Workflows is Clay's orchestration layer — a graph of connected steps that a trigger starts and that runs once per record. This page covers the questions that come up most often once you start building, and the workarounds for the things Workflows doesn't do yet.

## FAQs

### Who can create and edit a workflow?

Anyone with member access can create workflows, edit them, and run them, and can delete the workflows they created; workspace admins can delete any of them. View-only roles can open a workflow and read its runs but not change it. If you see `You do not have the proper access for workflows in this workspace`, your role is what's in the way.

A workflow's `Access permissions` section in workflow settings can also set `Edit access` to `Admins and invited collaborators only`. With that setting, only the workflow's owner, workspace admins, and the collaborators you invite can edit and run that workflow, and other members can still view it. Only the workflow's owner or a workspace admin can change it. If that setting is what's blocking you, you'll see `You do not have permission to access this workflow` instead. Workflow `Access permissions` is rolling out gradually, so you may not see it in your workspace yet.

`Integrations` in workflow settings is visible to everyone, but only workspace admins and editors can change what a workflow exposes there.

Access to Workflows itself is separate from your role, and every plan includes it. If `Workflows` isn't in your left sidebar under `Orchestration` at all, your Growth Strategist or Clay support can help.

### Which plans include Workflows?

Workflows is available on every plan, including free and trial plans, where each workflow can run up to 100 times in total. On the modern Enterprise, Growth, Launch, and Flex plans it's available indefinitely (the Flex plan is rolling out gradually, so it may not be available to your workspace yet), and legacy Enterprise customers keep it indefinitely as well — the time limit below applies only to the legacy self-serve plans.

What varies by plan is which trigger sources you can use. `Webhook` and `Segment` need a paid plan, but they stay visible with an upgrade badge on their card rather than being hidden.

Starter, Explorer, and Pro have full access for a limited time. After that, Workflows on those plans moves to a free-plan experience rather than switching off, with limits on runs and run history. The workflows you built and the data they've written back to Audiences stay either way, so moving to a modern plan is what restores full access. Your Growth Strategist or Clay support can tell you where your workspace stands.

### When should I use a workflow instead of a table or Bulk Enrich?

Reach for a workflow when something needs to run on its own — on a trigger or a schedule — and when different records should take different paths depending on what you learn about them. Routing, branching, and event-driven plays on individual records are what it's built for.

Tables are still the better fit when you want cell-by-cell visibility on a working set you're exploring or prototyping, or when you need a data source that isn't in Workflows yet. [Bulk enrichment](https://university.clay.com/docs/bulk-enrichment) is the better fit for running the same set of enrichments across a large existing record set and keeping it current over time. The durable split: [Audiences](https://university.clay.com/docs/audiences) is where your data lives, and Workflows is how you act on it.

### How do Workflows and Audiences work together?

Audiences holds the records and the segments; Workflows acts on them. The usual shape is a loop — a record enters a segment, that starts a run, the run does its work, and `Write to Audiences` writes the result back to the profile.

That write-back is what makes the loop useful. Results land on the record rather than in the run, so a field a workflow produced is immediately available as a filter in every other segment, including segments that trigger other workflows. Keeping Audiences as the source of truth is also what lets separate runs coordinate at all.

### How do I send workflow results to a Clay table?

Add an **HTTP API** step after the step that produces the data, such as a **Code** step that parses an incoming webhook. Set the method to POST, use your [table webhook URL](webhook-integration-guide.md#creating-a-table-with-webhook), and put the fields to send in the JSON body. If the table webhook uses an authentication token, add it in the `x-clay-webhook-auth` header.

A POST creates one row by default, even if the body is a JSON array. To send one row per item, set the HTTP API step to **Each item, one at a time** and select the output list. See [webhook request body format](webhook-integration-guide.md#request-body-format) and [idempotency keys](webhook-integration-guide.md#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows) for how payloads and repeat requests are handled.

To save people or companies directly to their Audiences profiles, use **Write to Audiences**. See [How do Workflows and Audiences work together?](#how-do-workflows-and-audiences-work-together).

### What happens when a run fails?

The run stops at the step that failed and keeps everything it produced up to that point, so you can open it and read that step's input, its error, and any partial output. Failed runs generally cost little or nothing, since you're only charged for the lookups and AI that actually ran before the failure.

A few errors have recognizable causes. A tool-not-found error usually means the integration isn't configured for your workspace. An invalid-input error usually means a reference is pointing at a field that doesn't exist in the upstream output. A rate-limit error means a provider throttled you rather than anything being wrong with the graph. Fix the cause, publish, and re-run — a run carries the version it started on, so your fix applies to the next run rather than retroactively to the one that failed.

### Can one workflow call another?

Yes, through workflow functions. A workflow is started by its own trigger, so an ordinary workflow can't be called from another workflow, but you can build reusable workflow logic as a workflow function and call it as a step from any number of other workflows. To create a workflow function, choose `Create from scratch` → `Workflow function` when you create a function, build it like any workflow, and publish it. Other workflows can then add it from the step picker, where it's listed as a `Workflow function`. Each calling workflow either follows the `Latest` published version of the function or is pinned to a specific version, and the calling workflow's run shows the function's steps as a nested trace. You can also call table functions from a workflow. Workflow functions aren't enabled in every workspace yet, so if you don't see the `Workflow function` option, contact support. See [Workflow functions](https://university.clay.com/docs/workflows#workflow-functions).

There is one indirect route worth knowing about. A workspace admin or editor can expose a workflow as a routine under `Integrations` in workflow settings, including to `Claygent` — and a `Claygent` step can then reach it as a tool. It's a longer way around than a function, and the calling step is agentic rather than deterministic, so treat a function as the default and this as the exception.

### Can a step run once for each item in a list?

Yes. Enrichment, Claygent, and code steps each have a `Run settings` section, where `Run on` decides whether the step runs once or repeats. `Each item, one at a time` repeats the step for every item in the list you choose under `List`, all inside the same run. When a people or company search feeds the step, choosing `Each item, one at a time` picks that search's results for you, shown under `List` as `People search results` or `Company search results`.

By default, a repeating step lets the run continue when some items fail and others succeed. Uncheck `Keep going, even if some items fail` if a partial result shouldn't count.

For pure logic, a `Code` step can also work through a list on its own, since it iterates freely over data within a record. It can't call an enrichment or any other Clay action, though — that work belongs in its own step.

### Can a workflow loop back on itself?

No — the graph runs one way, so there's no cycle or counting loop between steps. Iteration happens inside a step instead, either by setting the step to repeat over a list in its `Run settings` or by looping over the data in a `Code` step.

If what you want is for something to happen repeatedly over time rather than within one run, that's a trigger question rather than a graph question: a trigger with its `Type` set to `Scheduled`, on a `Segment` source or with `None`, gives you a fresh run on each pass, which is usually what people are reaching for.

### Can a step query several objects at once, or join across sources?

A step reads from one source at a time, so joins happen a step later rather than inside the query. Load each source in its own step, then use a `Code` step to match and merge them in memory. That's also where many-to-many mapping belongs — scoring a set of accounts and assigning each one to a rep is a single code step once both sets are loaded.

### Can two runs share data?

Each run is fully independent, which is exactly what lets a batch process thousands of records at once without them queueing behind each other. The trade-off is that a run can't read another run's output.

When two runs genuinely need to see the same state, keep that state in Audiences: have the first run write it with `Write to Audiences`, and have the second read it off the record. Audiences is the shared memory between runs.

### Can I run just part of a workflow?

You can run a single step on its own from that step's settings panel, against a test record, a previous run's data, or values you type in. That's the fast way to prove out one step's configuration without paying for the steps around it.

A step you run this way executes on its own and stops. To carry on from a step through everything downstream of it, find a record that has already run in the workflow's results table, hover that step's cell, click its play button and choose `Run from here`: the new run reuses that run's earlier results and runs the step and everything after it again. A workflow that runs on a segment can also run on a set number of its members instead of the whole segment, which you choose when you start the run. If the workflow has more than one segment, that number applies to each segment.

One thing worth knowing before you publish: a manual run and a triggered run can resolve input mappings differently, so a mapping that renders correctly on a manual run is worth confirming on a real trigger.

### How much will a run cost before I run it?

Estimates show up in three places: each step's configuration panel as you set it up, the panel when you run a single step, and on the `Run after publishing` step when you publish with `Run workflow after publishing` selected. Between them you can size most things before committing.

For the whole workflow, hover over `Run` or `Run test` in the toolbar at the upper right of the workflow canvas to see the estimated cost of one run, shown per run (for example, `~2.5 / run`). This per-run estimate prices the whole graph, not just one step: when the workflow has more than one trigger, it uses the most expensive trigger's run, and when a condition splits the path, it counts the most expensive branch. It prices the draft you're editing, or the version you're viewing. The `Credits` row in workflow settings shows the same whole-workflow estimate for the published version. If the estimate can't be calculated, hovering `Run` shows no tooltip, and when the main toolbar button reads `Publish`, it shows no estimate.

What there isn't yet is a per-run cost breakdown after the fact beyond the per-step credit usage on the trace. For anything large, run a small test batch first, read the actual credit usage on those runs, and scale up from there rather than relying on the estimate alone.

### How do I cap what a workflow can spend?

On Enterprise plans, give the workflow a credit limit from the `Credit limit` section of workflow settings. Only workspace admins can set or change it, and anyone else sees the section read-only.

The limit is one running total across the workflow's runs, so spend keeps building from run to run and doesn't reset with your billing cycle. `Reset spend` in the same section starts the count over without changing the limit.

When a run reaches the limit, it fails, and opening it shows `The workflow paying for this run has reached its credit limit. A workspace admin can increase it.` For which runs count against the limit, see [Credit spend limits FAQ](https://university.clay.com/docs/credit-spend-limits-faq).

### Can I get the credits a run used in the webhook response?

No. When you start a workflow by sending a request to its webhook, the response confirms that Clay received the request. It doesn't include the credits or actions the run used.

To get credit usage for each workflow run in your own system, use the workflow runs query endpoint of Clay's Public HTTP API, which is currently in beta:

1.  Create a workspace API key: open **API and CLI** in the left sidebar (under **Orchestration**), select the **API keys** tab, and click **Add API key**. Choose the **Public API** scope. The user tied to the key needs permission to read workflows in the workspace.
2.  Send `POST https://api.clay.com/public/v0/workflows/runs/query` with the key in the `clay-api-key` request header. For the query syntax, call `GET https://api.clay.com/public/v0/workflows/runs/query/reference`.
3.  Each run in the response includes `data_credits_used` (data credits) and `action_credits_used` (actions) for that run.

Querying workflow runs is read-only and uses no Actions or Data Credits. A select query returns up to 100 runs per page. Use the response cursor to get more results. See the [runs query reference](https://developers.clay.com/api-reference/workflowsruns/search-runs-by-query-beta) and [Public API rate limits](https://developers.clay.com/public-api/rate-limits).

To see which steps failed in a run, use `clay workflows runs steps <workflowId> <runId> --status failed`. See [Retrying failed workflow runs via the CLI](run-progress.md#retrying-failed-workflow-runs-via-the-cli) for CLI access and retry steps.

To review workflow spend in Clay instead, go to `Settings` → `Usage` and open the **Workflows** tab. It shows credit spend per workflow for the date range you choose. Click the chart icon next to a workflow to see its spend by run. See [Credit usage](https://university.clay.com/docs/credit-usage).
### How do I pause a workflow so it stops running and spending credits?

To stop a workflow without deleting anything, pause its triggers. Pausing is per trigger. There's no single switch that pauses a whole workflow, so pause every trigger that can start it. A paused trigger stays on the workflow with its settings intact, which suits a workflow you only need at certain times, like during an outreach push or around an event, and want to switch back on later.

To pause a workflow trigger:

1.  Open the workflow and select the trigger node on the canvas. Its triggers appear as cards in the side panel.
2.  On the trigger's card, click `Pause`.
3.  The card's status badge changes from `Live` to `Paused`. Once every trigger on the node is paused, the node shows `paused` instead of `live`.

Pausing a trigger also pauses any runs it started that are still in progress. Those runs stop where they are rather than being cancelled.

You can pause automatic triggers such as segment, schedule, and webhook triggers. Manual and CSV triggers only run when you start them. A `Clay table` trigger has no `Pause` option in the workflow's side panel either, because Clay table triggers are managed from the table rather than from the workflow.

To turn a paused trigger back on:

1.  On the trigger's card, click `Resume`.
2.  In the `Resume trigger?` dialog, decide whether to tick `Also resume all paused runs from this trigger`. Ticked, the runs that were paused continue from where they stopped and may use credits. Left unticked, those runs stay paused and only new runs start.
3.  Click `Resume trigger`. The badge goes back to `Live`.

If you won't need a trigger again, use `Remove` on its card to delete it.

### Is every enrichment, source, and signal available in Workflows?

The action library is at parity, so anything you can run as an enrichment in a table you can run in an `Enrichment` step, and which actions you see depends on your plan exactly as it does in a table. Sources come in as triggers: `Find leads` runs people and company searches, including Google Maps, and `More sources` covers providers like Openmart, Salesforce, and Google Sheets. `More sources` is rolling out gradually, so you may not see it in your workspace yet. Not every table source and signal is available in Workflows.

When you need one that isn't, build that part where it does exist and meet the workflow at the record: run the source or signal against your data so the results land in Audiences, then trigger the workflow off a segment that filters on them. The workflow reads the record, so it doesn't matter which surface filled the field.

### Are waterfalls available in Workflows?

Yes. Waterfalls are available in Workflows for every workspace that has Workflows turned on. To add one as its own step, click **+** below the step it should run after and open **Waterfalls** to pick a ready-made one, or click **Create a new waterfall** to choose your own providers. You can also reach waterfalls from an **Enrich** step. In the enrichment panel, click the **Waterfalls** card on the **For you** tab or search for the data point you need, such as `Phone number`. To build your own provider sequence there, click **New waterfall**. A waterfall can have up to 50 providers, which run in the order you set and stop at the first result that passes. See [Adding a waterfall in Clay Workflows](https://university.clay.com/docs/building-a-data-waterfall#adding-a-waterfall-in-clay-workflows) for the full steps.

If you want the same waterfall shared between your workflows and your tables, you can still put it inside a function and call that function with a `Function` step: the function runs the waterfall, and the workflow branches on whatever it returns. See [Managed functions](https://university.clay.com/docs/managed-functions).
