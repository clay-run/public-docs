---
title: Workflows
description: "Build Clay workflows: graphs of connected nodes that start on a trigger, branch on your logic, and run once per record, with node types, testing, versioning, and credit guidance."
last_synced: 2026-12-17T21:48:24.728Z
---

# Workflows

Build a graph of connected steps that starts on a trigger, branches on your logic, and acts on one record at a time.

Workflows is Clay's primary orchestration layer. A workflow is a graph of connected nodes that a trigger starts. It runs once per record or event — where a table enriches a list row by row, a workflow moves a single record along a path, with branching, conditions, and logic on the way.

### Introduction to Workflows

Common things people build:

-   **Inbound lead qualification and routing** — enrich a form submission, score it, and send it to the right rep.
-   **Signal-based outbound** — start from an intent signal, research the account around it, and fire the play once the full picture qualifies.
-   **Account-based marketing** — qualify accounts into a coordinated multi-channel play instead of working from a static named-account list.

## Building a workflow

Workflows lives under `Orchestration` in the left sidebar, or under `Workflows & tables` if your workspace has the combined view (see **Organize workflows in folders** below). Three surfaces build the same thing, so you can start in one and continue in another.

**Already using Clay tables?** `Import a workbook` on a new workflow's empty canvas is the fastest way in. Clay scaffolds the graph from the workbook's schema, so your columns arrive as steps and you start from something that already matches your data rather than describing a workflow from scratch.

**From your terminal or a coding agent.** The Clay CLI and agent plugin create workflows, edit steps, look up actions and their input schemas, test runs, inspect them step by step, and manage version history — and they print JSON, so they script cleanly.

Workflows is the Clay surface built for this; tables can't be created through the API or CLI. See [Clay API & CLI](https://university.clay.com/docs/clay-api-cli) for installing the plugin and signing in.

**With our global agent.** Open Clay, our global agent, using the **Tasks** button in the workflow editor toolbar and describe what you want, and it builds or edits the graph for you. It can see the workflow you have open, so you don't need to name or link it first. Giving it work takes editor or admin access to the workspace. See [Global agent](https://university.clay.com/docs/global-agent) for what else it can do and when it waits for your approval.

**Note: The global agent is in beta.** The step types it can add depend on what your workspace has enabled, so read what it builds before you publish.

### Build workflows by prompting in Clay

**On the canvas.** Click `Workflows` → `New workflow`. Clay creates it as `Untitled workflow` and drops you straight onto the canvas with the name selected, so you can rename it and start building.

On the empty canvas, choose `Import a workbook` to scaffold the graph or `Build manually` to start from an empty trigger node. Depending on your workspace, you can also choose `Start with a segment` or open `Guides` → `Enrich segment`. From there, add steps from the node library, or drag out from a node's handle, then connect steps by drawing an edge between them.

**Adding nodes from the `Node library` sidebar.** The `Node library` stays open as a sidebar on the right side of the workflow editor, so you can add steps without opening a separate menu. It groups nodes into `Categories` such as `Enrich`, `Waterfalls`, `Functions`, and `Signals`. The `Search nodes...` box searches across individual node types — enrichments, waterfalls, functions, Claygents, and signals — not just the category names. Click a specific enrichment or waterfall and Clay adds the node already set up with it, so you don't need to add a blank node and configure it afterwards. The `Node library` sidebar is rolling out gradually. If you don't see it in your workspace, open the node palette with `Add` to pick from `Triggers` and `Nodes` instead — its search finds any step by name.

**From a template.** When someone shares a workflow template link with you, open it while you're in the workspace you want the workflow in. Clay asks `Copy this workflow?`, and `Copy workflow` creates a new workflow there and opens it, leaving the template unchanged. Steps that read Audiences fields come over without those field references, so remap them before you publish.

**From a workflow you already have.** Choose `Duplicate workflow` to make a separate copy of its steps. You can edit the copied steps without changing the original workflow. A step in the copy can still call the same [Clay Function](functions.md) as the original. If you want separate Function logic, [duplicate the Function](functions.md#how-do-i-duplicate-a-function-within-my-workspace) and point the copied step to it.

**Who can do what.** Workspace members can create, edit, and run workflows, and can delete the ones they created. Workspace admins can delete any workflow. To limit who can change a workflow, open workflow settings and set `Edit access` under `Access permissions` to `Admins and invited collaborators only`, then use `Add collaborators`. People with edit access can also run the workflow, and the rest of the workspace can still view it.

`Integrations` in workflow settings is the section that exposes a workflow as a routine, so it can be called from the Clay API, CLI, and MCP clients or as a tool inside a Claygent. The `Claygent` option is rolling out gradually, so you may not see it in your workspace yet. Everyone can see that section, but only workspace admins and editors can change what it exposes.

### Organize workflows in folders

You can put workflows in the same folders you use for workbooks and tables, and find workflows, workbooks, tables, and folders together under `Workflows & tables` in the left sidebar. This is rolling out gradually, so you may not see it in your workspace yet — until it reaches you, workflows and tables keep their separate `Workflows` and `Tables & workbooks` entries.

To move a workflow into a folder:

1.  In `Workflows & tables`, open the menu on the workflow's row and click `Move`.
2.  Choose a folder, then click `Move to this folder`. To take a workflow out of a folder, choose the top level of your workspace and click `Move to workspace`.

The workflow now appears inside that folder, next to any workbooks and tables stored there.

### Manage an existing workflow

Open the menu on a workflow's row in the workspace's workflow list. Choose `Rename` to change its name or `Duplicate` to [make a separate copy of its steps](#building-a-workflow). If you have billing access, choose `Credit usage` to view that workflow's spend.

### Delete or restore a workflow

If you have permission to delete a workflow, choose `Delete` from its row menu and confirm. The workflow moves to workspace **Trash**.

To recover a workflow listed in **Trash**, open its row menu and choose `Restore`, then confirm. The restore action requires permission to delete that workflow. Its triggers come back turned off. Turn on the triggers you want to use and recreate any workflow alerts you still need.

## Triggers

Every workflow starts at its trigger node: it defines the run's initial input, and it's the only step with nothing upstream of it. Click the empty trigger node to open `Create trigger`. Pick a `Source`, then a `Type` if the source supports more than one. Add more than one trigger if the same logic should fire from several places.

Some triggers depend on your plan. `Webhook`, `Segment`, and `Sequencer activity` can show an `Upgrade` badge when your plan doesn't include them.

-   `None`, `Manual` — you click `Run workflow` and supply the input, so the trigger needs a defined input schema before a manual run becomes available. Best for testing on one record or a small batch while you build. This is also the trigger behind a workflow called from the CLI or from a Clay table.
-   `Segment`, `On event` — one run per record that enters an audience segment by default. Choose **Leaves** under **Run when a record** to run on exits. Clay detects membership changes when the segment refreshes, so edits to a record that stays in the segment don't start a run. To act on a signal, build a segment where that signal is true and use **Enters**. See [Connecting a workflow to a segment](https://university.clay.com/docs/audiences#connecting-a-workflow-to-a-segment).
-   `Segment`, `Scheduled` — reruns the workflow for every member of a segment on a schedule you set. Best for recurring passes over a whole segment, like a nightly re-score.
-   `None`, `Scheduled` — starts one run each time the schedule fires, without a segment. Best for a standalone job, like a daily digest.
-   `Webhook` — Clay generates a URL, and each POST to it becomes a run. Best when the event starts outside Clay, like a form submission. Define the payload by pasting a sample JSON body or a cURL command and Clay infers the input schema, then copy the URL and a ready-made cURL from the trigger card.
-   `Sequencer activity` — one run per email event from your Clay sequences. Under `Email events`, choose at least one of `Email sent`, `Email opened`, `Link clicked`, `Replied`, `Email bounced`, or `Unsubscribed` (all are selected by default), then choose a single sequence or `All sequences`. Only draft, active, or paused sequences that enroll leads from an audience appear in the list; if none do, add an audience to a sequence first. Best for reacting to what a lead did, like routing a reply to a rep. Sequencer activity is in beta: if the trigger doesn't start runs when your sequence has activity, contact support to turn it on for your workspace.
-   `CSV` — a run for each row of a file you upload. Best for a one-off list you want to push through a workflow you already have.
-   `Find leads` — a people or company search, run manually or on a schedule, with one run for each record it returns. Choose `Find people` or `Find companies` to build a new search, or start from a saved one; each time it runs, the search can return up to 5 million records. Best for sourcing a whole market into one workflow instead of splitting it across tables. `Find companies` can also search Google Maps for local businesses by location and category. This option is rolling out gradually, so you may not see it in your workspace yet.
-   `More sources` — one run for each record a provider's source returns, run manually or on a schedule, like OpenMart's local business search, a Salesforce report, or a Google Sheets sheet. Best when the list you want to act on lives in another tool. `More sources` is rolling out gradually, so you may not see it in your workspace yet. Some sources, such as `Import rows from Snowflake`, can only run in full. If you start a run on one of these sources with `Choose number of records`, the run doesn't start and Clay shows "This source doesn’t support choosing a number of records. Run the entire source instead." Start the run again with `Entire source` selected.

### Use Audiences signal results in a segment-triggered workflow

A segment trigger passes the Audiences record's fields and ID. A People segment trigger can also include linked company data. To retrieve signal results, such as a contact's previous and current companies after a job change, add a lookup after the trigger.

1.  Add a **Look up in Audiences** step. Set **Object type** to **People** for job change results.
2.  Under **Fields to filter by**, select **Audiences Person ID** and map it to the trigger's **id**.
3.  Under **Data to include**, select **Signals**. Use **Signal data to include (days)** to adjust the lookback.
4.  Reference the returned signal results in the steps that need them.

Signal results are stored on the record and can be retrieved even when a different segment triggered the workflow. See [Connecting a workflow to a segment](audiences.md#connecting-a-workflow-to-a-segment) for setup and access requirements.

### Webhook trigger limits

The URL for a published **Webhook** trigger accepts 100 requests per second per webhook stream, with a burst of up to 100 requests. Each trigger URL has its own budget.

If the stream exceeds that limit, Clay returns `429 Too Many Requests` without enqueueing a run for that request. Wait at least the number of seconds in the response body’s `retryAfter` field before retrying from your sending system.

```json
{"error":"TooManyRequests","message":"Rate limit exceeded. Too many webhook requests.","retryAfter":1}
```

## Node types

| Node | What it does | When to use it | Cost |
| --- | --- | --- | --- |
| Enrichment | Runs one Clay action, like finding an email, enriching a company, or writing to a CRM | Any single enrichment, lookup, or external action | Varies by action. Read-only lookups such as Snowflake `Look up row` and Salesforce `Look up record` use 0 Actions. |
| Function | Calls a reusable Clay function | Reusing governed enrichment or qualification logic | No added credit or action cost — the steps inside it charge as usual |
| Claygent | Runs a Claygent — an agent with a prompt, a model, and its own tools. New Claygents use Auto, which picks a model per task | Work that needs reasoning or judgment | 1 action + credit cost of AI run |
| Write to Audiences | Writes results back to a contact or account in Audiences | Persisting what the run produced | Free |
| Add person to sequence | Saves a person to Audiences and adds them to a Clay sequence's lead list | Sending people from a workflow straight into a sequence | See [Costs, plans, and limits](https://university.clay.com/docs/getting-started-with-sequencer) in Sequencer |
| Conditional | Branches the graph on rules, code, or an AI judgment | Sending a record down one of several paths | Free for Rules and Code; For AI, same as Claygent |
| Classify | Sorts a record into one of the categories you define | Yes/no or fixed-category decisions on data you already have | Free for a limited time during alpha |
| Code | Runs Python for transforms, scoring, and routing logic | Deterministic work between agent and action steps | Free |
| Delay | Pauses the branch it sits on before the next node runs | Giving a downstream step time it needs | Free |

### `Enrichment`

Runs a single Clay action: find an email, enrich a company or a person, read or write a CRM record, post to Slack. This step has Clay's full action library behind it, and you can choose which connected account runs the action. Its output is wrapped one level deeper than you'd expect — see **Connecting nodes** below.

To try several providers for the same value, pick a waterfall instead of a single action. In the step's picker, `Waterfalls` lists ready-made waterfalls and `New waterfall` builds your own; order up to 50 providers under `Providers`, and they run top to bottom, stopping at the first result that passes. If your workspace has the `Node library` sidebar, you can skip the blank step: open `Waterfalls` in the sidebar, pick a waterfall, and Clay adds the node with that waterfall already configured.

**Hide blank inputs on actions with many fields.** When an `Enrichment` step's action has 10 or more inputs — a CRM `Update object` action, for example — the step's input section shows a `Show only mapped fields` switch. Turn it on to hide every input that doesn't have a value mapped yet, so you can check what the step will send without scrolling past blank fields. Turn it off to see all inputs again. Actions with fewer than 10 inputs don't show the switch.

#### Static IP for HTTP API steps

After Clay enables static IP for your workspace, open the **HTTP API** enrichment step, expand **Advanced**, and turn on **Use static IP**. The switch starts off. Contact your Clay account team or support for the current IP addresses. See [IP allowlisting](http-api-integration-overview.md#ip-allowlisting) for availability and table setup.

### `Claygent`

Points the step at an existing Claygent rather than configuring one inline. Pick the agent, then pick a `Version` — `Current` to follow the agent as it changes, or a pinned `v#` to hold this workflow steady while the agent evolves.

The `Prompt` and `Model` show read-only here; `Edit in Builder` opens the Claygent builder if you need to change them. If the agent has moved on since you wired the step, Clay surfaces `Not using current Claygent version` with a one-click update.

A new Claygent's `Model` reads `Auto`, where a model router classifies each web research task and runs it on a model that fits:

-   A cheap, fast one for a simple lookup
-   Stronger ones for hard research

Billing follows whichever model ran the task, so the credit cost varies from record to record.

An existing Claygent keeps the model it already uses, and you can switch any Claygent to a specific model at any time in [Claygent builder](https://university.clay.com/docs/claygent-builder). For how variable pricing works, see [How AI is priced](https://university.clay.com/docs/ai-pricing).

The agent's tools are set in the builder, not on the node:

-   `Web search` gives it the internet.
-   `Find contacts and jobs` lets it look up people and open roles at a company.
-   `Access all business context` hands it your ICP and company details.
-   You can also connect your own MCP servers.

Use this step for the parts of a play that need judgment rather than a fixed lookup: scoring a lead, classifying a company, reading a site and returning a structured verdict. Because the agent chooses which tools to call and in what order, the same input can produce slightly different output run to run.

### `Conditional`

Branches the graph. Each branch gets its own outgoing connection point, and you pick how the decision is made from three tabs:

-   `Rules` — a filter builder over field values, evaluated top to bottom with the first match winning. Free. Use it for clear-cut routing, like a personal email address against a work one. When no rule matches, the node follows its `Otherwise` connection if one is present. `Otherwise` is a built-in branch label. If you leave it unconnected, select `End run when no rule matches` to end the run successfully. With no connection and the option cleared, the run fails.
-   `Code` — a Python handler that calls `context.transition_to()` to pick the branch, for logic the filter builder can't express, like a combined recency-and-status gate. Free. See **Routing to several branches in code** below.
-   `AI` — a prompt plus named routes, for a call that needs reasoning, like whether an account is a strategic fit. Costs about one action.

Reach for the cheapest mode that expresses the decision. When a rule checks a field that may be missing, a positive content check like _email contains @_ holds up better than a not-empty check, which can pass on an absent value. Switching modes clears the step's existing connections, so Clay warns you first.

#### Troubleshooting conditional steps

| Message in the workflow run | What to check |
| --- | --- |
| **No rule matched, and nothing is connected to “Otherwise”, so the run stopped.** | Connect the **Otherwise** branch to a fallback step. If unmatched records should end the run successfully, turn on **End run when no rule matches** instead. |
| **Rule [number] matched, but no step is connected to it, so the run stopped.** | Connect the branch named or numbered in the message to its next step. Clay follows the first matching rule. |
| **The AI couldn’t choose which path to take, so the run stopped.** | Review the instructions and the data supplied to that run. Clarify when each named path applies, check that each path connects to the intended step, then run again. |

### Routing to several branches in code

A `Code` conditional takes its branches from the code itself: Clay reads the `context.transition_to()` calls in your handler and turns each distinct one into its own outgoing connection point on the node.

1.  Add the nodes you want to route to first, so each one exists on the canvas with a name you can refer to.
2.  Open the conditional, choose `Code`, and add the fields your logic needs under `Inputs`.
3.  In the handler, call `context.transition_to('Node name', 'condition_label')` once per branch. The first argument is the target node's name or ID, and the second is the label Clay shows on that branch — leave it off and the branch takes the target's name instead.
4.  Each distinct label becomes a branch as Clay reads the code, and wherever the first argument matches a node, Clay draws the edge for you.
5.  Drag from the connection point of any branch that didn't resolve to the node you meant.

Write both arguments out as text in the call rather than building them from a variable, since Clay reads them from the code without running it. If two nodes share a name, Clay asks you to use a unique name or the node's ID instead.

Branches are keyed on the label, so two calls sharing one label collapse into a single branch — vary the label when you want separate paths. Once its script defines branches, a code conditional follows only an explicit route. If the code chooses none, the run fails. Route to a name that isn't connected and the run fails too, naming the steps it could have continued to.

### `Classify`

Sorts a record into exactly one of the categories you define, so later steps act on a fixed answer instead of free text. Classify doesn't research or reason through several steps. Reach for it when the answer is already in the record, like an ICP fit check or a persona tag, and use `Claygent` when the step needs web research.

**Note:** Classify is in alpha, and during the alpha its results may not always be accurate. Classify is free for a limited time during alpha. Check its output on a few test runs before you publish a workflow that depends on it.

To add one, open the node palette and choose `Classify`, then configure the step.

1.  `Input` — reference the upstream output you want classified. The node needs at least one reference here before it can run.
2.  `Prompt` — describe how to classify the input.
3.  `Classifications` — give each category a `Name`, an `ID`, and an optional `Description` of when the input belongs in it. A new node starts with `Yes` and `No`, and `Add classification` adds more.

New Classify nodes use an 85% minimum probability.

The node returns:

-   `categoryId` and `category` — the ID and name of the category it picked.
-   `probability` — how likely that category is, from 0 to 1.
-   `confidence` — the model's overall confidence, from 0 to 1.
-   `probabilities` — every category with its own probability.
-   `usedUncertain` — true when the top category falls below the minimum probability, or when the input couldn't be classified at all.
-   `refused` — true when the input couldn't be classified, in which case the category fields come back empty.

To branch on the result, add a `Conditional` after the node and compare `categoryId` to a category's ID. Check `usedUncertain` too, since a low-probability result still carries the top category's ID. Category IDs can't be edited once the node is saved, so renaming a category never breaks a rule that compares against it.

Classify has usage limits. Each record Classify processes counts as one run, and runs in workflows and tables share one allowance per workspace. If Clay retries the step after an error, it still counts once.

-   Paid workspaces: 500,000 runs in total during the alpha, with no daily limit.
-   Free and trial workspaces: 100 runs in total. Upgrading to a paid plan raises the limit, and runs you've already used still count toward the total.

When a workspace reaches a limit, the step fails and the run's details show `Plan limit reached`, with a message naming which limit was hit. Runs that failed this way don't retry on their own once the limit is raised, so re-run them.

### `Code`

Runs a Python `handler(context)` function for deterministic work:

-   Reshaping data and computing a score.
-   Building a prompt string, or filling a fallback so a downstream prompt variable is never empty.
-   Unpacking a Claygent's structured output into typed fields.
-   Formatting a message.
-   Iterating over data inside one record.
-   Joining and matching records you loaded in earlier steps — the closest thing to a table formula.

`Code` steps are free to run. They're included on every paid plan; the free plan is the exception, where rules-based conditionals are available but `Code` steps and the `Code` and `AI` conditional modes are not.

Code steps run under a fixed set of limits, which is what makes them suited to logic on data the step already holds rather than to fetching anything new:

-   **The Python standard library, and nothing beyond it.** Third-party packages aren't available, and importing one stops the step.
-   **No network access.** Anything that has to reach an external service belongs in an `Enrichment` step, which is built for it.
-   **One second of run time.** A step that runs longer is stopped, so skip `time.sleep()` and reach for a `Delay` node when a branch genuinely needs to wait.

Parts of the standard library are unavailable too — anything that needs networking, processes, threads, files, or time zone data. `logging` and `pathlib` are the two people reach for most often; use `print()` in place of `logging`, and a fixed UTC offset in place of `zoneinfo`.

`context` holds the step's inputs, and only the fields listed under `Inputs` reach it — to use another node's output, add it as an input first. Read one with `context.get_input('field_name')`, passing `default=` or `type=` to mark it optional or typed. `context` is a dict, so `context.get('field_name', default)` and `context['field_name']` work too.

Return a dictionary with string keys, like `{'score': 42}`, and that dictionary becomes the step's output for the nodes downstream. Imports and constants outside `handler` are fine, and anything you `print()` is captured in the run's logs — the quickest way to see what the step actually received.

**If a Code step reports `No module named 'urllib'`**, remove the import. If the upstream data already includes a path, map that field into **Inputs**. For a known, absolute HTTP or HTTPS URL, you can extract just the path using string operations:

```python
def handler(context):
    url = str(context.get_input("url") or "").strip()
    scheme, _, rest = url.partition("://")
    if scheme.lower() not in ("http", "https") or not rest:
        return {"url_path": None}

    host_and_path = rest.split("?", 1)[0].split("#", 1)[0]
    host, slash, path = host_and_path.partition("/")
    return {"url_path": slash + path if host else None}
```

This example leaves the path's trailing slash intact and drops the query and fragment. It assumes a well-formed absolute URL.

### `Function`

Calls a Clay function — a reusable block of logic shared across tables and workflows. The function has to exist before you can add it, and it charges the actions inside it. Use it to keep standard enrichment or qualification logic in one place rather than rebuilding it in each workflow. See [Functions](https://university.clay.com/docs/functions) and [Managed functions](https://university.clay.com/docs/managed-functions).

### Workflow functions

A workflow function is a function built in Clay Workflows — a workflow graph that other workflows can call as a step. Build the logic once, then reuse it across as many workflows as need it. Workflow functions are separate from table functions, which are built in a table: in the step picker, a workflow function is labeled `Workflow function`, and on the Functions homepage you can filter by `Tables` or `Workflows`. Workflow functions are in beta and aren't enabled in every workspace yet — if you don't see them, contact support.

**Creating a workflow function.** You can create one in either of these ways:

-   From the Functions homepage, open the create-from-scratch menu and choose `Workflow function`.
-   In an existing workflow, open the menu on a group of nodes and choose `Convert to function` to turn the group into a workflow function.

A workflow function has defined inputs and outputs, so each workflow that calls it maps values into its inputs and uses its outputs downstream.

**Calling a workflow function.** Add it to a workflow from the step picker, where it appears with the `Workflow function` label, then map each of its inputs to a static value or an upstream field. Only published workflow functions appear in the step picker, and a workflow can't add itself as a step. An ordinary workflow can't be called this way — only a workflow created as a workflow function.

**Choosing which version a workflow calls.** Each workflow function step has a `Function version` setting:

-   `Latest` (the default) always calls the most recently published version of the function, shown as `Latest (currently Version X)`. When the function's owner publishes a new version, every workflow set to `Latest` picks it up.
-   A specific published version (for example `V2`) pins the step to that version, so later changes to the function don't affect this workflow until you change the setting.

**Seeing what happened inside a workflow function.** When you open a run of the calling workflow, the workflow function step shows the function's own steps as a nested trace inline, and you can click through to a specific step inside the function to read its inputs and outputs.

**Credits for workflow functions.** Everything the workflow function spends while it runs — data credits and actions — is attributed to the step in the calling workflow that called it.

**List mode isn't available for workflow functions yet.** A workflow function step can't run in list mode (once for each item in a list). Call it for one record at a time.

### `Write to Audiences`

Writes what the run produced back to the contact or account in Audiences. Results land on the record rather than in the run, so anything you write back is immediately filterable in every other segment. Writing back is free.

If the mapping has a `Write rule` column, choose a rule for each field. See [How to clear an Audience field](audiences.md#how-do-i-clear-blank-out-a-field-on-audience-records-like-the-professional-network-url) for the rules and how to tell whether your step supports clearing.

**Copying field mappings to another `Write to Audiences` step.** You can copy a `Write to Audiences` step's field mappings into another `Write to Audiences` step, in the same workflow or a different one, instead of mapping each field again:

1.  In the step you want to copy from, open the field mapping editor, click the caret button next to the auto-map button, and choose `Copy mappings`. Clay copies the mappings to your clipboard as JSON.
2.  In the step you want to paste into, open the field mapping editor, click the same caret button, and choose `Paste mappings`.
3.  Paste the JSON into the `Paste mappings JSON` box and click `Add mappings`.
4.  Review the mappings and click `Save` to keep them.

`Paste mappings` in a `Write to Audiences` step is available only while no fields in the step are mapped yet, so remove any mappings already in the step before you paste. Clay skips a pasted mapping when its Audiences field doesn't exist in your workspace, or when its source can't be matched in the step: Clay looks for exactly one earlier step that runs the same action and has the same field. After you paste, Clay shows how many field mappings were pasted and how many were skipped. Click `Undo` in that message to put the mappings back the way they were before the paste.

### `Add person to sequence`

The `Add person to sequence` node sends a person from a workflow to a Clay sequence. It saves the person to Audiences and builds the segment the sequence enrolls from, so you don't need a separate `Write to Audiences` step before it. You can create and edit the sequence from the node itself. The node requires both Sequencer and Audiences on your plan. Setup steps and inputs are in [Get leads ready to sequence](https://university.clay.com/docs/get-leads-ready-to-sequence).

### `Delay`

A `Delay` node pauses the branch it sits on before the next node runs. Use it when a downstream step needs time that isn't its own — letting an export land before you read the result back, or spacing out writes to an external system that rate-limits you.

To add one, open the node palette and choose `Delay`, then pick how it waits:

-   `Wait for` — set a `Duration` and a `Unit` in seconds, minutes, hours, or days. Type a number, or use a value from an earlier node so each record can wait a different amount.
-   `Wait until` — continue at the next matching time, like a day of the month, a day of the week, or the first Monday of the month, at a time you set.

The longest single delay is 45 days, and the delay applies every time the branch runs.

#### Check an external job's status after a delay

If **Delay** is available in your workflow’s node palette, place it between two **HTTP API** enrichment steps. Use the first step to submit the job. Configure the second step to call the provider’s status endpoint with the job ID returned by the first step. This checks the status once. Use the provider’s response to decide how to handle a job that is still pending.

### `Merge`

Combines values from several upstream steps into one set of outputs, which is useful where split branches come back together. Each output lists the steps it can read from in order and takes the first value that isn't empty.

### Where the deterministic and agentic parts sit

The graph itself is deterministic: the edges are fixed and every run follows the same connections. The judgment happens inside `Claygent` steps, `Classify` steps (Classify is in alpha), and `AI` conditionals. That split is the main design lever you have. Keep a step in `Enrichment`, `Code`, or a `Rules` conditional when you want it predictable and repeatable, and move it into a Claygent when you want it to adapt.

A common division of labor is to let a Claygent derive the judgment — scoring weights, say — from a sample, then have a `Code` step apply it across the full set, so you get reasoning where it helps and repeatable math at scale.

## Connecting nodes

Two separate things move data through a workflow, and mixing them up is the most common reason a step comes back empty.

**Edges draw the flow.** One node's output can feed several downstream nodes, so you can branch three or more ways from a single step, and split paths can converge back onto a shared one. The trigger connects to exactly one node, so your first branch happens at the step after it.

**References say where a value is read from.** You don't add an edge to pull a value from a node several steps back — you reference that node and field by name. The source only has to sit upstream on the path that leads to this step. If it sits on a different branch, its output won't exist when this step runs, and Clay flags it as not upstream.

**Filling a Claygent's prompt.** A prompt contains `{{placeholders}}`, and each one is filled one of two ways.

-   **Letting the Claygent fill it** — the step immediately before writes the value in as it hands off. Good for free-form text, but the value is model-decided, so it can vary, and it only reaches back one step.
-   **Pinning it** — the placeholder points at an exact node and field, so the value is copied verbatim and can come from anywhere upstream.

Pin numbers, IDs, booleans, and anything else that has to be exact: if a scoring step five nodes back produced `score = 87`, pinning `{{score}}` to that node's `$.score` is what guarantees this step sees 87.

**Mapping a tool step's parameters.** `Enrichment` and `Function` steps have no prompt, so instead of placeholders you map each of the action's parameters. Each one is either a static value you type — object type = "Contact" — or a reference to an upstream field, like email = the trigger's `Email`.

**Reference syntax.** A reference is a path into the source step's output:

-   `$.field` for a top-level field, `$.nested.field` for a nested one, and `$.records[0].Id` to index into an array.
-   Grouped action parameters use a pipe: `fields|domain`.
-   Enrichment action fields are under `$.result`, for example `$.result.name`. Older runs may show the same data under `$.toolResult.result`. Inspect the upstream run's output before entering a path by hand.

**If an input warns you to use `$.result`**, open the mapping for that input, type `/`, expand the upstream enrichment, and choose the specific output field. For example, choosing **Job Openings** maps the list at `$.result["Job Openings"]`. For a Code step, read the value using the name you assigned under **Inputs**, such as `context.get_input("jobs")` for an input named `jobs`.

**Running a step once per item.** In an enrichment, waterfall, Claygent, or code step, open `Run settings` and set `Run on` to `Each item, one at a time`. Choose a `List` and map the step's inputs from `Current item`. Choose `Everything, all at once` to run the step once. Clear `Keep going, even if some items fail` to fail the run when only some items fail.

## Testing and observability

You can see exactly how a workflow reached any result — visually trace the path an individual account or contact took, see which conditions applied at each branch, and read an agent's reasoning where the call wasn't deterministic. That's what turns an unexpected result into something you can reverse-engineer and fix rather than guess at.

The workflow editor has three views: `Graph`, `Results`, and `Runs`.

**Testing as you build.** To try the draft on sample records, open the **Test data** panel, then use **Add** to select records for the trigger. You can keep up to 50 test records per trigger. Run the selected records from the test panel and inspect the results there.

To try one step on its own, find a record in the workflow's results table, hover that step's cell, click its play button and choose `Run only this node`. `Run from here` in the same menu continues through the rest of the graph. You can also test a step from its sidebar while you configure it.

Use a single step to prove out its config, and a manual trigger to prove out a whole path. Runs started from a step carry a `Partial` badge in the list so they're easy to tell apart.

**Data observability.** Every run is recorded, and the record is fixed once written: it keeps the version it ran against, each step's inputs and outputs, timings, and any error. `Results` lays runs out as a grid so you can compare outputs across many at once — hovering a row previews that run's path on the graph, and clicking pins its trace so you can step through it. `Runs` lists the full history chronologically.

Narrow the list by time (`All`, `1d`, `1w`, `1m`), or by `Status`, `Versions`, and `Triggers`. A run reads as `Pending`, `Running`, `Waiting`, `Paused`, `Done`, or `Failed`.

Open one to see its `Inputs` and `Outputs`, its step-by-step trace with per-step duration and credit usage, and the routing decision behind an `AI` conditional. From the list you can re-run a run with the same inputs, or pause and resume one that's still going. A new run can take around 30 seconds to appear, so give it a moment before assuming a trigger didn't fire.

Select several runs to act on them together with `Pause`, `Resume`, `Stop`, or `Re-run`. For selected runs, `Stop` cancels runs that are pending, running, or waiting, and leaves paused runs paused. Clay asks you to confirm because cancellation is permanent.

**Alerts.** In Enterprise workspaces where workflow alerts are enabled, `Alerts` in the `Runs` view tells you when a workflow needs attention, like when too many runs fail or no runs arrive during a timeframe, and can send to Slack or email. A workflow is watched only while it has a live automatic trigger.

For scripted monitoring, use `clay workflows runs list <workflowId> --status failed` to list failed runs. See [Clay API & CLI](clay-api-cli.md) for setup.

**Inspecting a waterfall result.** In the runs table, open a waterfall result cell to see the **Inputs** and **Outputs** tabs. In **Outputs**, review each provider’s result or error and its credit usage. Choose **View run trace** to inspect the waterfall step in the full run.

**Reading how a decision was made.** Opening a run lights up the path it actually took on the graph, so you can see which branch each record went down and which steps never fired.

Each conditional shows its own evidence: `Matched rule` for a `Rules` branch, `Script output` for `Code`, and `Reasoning` for `AI`, where the model writes out why it routed the record the way it did. A `Claygent` step surfaces its reasoning the same way, alongside a summary of the tools it called.

That's what you work backwards from when a record ends up somewhere you didn't expect — the decision itself, not just its outcome.

### Debug and monitor workflows

## Version history and publishing

Clay autosaves the whole graph — nodes, edges, prompts, code, and tools — as you work. Autosaved versions are locked once saved, and each run is pinned to the version it started on, so editing a workflow never changes a run already in flight.

What reaches your live triggers is a version you publish.

1.  Build and test freely. While a published workflow has unpublished changes, the badge next to the version selector reads `Edit` rather than `Live`, and a trigger you haven't published sits in `Draft` and won't fire.
2.  When it's ready, click `Publish` and give the version a `Version name`, such as `V4`. Optionally, use the `Notes` field under `Version name` to record why you made the changes and what reviewers should know; notes are saved with the published version and can be up to 2,000 characters. To publish on its own, leave `Run workflow after publishing` unchecked if shown, then confirm with `Publish`. Publishing moves triggers to the new version. Draft triggers go live and paused triggers stay paused. If you publish from the [Clay CLI](https://university.clay.com/docs/clay-api-cli) with `clay workflows publish`, pass `--notes "<notes>"` to add the same notes.
3.  To also run the workflow when publishing, select `Run workflow after publishing` and click `Next`. On `Run after publishing`, configure the run. For a segment, choose which members to run and review the record count and any available credit estimate. Confirm with `Publish and run`. If the workflow has reached its run limit, you can still publish on its own.

If the toolbar shows **Open guide**, open it and go to **Review & run** → **Run** → **Publish and run**. This opens the publish dialog, where you can choose whether to run existing records. For the Audience enrichment guide, see [Reviewing and running](enrichment-in-workflows.md#reviewing-and-running).

The `Versions` dropdown in the topbar lists published versions by name or number alongside when each went live. For the full picture, open workflow settings and click `History` to see `Workflow history`, which shows published versions with their autosaves underneath.

From any version there you can:

-   `Restore this version` to roll back.
-   `Create new workflow` to spin it off rather than replace what you have.
-   `Copy version ID`.

Restoring rewrites your working copy, so it moves the workflow back into `Edit` until you publish again.

### Pausing a trigger

On the trigger's card, click `Pause`. The card changes from `Live` to `Paused`, and the workflow stays published. A paused trigger stops starting runs, and runs it already started that are still in progress pause too. Other triggers keep running.

When you click `Resume`, new runs use the latest published version. Select `Also resume all paused runs from this trigger` to continue the runs it previously paused.

A scheduled segment trigger that runs in batches shows `Completed` when it has processed all members. Click `Restart` on its card to process the segment again.

## Credits and performance

Workflows bills on the same two meters as the rest of Clay. If a node consumes an action or credits, those will be billed per record per node. There's no difference in cost to run the same work through a workflow or a table.

Actions add up across steps and runs. For example, ten Snowflake `Update row` steps that each execute once for every record use ten Actions per record. If the steps update the same rows, mapping all ten fields in one update uses one Action per record. A scheduled run that picks up the same record again is charged for each billable action it executes again. Check the step in the run trace or the `Actions used` column in `Settings` → `Usage` → `Workflows`. [Credit budgets](https://university.clay.com/docs/credit-budgets) cap Data Credits only.

Most cost sits in the enrichment and Claygent steps, and a few habits keep it in proportion:

-   Do transforms, routing, and formatting in `Code` steps rather than asking a model to do them.
-   Reuse a value you already fetched upstream instead of calling the same enrichment twice.
-   Map an action's parameters yourself so the step doesn't need a model call to fill them in.
-   Leave a Claygent on `Auto` so simple tasks run on cheaper models and the strongest ones are saved for complex reasoning.
-   Prune as you go. Graphs collect steps over time, and unreachable ones still add clutter and cost.

### How workflow run limits work

Workflows is available on every plan.

-   **Free and Trial:** Up to **100 total runs per workflow**. Successful and in-progress runs subject to the limit use the allowance. Failed and canceled runs release that capacity. Deleting runs or publishing a new version keeps the count. Duplicating a workflow creates a separate workflow with its own allowance.
-   **Legacy Starter, Explorer, and Pro:** An allowance of **15,000 all-time runs per workspace**, counted across all workflows. Failed and canceled runs count toward this allowance.

The [trigger](#triggers) determines how many runs are requested. For example, a scheduled pass over a segment of 500 records requests 500 runs. On the Free plan, run history shows activity from the last 30 days. The 100-run allowance still counts eligible older runs.

### Capping a workflow's spend

On Enterprise plans, a workspace admin can set a `Credit limit` in workflow settings to cap Data Credit spend across the workflow's runs. Use the `Credit limits` filter on the Workflows homepage to find workflows that have a limit. See [How do I cap what a workflow can spend?](https://university.clay.com/docs/workflow-faqs#how-do-i-cap-what-a-workflow-can-spend) for details on how the limit works.

If your workspace uses [credit budgets](https://university.clay.com/docs/credit-budgets) (available on Enterprise plans), you can also put workflows on a budget: select them on the workflows homepage and choose `Assign budget`, and their runs draw credits from that budget.

### Speed

Most runs finish in seconds to a couple of minutes, and because runs go in parallel, throughput comes from concurrency rather than from any single run being fast. Within one run, branching independent lookups from the start instead of chaining them shortens data-heavy runs noticeably. A single heavy Claygent — a research-and-compile step, say — can take several minutes and use tens of data credits on its own; that's a step doing more work, not a problem.

Large batches with Claygent or Account Agent steps can take longer because their AI requests queue and model providers limit how quickly requests can run. For a Claygent step using Claude, you can select your own Anthropic account in the step's [account settings](claygent-builder.md#how-much-does-it-cost-to-run-a-claygent-in-production). The step then uses that account's rate limits. Compare those limits before switching, since [Clay's managed account](ai-pricing.md#using-your-own-api-keys) often has more capacity.

### Scale

A workflow can contain any number of steps. Before processing an entire Audiences segment, check your [plan's workflow run limit](#how-workflow-run-limits-work).

A single step also isn't the place to load a very large result set — each node handles up to 5MB of data per record, so a warehouse query returning a hundred thousand rows into one node will hit that ceiling. Land the data in [Audiences](https://university.clay.com/docs/audiences) and read it off the record instead — that's the pattern to reach for, since the result stays reusable in every other segment and workflow rather than trapped in one run. If you do need it inside the step, page through with limit and offset.

### Fast-changing segments

A segment that changes rapidly is the one case worth planning around: a bulk import that changes segment membership for thousands of records can fire thousands of runs at once, which spends credits quickly and can hit a provider's rate limits. For a high-volume segment, a `Segment` trigger set to `Scheduled` gives you the same coverage at a pace you control.

Have questions about Workflows? See [Workflows FAQs](https://university.clay.com/docs/workflow-faqs).
