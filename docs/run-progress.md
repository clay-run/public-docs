---
title: Run progress
description: Clay provides multiple ways to track and monitor run progress
  across your tables and workflows, including how to use the built-in Errored
  rows view to filter to failed rows, what happens when a workflow node fails
  (including why action nodes fail with timeout errors, and how the Run settings failure checkbox works for nodes that run on each item), bulk re-run many workflow runs at once
  from the runs dashboard, set a row limit to control which rows are processed,
  manually trigger unrun enrichment cells, run enrichments on a specific subset
  of rows, troubleshoot cells stuck in Queued status, cancel a queued write-back
  action column, recover action column cells stuck in Queued status when the
  Stop button is grayed out, diagnose enrichments that aren't triggering
  automatically, resolve persistent error messages by clearing the browser
  cache, and troubleshoot slow cell loading when using multiple tables in a
  workbook.
last_synced: 2026-04-26T01:40:34.620Z
---

# Run progress

Clay provides multiple ways to track and monitor run progress across your tables.

Clay provides multiple ways to track and monitor **run progress** across your tables. These tools help you confirm that columns are executing correctly, data remains current, and issues are quickly identified.

## Column progress bar

The progress bar gives you a snapshot of a column's current state. It shows:

-   Whether the column is actively running
-   The percentage of all rows in the table that have run (including rows not currently visible)
-   A breakdown of rows by status:
    -   🟢 **`Successful`** — The cell completed successfully.
        -   _Note: "Run condition not met" is also treated as a successful run_
    -   ⚪ **`Running`** — The cell is in progress or queued.
    -   🔴 **`Failed`** — The cell ran but encountered an error, such as:
        -   Missing required inputs
        -   Format/type errors
        -   Cell size limit exceeded
        -   Run timeout
        -   Other unexpected issues

Hovering over the progress bar displays a detailed status breakdown. This includes _all_ rows in the table, even if filters or row limits are applied.

**Formula & Derived Columns** — These calculate instantly. They don't display "Running" status or partial completion percentages. Instead, they appear with a ✅ once ready.

**Waterfall Columns** — The progress bar shows the overall percentage of all waterfall cells that have run.

For Sources and Signals, the status displayed depends on the update state:

-   **`Updating…`** — Actively refreshing
-   **`Waiting for events…`** — Monitoring for new events (applies to Signals + Webhooks only)
-   **`Up to date`** — Fully refreshed with the latest data

## **Run indicators**

Several icons can appear on the right side of the cell to indicate specific column statuses:

-   ⏯️ **icon:** The user has turned auto-update off for this column.
-   **Green timer icon:** This column runs automatically on a periodic schedule.
    -   Hover over the icon to see the frequency ("daily", etc.).
-   **⌨️ icon**: Basic column types with no formulas or input tokens are distinguished by this "manual entry" icon.

## **Table-level progress**

![](https://cdn.prod.website-files.com/687e604972375496b891fe58/691e65a876bd32a9f8e8f845_68ba32156edf36d6435cbe6b_Run%2520Progress%2520UI%2520Feedback%2520\(1\).png)

The table-level progress bar, shown at the bottom right of a table, provides a summary view of the entire table's run status. It displays:

-   The percentage of **all enrichment cells** in the table that have run.
    -   _Note: Includes non-visible rows, but not non-visible columns._
-   The percentage of rows by status (same definitions as at the column level).
-   Whether any column in the table is currently running.
-   **Run summary panel** — Hovering over the panel reveals:
    -   A detailed breakdown of status percentages.
    -   Table-level auto-run and scheduled run settings.
    -   A toggle to enable/disable column-level run status data.

## Filtering to errored rows

Every Clay table includes a built-in **Errored rows** view that instantly filters the table to show only rows where at least one enrichment cell failed. Use this view to quickly identify and investigate failed runs without manually setting up a filter.

To open the Errored rows view:

1.  Click the view selector dropdown at the top of the table toolbar (it shows the name of your current view, for example **Default view**).
2.  Select **Errored rows**.

The table immediately updates to display only rows with at least one 🔴 Failed cell. Click any red cell to open the **Cell Details** panel and read the specific error message for that row.

To re-run only the errored rows, select them (click a row number, then **Shift+click** to extend the selection) and right-click → **Run [N] rows**. Alternatively, right-click any enrichment column header and choose **Run column** → **Run [N] empty or out-of-date rows** to re-run just that column for all currently visible errored rows.

To return to the full table, click the view selector again and choose **Default view** or **All rows**.

**For automated error monitoring:** Enterprise workspaces can use [table alerts](table-alerts.md) to receive notifications when a column's failure rate exceeds a configured threshold — so you're alerted to errors without checking the table manually.

## What happens when a workflow node fails

In Clay Workflows, when a node returns an error, the node is marked **Failed** and the whole run ends with **Failed** status. One example is an Apollo enrichment node failing because its connection needs to be re-authenticated. Nodes after the failed node don't run, and any other branches of the same run that haven't finished are stopped too.

### Can a workflow continue or fall back to another provider when a node errors?

Workflows don't support continuing past an errored node or routing to a backup node when a node errors. A **Conditional** node placed after the failed node never runs, because the run has already ended. This means you can't use a Conditional to build "if Apollo errors, try another provider" logic.

A **Conditional** node can route on a node that succeeds but finds nothing. When a provider runs successfully but returns no data (for example, Apollo finds no phone number for the person), the node completes normally. A downstream **Conditional** can then check for the empty result and send the run to a fallback provider.

To recover runs that ended because a node failed, fix the underlying issue (for example, re-authenticate the connection), then use **Bulk re-run** (below) to restart the failed runs at their failed step.

### Why do workflow nodes fail with timeout errors?

In Clay Workflows, an action node that calls an outside provider — for example, adding a lead to an Instantly campaign, finding a personal email, or looking up a phone number — times out if the provider doesn't respond within **100 seconds**. 100 seconds is the default limit for action nodes; some actions have longer limits. A timed-out node shows an error such as `Tool execution failed with status: ERROR_TIMEOUT`.

Audiences write steps have a longer limit. `Create or update Audiences record` (also called `Upsert Audiences Record`) and `Update Audiences Record` steps wait up to **12 hours** for Audiences to finish a queued write before they time out. Audiences writes can wait in a queue behind large imports, so one of these steps can stay running for several hours and still succeed.

A timed-out node is marked **Failed** like any other node error, so the run ends at that node and the nodes after it don't run. A timeout means the provider took longer than 100 seconds to answer that node's request, so changing how the node is batched doesn't change the timeout limit. Workflows don't have a setting to skip a node that times out and continue the run.

To recover runs that failed with a timeout:

-   **From the UI:** use **Bulk re-run** (below) to restart the failed runs at their failed step. Steps that already completed successfully are not re-run, so no credits are spent repeating them.
-   **On a schedule:** use the Clay CLI to find failed runs and re-run them automatically — see **Retrying failed workflow runs via the CLI** (below).

### Continuing past failed items when a node runs on each item

Repeating a node and its failure setting are available to all Workflows customers. A workflow node's sidebar has a **Run settings** section that holds the node's **Run condition** and a **Run on** choice that controls whether the node repeats:

-   **Everything, all at once** — The node runs once and doesn't repeat.
-   **Each item, one at a time** — The node runs once for each item in the **List** you pick. When an upstream data source in the workflow searches people or companies, choosing this option preselects that search's records, labeled **People search results** or **Company search results** in the list picker, so the node runs once for each person or company the search returns.

The **Run settings** section opens automatically when the node repeats or already has a run condition. Tool-specific settings such as rate limit, static IP, and batches are in a separate **Advanced** section.

When a node runs on each item, the sidebar's credit estimate is shown per run of that unit: **/ person run** or **/ company run** when the list is a people or company search's results, and **/ list item run** for other lists. In **Run settings**, the **Keep going, even if some items fail** checkbox controls what happens when individual items error. The checkbox is checked by default:

-   **Checked** — The node completes, failed items are left out of its output, and the run keeps going.
-   **Unchecked** — The run is marked **Failed** after all items finish.

## Bulk re-run for Workflows

Bulk re-run lets you re-run many workflow runs at once, straight from the workflow runs dashboard. Available on all plans.

Filter or select the runs you care about, choose how to restart them, and kick them all off in a single action — without opening each run individually.

**To bulk re-run workflow runs:**

1.  Open the **Runs** dashboard for your workflow.
2.  Use the dashboard filters — for example, filter by **Failed** status or by time range — to scope to the runs you want to re-run, or select individual runs by checking them manually.
3.  A bulk actions bar appears at the top of the runs list when runs are selected. Click **Re-run from** in that bar to open the **Re-run options** dialog with a recommended starting point already chosen. To pick the starting point yourself, click the arrow next to **Re-run from** and choose **Trigger**, **Specific node**, or **Failed node** — the same dialog opens with that option selected. Nothing re-runs until you confirm in the dialog.
4.  In the **Re-run options** dialog, choose where each run restarts:
    -   **Failed node** — Each run restarts at its failed step. Steps that already completed successfully are not re-run, so no credits are spent repeating work that already succeeded.
    -   **Run from specific node** — Each run restarts from a workflow step you choose in the dialog. Useful when you want to resume from a particular point rather than only from the point of failure.
    -   **Run from trigger** — Each run restarts fresh from its original trigger. Runs that were created manually or via API (without a trigger) are excluded from this mode and will not be re-run.
5.  Review the **preview** before confirming. The preview shows exactly how many new runs will be created and an estimated credit cost, so you can verify the scope before committing any credits.
6.  Click **Re-run [N] runs** (for example, **Re-run 12 runs**) to start the bulk re-run.

**No duplicate work.** Bulk re-run deduplicates runs by record — if the same person or company appears in multiple selected runs, only one new run is created for them. The preview's run count already reflects this deduplication, so the number of runs created may be lower than the number you selected.

### Why some runs show Failed after re-running from a specific node

A re-run from **Specific node** uses outputs from earlier nodes in the selected run. If a required output is missing, Clay creates a **Failed** run with no executed steps or step charges. Open the failed run to see which node output is missing, then select an earlier run where that node completed.

### A workflow run hits the user’s monthly credit limit

If the run says the user who started it has hit their monthly credit limit, or the failed step shows `ERROR_WORKSPACE_SALES_REP_CREDIT_LIMIT_REACHED`, ask a workspace admin to check that user in **Orchestration → Agent users**. A personal limit can block a charged step even when the workflow’s budget still has credits. The workspace admin can raise the user’s limit before you retry the run.

Which cap applies depends on how the run was started and which resource or user funds it. When an MCP Function run is charged to the calling user, paid steps in nested Functions can count toward the same user limit. See [MCP credit controls](https://university.clay.com/docs/mcp-settings#setting-credit-limits).

### Retrying failed workflow runs via the CLI

If you want an agent or script to catch and re-trigger failed workflow runs on a schedule — for example, when records fail due to provider outages — the Clay CLI's `clay workflows runs` command group covers this without opening the UI. Available on all plans; requires the [Clay CLI Agent Plugin](https://github.com/clay-run/agent-plugins), signed in with `clay login` as a workspace Admin or Editor. API keys don't include the `cli:all` scope these commands need. For a cron job or server, see [CLI authentication and device sign-in](https://developers.clay.com/concepts/cli-basics#authentication).

**If a run needs approval:** In workspaces where CLI approvals are enabled, a workflow run command can return `approval_required` (HTTP `428`) with a request ID. Use `clay approvals get <requestId>` to review the request, then `clay approvals approve <requestId>` to start the run or `clay approvals deny <requestId>` to decline it. Where offered, a standing approval rule can cover future runs of that workflow.

**Typical agent-driven retry loop:**

1.  **Find failed runs** for your workflow:
    ```
    clay workflows runs list <workflowId> --status failed
    ```
    Returns run IDs, timestamps, and status for each failed run. Paginate large result sets with `--cursor` and `--limit`.

2.  **Inspect a specific failed run** to confirm the failure reason and see which step failed:
    ```
    clay workflows runs get <runId> --nodes
    ```
    Returns run status, per-node progress, and error messages. Add `--verbose` for full node inputs and outputs.

    For a waterfall node with public outputs, `waterfallResult` is available with or without `--nodes`. It shows the status (`accepted`, `exhausted`, or `continue`) and each attempt's provider, outcome, validation, and reason. When a provider returns the accepted result, look for `output` and `outputProvider`. You can inspect these details from the parent run.

3.  **Re-run the failed runs** from the node where they failed:
    ```
    clay workflows runs rerun <workflowId> <runIds...> --from failed
    ```
    `--from failed` is the default: each run restarts at the node it failed on, and runs that didn't fail are skipped. Use `--from node --node <nodeId>` to start every run at a node you choose, or `--from trigger` to recreate each run from its trigger (runs with no trigger are skipped). To re-run every failed run in one command, pipe the list into `rerun`:
    ```
    clay workflows runs list <workflowId> --status failed | jq -r '.data[].runId' | xargs clay workflows runs rerun <workflowId>
    ```
    Monitor the new runs with `clay workflows runs get <runId> --wait` or check the **Runs** dashboard in the UI.

Additional `clay workflows runs` subcommands: `steps <workflowId> <runId>` (list the execution steps of a run), `pause <workflowId> <runId>` (pause an active run), `resume <workflowId> <runId>` (resume a paused run).

If `runs get` or `runs steps` returns a `validation_error` with `details.code` set to `run_too_large`, Clay CLI 1.18.0 and later can fetch the run's steps in smaller pieces.

1.  List the steps without their input and output payloads. Step errors are still included.
    ```
    clay workflows runs steps <workflowId> <runId> --omit-payloads
    ```
2.  Fetch the payloads for the steps you need. Pass up to 50 comma-separated step IDs per request.
    ```
    clay workflows runs steps <workflowId> <runId> --step-ids <stepId1>,<stepId2>
    ```

**Clay does not automatically re-run failed workflow runs.** To build a recurring retry loop, schedule the `list --status failed` → `rerun --from failed` sequence to run a few times a day using a cron job or your agent's scheduler. The agent lists failed runs, identifies which ones failed due to transient provider errors (such as timeouts), and re-runs them from their failed node without manual intervention. For re-running many failed runs at once from the UI instead, use the **Bulk re-run** feature in the **Runs** dashboard described above.

## Stopping a run

**Clay runs enrichments on its servers — you do not need to keep your browser open.** Closing your browser tab or window does not stop an active run; the run continues in the background until it completes or you explicitly stop it.

To stop a running table, click the **Stop** button in the run summary panel at the bottom-right of the table.

**Important: clicking Stop does not immediately cancel enrichments that are already in progress.** When you click Stop, Clay cancels all queued cells that haven't been dispatched yet — but any enrichment calls already sent to an external data provider will run to completion and **will still consume credits**. You may see a short delay between clicking Stop and the table fully halting while these in-flight calls finish.

**If the Stop button appears greyed out with the tooltip "No runs are in progress for this table" while cells still show Running or Synthesizing status, this is expected during AI column runs.** The Stop button only becomes active when requests are actively in-flight (already dispatched to a data provider). During large Claygent or AI column runs, Clay dispatches rows in small concurrent batches through a rate limiter. Between batches, no requests are in-flight, so the button temporarily deactivates even though queued cells remain. The run will continue automatically — to stop it, wait for the Stop button to become active between batches and click it then.

To prevent unintended credit usage before it starts, turn off [auto-run](auto-run.md) before importing large batches of rows. This prevents enrichments from triggering automatically on new data.

## Manually running unrun cells

The progress tooltip shows **"X% left to run"** — this figure represents enrichment cells that have not yet completed, including cells currently in progress and cells that haven't started at all. If [auto-run](auto-run.md) is disabled, cells won't start automatically; you'll need to trigger them manually.

To manually run the remaining cells for a specific column:

1.  **Right-click** the enrichment column header.
2.  Select **Run column** → **Run [N] empty or out-of-date rows**.

    This triggers all cells in that column that are:
    -   **Empty** — never been run
    -   **Errored** — previously ran but encountered an error
    -   **Out-of-date** (also referred to as **stale**) — the cell ran before but is no longer current. In the UI, out-of-date cells show a clock icon with the tooltip "This cell is out of date." A cell becomes out of date when its inputs have changed since it last ran, or when auto-run is disabled and the cell hasn't been re-triggered. For a full explanation, see the **Understanding the out-of-date indicator** section in [Auto-run](auto-run.md).

    A current **No data** result counts as a completed run. To retry it, select the affected cells and choose **Run [N] cells**. This can use credits again.

3.  Repeat for each enrichment column you want to run.

> **Note:** There is no single button to run all columns at once — this option must be used column by column.

**Alternative — enable auto-run:** Turn on `Auto-run` in your [run settings](auto-run.md) and choose `Update cells` to immediately queue any out-of-date cells.

## Running enrichments on specific rows

To run enrichment or waterfall columns on a targeted subset of rows — for example, to test a configuration on a small sample or re-run rows that returned unexpected results:

1.  **Select the rows** you want to run: click a row number to select it, then drag or **Shift+click** to extend the selection across a range.
2.  **Right-click** anywhere on the selected rows and choose **Run [N] rows**.

This triggers all enrichment and waterfall columns on those rows only, leaving other rows unaffected.

**To run a single column on specific rows only**, select the cells in that column for your target rows, then right-click → **Run [N] cells**. Use **Run [N] cells** (not **Run [N] rows**) when you want to re-run cells that already have results — **Run [N] rows** skips cells that already ran successfully with unchanged inputs.

**If an enrichment column shows a clock icon after "Run [N] rows" and doesn't complete**, this typically occurs on tables with auto-run turned off (shown as **Manual** in the top navigation bar). When Clay runs a row, it dispatches upstream columns first. While upstream columns are in progress, Clay marks any downstream columns that depend on them as out-of-date. On manual tables, those downstream columns are not automatically re-triggered after the upstream run finishes — leaving a clock icon that doesn't resolve on its own. On tables with auto-run enabled, downstream cells can re-run automatically after upstream columns complete.

**To run enrichments on specific rows when a column has upstream dependencies, use the filter + run column approach instead:**

1.  Click **Filter** in the table toolbar and add conditions that match only the rows you want — for example, filter by name, company, or any field that identifies your target rows.
2.  Right-click the enrichment column header and choose **Run column** → **Run [N] empty or out-of-date rows**.

Running the column directly rather than the rows bypasses the dependency timing issue — the column run executes as a manual trigger and processes all visible rows in the current filtered view, regardless of the table's auto-run setting.

Remove the filter when the run finishes to return to the full table view.

To refresh only out-of-date cells in a column, use **Filter** to select that enrichment column and the **is stale** condition. Then use **Run column → Run [N] empty or out-of-date rows** in the filtered view. Marking a cell out of date does not itself consume credits. A subsequent enrichment run can consume credits. See [Understanding the out-of-date indicator](auto-run.md#understanding-the-out-of-date-indicator).

### Why did Run column run every row when I only highlighted a few?

The run options on an enrichment column's header don't use the rows or cells you've highlighted. Column header runs cover every row in the current view: all rows in the table, unless you've applied a filter or [row limit](#setting-a-row-limit). For example, say you highlight rows 1–50 and then choose **Run [N] empty or out-of-date rows** from the column header. Clay runs that column on every empty, errored, or out-of-date row in the view, not just the 50 you highlighted, and uses credits for each one. If your workspace runs out of credits partway through, the remaining cells show **Not enough Clay credits 😢**.

The column header has the following run options:

-   **Run first [N] rows** (play button on the column header): runs the first 10 rows in the view, or every row if the view has fewer than 10.
-   **Choose number of rows to run** (column header menu → **Run column**): opens a dialog where you enter how many rows to run and, optionally, a **Starting from row**. These rows are force-run, so rows that already have results run again and use credits again.
-   **Run [N] empty or out-of-date rows** (column header menu → **Run column**): runs every empty, errored, or out-of-date row in the view.
-   **Force run all [N] rows** (column header menu → **Run column**): re-runs every row in the view, including rows that already have results.

To run a column only on the rows you've highlighted:

1.  Select the cells in that column for the rows you want.
2.  Right-click and choose **Run [N] cells**. Only the selected cells run. **Run [N] cells** is a force run: selected cells that already have results run again and use credits again.

If you select whole rows instead (by clicking row numbers), the right-click option is **Run [N] rows**. It runs every enrichment column on those rows only. **Run [N] rows** skips cells that already ran successfully with unchanged inputs, so those cells aren't charged again.

## Setting a row limit

If you want to process only a portion of your table — for example, to find emails for the first 1,000 rows before committing credits to a full run — use the **Row limit** and **Starting row** settings in the toolbar.

Click the **rows** button in the table toolbar (it shows the count of currently visible rows out of the total, for example **6,236/6,236 rows**). A popover opens with two fields:

-   **Starting row** — The row to start from. Leave blank to begin at row 1. Enter a number to skip ahead — for example, enter `1001` to start processing from row 1,001 onward.
-   **Row limit** — The maximum number of rows to include. Enter `1000` to show up to 1,000 rows in the current view. Leave blank (or click **Show all rows**) to remove the limit.

Click **Save changes** to apply. The toolbar updates to show the new visible count (for example, **1,000/6,236 rows**), and manual runs from a column header use the rows in that view. See [Auto-run](auto-run.md#table-level-auto-run-master-control) for how automatically triggered runs are scoped, and [Table row limits](plans-and-billing.md#table-row-limits) for how many rows the table can hold.

To remove the limit and return to the full table, click **Show all rows** in the same popover.

> **Note:** The column and table-level progress bars always count _all_ rows in the table — including rows outside your current row limit. The limit controls which rows are visible and eligible to run, but the progress percentages reflect the full table.

The live view of a table-backed function has its own [limit on retained completed rows](functions.md#is-there-a-row-limit-for-functions).

## Troubleshooting cells stuck in Queued status

There is no limit on how many rows you can trigger to run at once. You can queue an entire table of any size — Clay dynamically queues all rows and processes them concurrently without requiring you to batch or stagger your triggers. Very large runs take time to complete because rows queue rather than all fire at the same instant, but Clay manages this automatically. When individual enrichments use third-party APIs with their own rate limits, Clay handles those constraints through queuing as well.

Cells show a **Queued** status when they are waiting to be processed. This is normal when running large tables — Clay processes many rows concurrently, but rows still queue when the system is handling prior requests or when an external API is rate-limiting responses. In most cases the queue resolves automatically.

**If enrichments across multiple tables or workbooks appear stuck at the same time**, check **[status.clay.com](https://status.clay.com/)** before troubleshooting individual tables — simultaneous stalling across tables is often caused by a platform-wide incident. If an incident is active, the Clay team is already working on a fix and no further action is needed on your end.

**If you need enrichment results before the incident resolves**, you can add a column using a different provider for the same enrichment type. For example, if an **Enrich Person** column is stuck, click **Tools** in the top-right corner of your table, search `Enrich person`, and select a different provider from the results — Clay connects to many providers offering the same enrichment type, including Apollo, Datagma, and others. To avoid duplicate enrichment on rows that already have a result from your primary column, open the new column's **Run settings**, expand **Add run condition**, and set the condition so it only runs when your original enrichment column is empty (for example, `[Original Enrich Column] is empty`). The alternative provider then runs only on rows the primary hasn't yet returned a result for. See [Waterfalls](building-a-data-waterfall.md) for more on chaining providers with run conditions.

If cells remain Queued for an extended period, common causes include:

-   **High concurrency in progress** — Clay runs many rows at once; if a large number are queued simultaneously, later rows wait while earlier ones complete. The queue will clear on its own.
-   **External API rate limits** — Integrations such as OpenAI or HubSpot enforce per-minute request limits. For Clay's managed integrations (where Clay provides the API key), Clay handles this automatically and the queue resumes once the rate-limit window resets. If you are using your own API key, Clay may send requests faster than your account's tier allows — rows that exhaust the retry window return a **"Rate limit wait time exceeded"** error. To prevent this on enrichment columns that support it (such as HTTP API), configure the **Custom rate limit** setting on the column to match your provider's tier; see [Enrichments](enrichments.md) for details. For AI enrichments using a personal API key, see [AI tokens](ai-tokens.md).
-   **API quota exhausted** — If you've hit a daily or hourly quota ceiling (e.g., a Marketo daily API limit, OpenAI, Google), rows are blocked from processing until the quota resets or is increased in the provider's dashboard. For **write-back action columns** — columns that push data to an external system such as a CRM or marketing platform — do not trigger a second run while the existing queue is active. The queued rows will process automatically once the quota resets; running the column again before that point creates duplicate queue entries, which causes the same rows to be written to the external system twice.
-   **Auto-run settings** — If auto-run is enabled and triggering repeated re-runs, rows may accumulate in the queue unexpectedly. See [Auto-run](auto-run.md) for how to adjust auto-run and scheduled run behavior.
-   **Column edited or stopped mid-run** — If a column's settings were changed while a run was in progress, or if a run was stopped partway through, some rows may remain stuck in Queued status and not resume on their own.

> **Note on CPJ source previews:** When previewing a CPJ source column (Companies, People, or Jobs search) in the Sculptor column builder, previews are capped at **50 per hour** on trial and free plans, and **5,000 per hour** on paid plans. This cap applies only to interactive previews in the column builder — it does not apply to "Run column" or right-click → "Run [N] rows" on table rows.

**To unblock a stuck queue:**

1.  **Wait a few minutes** — Active processing usually clears the backlog without intervention.
2.  **Hard refresh the page** — Press `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac) to reload and clear any stale browser state.
3.  **Force-run the column** — Right-click the column header and select **Run column** → **Force run all [N] rows**. This re-queues and processes every row in the column regardless of its current status. Credits are charged for every row re-run at the standard rate; the UI displays the estimated cost before you confirm.
4.  **Check your API quotas** — If the column calls an external API (OpenAI, Google, etc.), verify you haven't exhausted a quota in that provider's dashboard.
5.  **Check the Clay status page** — If the issue persists and you suspect a platform-wide problem, visit [status.clay.com](https://status.clay.com/) for real-time updates on any active incidents.

**If rows remain Queued after a mid-run stop or column edit:** To process only the stuck rows without re-running ones that already completed, use the "is queued" filter to scope the run:

1.  Click **Filter** in the table toolbar, select the affected column, and set the condition to **is queued**. Only the stuck rows are now visible.
2.  Right-click the column header and select **Run column** → **Force run all [N] rows**. With the "is queued" filter active, this re-runs only the visible queued rows — completed rows are not re-run.
3.  Remove the filter when the run finishes.

> **Note:** **Run column → Run [N] empty or out-of-date rows** will not work here — queued rows are classified as "running," not as empty or stale, so that option shows 0 eligible rows and does nothing for this scenario. Use **Force run all [N] rows** instead.

**If you need to cancel a queued write-back action column without stopping the whole table:** The Stop button stops all columns in the table at once. There is no column-level cancel or pause button for action columns. To clear the queue for one specific write-back column — such as Update Marketo, Update HubSpot, or another CRM or marketing platform action — without affecting other running columns:

1.  Right-click the action column header and select **Duplicate column**. The duplicate is created with auto-run off and starts with no queued rows.
2.  Delete the original column. Deleting the column removes all of its queued rows.

The duplicate retains your column settings. When you're ready to run it again, trigger it manually or re-enable auto-run.

> **Note:** If rows are queued because an API quota was exhausted, wait for the quota to reset before running the duplicate column. The same quota applies to the duplicate — running it before the quota resets will re-queue the rows but they will remain blocked until the quota window refreshes.

**If action column cells are stuck in Queued status and the Stop button is grayed out:** The Stop button becomes active when there are active run records in the queue. If an action column — a column that pushes data to an external system such as a CRM or marketing platform (for example, Update Marketo or Update HubSpot) — shows cells in "Queued..." status but the Stop button in the run summary panel is grayed out, those cells' run records are no longer present. There is nothing for Stop to cancel, and force-running the column will not clear these cells either.

To recover from this state:

1.  Right-click the action column header and select **Duplicate column**. The duplicate starts with a fresh queue state and no stuck entries.
2.  Delete the original column. Deleting removes the stuck entries.

The duplicate keeps your column settings. Once you have deleted the original, check the duplicate's auto-run setting before triggering it to confirm it is configured as expected.

## Troubleshooting: table appears stopped at a partial percentage with no credits consumed

If your table completes at a partial percentage — for example, 20–40% — and no credits are being consumed, enrichment cells have likely failed with `ERROR_MISSING_INPUT`. This error means a required input field is blank for those rows.

**`ERROR_MISSING_INPUT` cells are counted as Failed (🔴)** in the progress bar and appear in filtered views of errored rows — the table has already processed those cells, just without a result. Clay does not charge credits for these cells, because the enrichment aborts before calling the external data provider.

**Most common cause: source data not yet populated**

This frequently happens when using a template or pre-built workflow where enrichment columns depend on data that hasn't been sourced yet. A typical pattern:

-   Your table includes person-enrichment columns — email finder, LinkedIn profile lookup, personalized message generator — that require inputs such as a LinkedIn URL, first name, or work email.
-   You've run a **Find Companies** source but haven't yet run **Find People** to populate person records in the table.
-   With no person data available, every person-enrichment column immediately fails with `ERROR_MISSING_INPUT`.

**How to resolve it:**

1.  Click the failing enrichment column header and check which input fields it requires (for example, "LinkedIn URL" or "First Name").
2.  Make sure the upstream column or source providing that data — typically a **Find People** run — has completed first.
3.  Once the required input data is in place, right-click the enrichment column header → **Run column** → **Run [N] empty or out-of-date rows** to re-process those cells.

> **Tip:** Clay's [Sculptor](sculptor.md) can analyze your table structure and identify what's missing. Click **Chat with Sculptor** in the top-right corner of your table.

## Troubleshooting: cells showing "Some inputs missing"

When a cell shows **"Some inputs missing"**, a required input token in the column's settings is blank for that row. The column stopped before taking any action — no external API call was made and no credits were consumed.

Despite being a "stopped before running" state, these rows are classified as Failed (🔴) and appear in filtered views of errored rows. This is expected behavior: the status indicates the column could not proceed, not that an enrichment failed.

**To resolve rows showing "Some inputs missing":**

-   **Make the input optional.** Open the column settings and find the input field that is blank for those rows. Turn off its **Required to run** toggle. The column will run for all rows; for rows where that input is blank, the column proceeds without it.
-   **Add a run condition.** Add a [run condition](conditional-runs.md) so the column only fires when the required input has a value. Rows without that input will show **"Run condition not met"** instead — and unlike "Some inputs missing," that status is treated as a successful skip (🟢), so those rows no longer appear in errored row views.
-   **Consolidate inputs spread across multiple enrichment columns using a Merge column.** If the required input value exists in your table but lands in different columns per row — for example, an Org ID that one enrichment provider returns in one column while another provider returns it in a different column — the single column you mapped as the input will be blank on rows where the other provider ran. Add a [Merge column](table-columns-overview.md#merge-columns) that combines every column holding that input value; it returns the first non-empty value per row. Then re-map the enrichment's input to the merged column so it receives the value regardless of which source populated it.

## Troubleshooting: cells showing "Waiting for another column to finish"

When a cell shows **"Waiting for another column to finish"**, the column depends on an upstream column that is still running or queued. The cell is blocked and will not run until the upstream column completes — no action is needed on your part if the upstream column is actively processing.

This status most commonly appears on formula columns that extract values from a Clay Function column that is in **"Awaiting Callback"** state. Because the formula cannot calculate until the function returns a result, every row where the function is still processing shows **"Waiting for another column to finish"** in those dependent formula cells.

"Waiting for another column to finish" also shows up in a waterfall's final output column (for example, **Work email**). That output column waits on the provider steps inside the waterfall, so its rows show "Waiting for another column to finish" until those steps return a result.

**To confirm the upstream column is the cause:**

1.  Look across the same row for an enrichment or function column whose cells show **"Awaiting Callback"**, **"Queued"**, or **"Running"** status.
2.  Once that upstream column finishes processing for the row, the dependent cells automatically recalculate and the **"Waiting for another column to finish"** status clears on its own.

**If the upstream column is stuck in Queued** and isn't actively processing, force-running the column that shows "Waiting for another column to finish" won't help. Clay doesn't run a cell while one of its inputs is still queued or running. Unblock the upstream column instead:

1.  Click **Filter** in the table toolbar, select the upstream column (for example, the waterfall step that shows **Queued**), and set the condition to **is queued**.
2.  Click that column's header → **Run column** → **Force run all [N] rows**. With the filter active, only the queued rows re-run.
3.  Once the upstream cells finish, the waiting cells run automatically and the "Waiting for another column to finish" status clears.

**If the upstream column is a Clay Function stuck in "Awaiting Callback"**, see [What does "Awaiting Callback" mean on a function column?](functions.md#what-does-awaiting-callback-mean-on-a-function-column) for how to re-run or unblock it.

**If you need a column to run regardless of whether the upstream column has returned a value**, add or adjust a [run condition](conditional-runs.md) on the dependent column so it no longer waits on that upstream result.

## Troubleshooting: enrichments not triggering automatically despite auto-run being enabled

If your enrichment columns are configured with auto-run enabled but cells still show as out-of-date and nothing runs automatically, check whether the **table itself** is in Manual mode.

**The table-level Auto-run setting is the master switch.** When the table is in Manual mode, the top navigation bar displays a **Manual** badge — and no column in that table will run automatically, regardless of how individual column auto-run settings are configured.

To re-enable automatic enrichment:

1.  Click the `⛭` icon in the top toolbar (or click the table name → **Run Settings**).
2.  Toggle **Auto-run** on.
3.  Choose:
    -   **Update cells** — immediately queue all out-of-date cells to run.
    -   **Continue without running** — leave existing stale cells as-is and only auto-run future changes.

After enabling table-level auto-run, column-level settings take effect: columns with auto-run on will trigger automatically; columns with auto-run off will still require a manual trigger.

For the full auto-run decision tree and advanced options (conditional runs, "Keep existing results"), see [Auto-run](auto-run.md).

## Troubleshooting: “The integration failed to run” or “Error running integration”

These are general messages in the cell details panel. Use the detail beneath the title to identify the cause. For **Invalid input**, inspect the named field and compare the value with what the action expects, such as a domain or a supported URL. For **Missing input**, check [Some inputs missing](#troubleshooting-cells-showing-some-inputs-missing). If the cell reports a credit or Action limit, use the [Credit and Action error guide](credit-usage.md#credit-and-action-errors).

-   **Missing authentication** means the enrichment needs a connection and Clay couldn't load one for that column. Open the column settings and select an existing connection for that enrichment, or use **+ Add account** to connect one. If you deleted and recreated the connection, select the new one in the column, then save and rerun the affected cells.
-   **Empty response** means the action did not return usable output. Check the connected provider’s response for the affected input and verify any configured response paths. See [Credit refunds](credit-refunds.md#run-outcomes-that-refund) before assuming the run was refunded.
-   **The result of this run exceeded the cell size limit** means Clay could not store the result in the cell. Reduce the result size before retrying. For HTTP API, return the [field paths you need](http-api-integration-overview.md#step-6-field-paths-to-return). For other actions, use a provider-supported filter or smaller result limit where available.
-   **Terms and conditions not accepted** means the integration requires your workspace to accept terms before the action can run. Choose **Accept terms in settings**, or ask a workspace admin to review the requirement.
-   **Action disabled** means the action is disabled for your workspace. Ask an admin to review [workspace enrichment controls](workspace-administration-documentation.md#disable-an-enrichment-provider-or-action) before retrying.

## Troubleshooting: diagnosing column errors with Troubleshoot with AI

When a cell shows a 🔴 Failed status, clicking the cell opens the **Cell Details** panel, which displays the specific error message for that row. Reading the error message is the fastest way to understand what went wrong — for example, a missing required input, an invalid configuration, or an upstream column that hasn't run yet.

For additional help interpreting the error and getting step-by-step fix instructions, click the **Troubleshoot with AI** button at the bottom of the Cell Details panel. Clay sends the error context to an AI that returns concise, numbered suggestions for resolving the issue — typically pointing to a missing input, a column configuration change, or an upstream column that needs to run first. Available to all users on all plans.

**Troubleshoot with AI** is available for most error types. It does not appear for credit limit errors or compliance errors, which have dedicated resolution paths shown in the panel instead.

## Troubleshooting: identifying rows that errored vs. rows with no data

When a column's progress bar shows failed rows (🔴), you may need to find exactly *which* rows hit a specific error — for example, "The result of this run exceeded the cell size limit (200 kB)" — without catching rows that legitimately returned no data.

Add a formula column using `Clay.getCellStatus()` and point it at the affected enrichment column:

```
Clay.getCellStatus({{Your Column}})
```

This returns a status string for each cell. Cells that hit the cell size limit return `"ERROR_ACTION_OUTPUT_DATA_SIZE_LIMIT_EXCEEDED"`; cells that ran successfully but found nothing return `"SUCCESS_NO_DATA"`; cells with data return `"SUCCESS"`. Filter or sort the table on this formula column to isolate the error rows without catching legitimate empty results.

For the full list of `getCellStatus()` return values, see [Formulas](formula-generator.md).

To capture the error message text itself — for example, to forward the exact failure reason to a Slack notification or surface it in another column — use `Clay.getCellErrorMessagePreview()` in a formula column pointed at the failing enrichment:

```
Clay.getCellErrorMessagePreview({{Your Column}})
```

This returns up to 300 characters of the error text from a failed cell — the same message visible in the Cell Details panel when you click a red cell. `Clay.getCellStatus()` tells you *that* a cell errored and which error code; `Clay.getCellErrorMessagePreview()` tells you *why* — the human-readable error text. For full details and limitations, see [Formulas](formula-generator.md).

## Troubleshooting: cells showing “Ran too many times, retry in a few minutes”

Clay can pause a cell that runs repeatedly in a short period. Wait a few minutes, then retry one affected cell. If the error returns, check whether changes in upstream columns or a loop between tables are triggering the same cell again. Review the column’s [auto-run settings](auto-run.md) and [run condition](conditional-runs.md). If the run is part of a cross-table loop, see [Infinite loops](infinite-loops.md).

## Troubleshooting: persistent error messages

If an error message stays visible after the underlying issue has been resolved — for example, after reauthorizing a connection, correcting a run setting, or confirming that a run has completed — the cause is usually stale browser state. Clearing your browser cache and refreshing the page resolves this in most cases.

**To clear cache and refresh:**

1.  **Clear your browser cache** — Open your browser settings, navigate to the Privacy or History section, and select **Clear browsing data**. Check **Cached images and files**, then clear. In Chrome, you can navigate directly to `chrome://settings/clearBrowserData`.
2.  **Refresh the page** — Press `Ctrl+R` (Windows/Linux) or `Cmd+R` (Mac) after clearing, or use a hard refresh (`Ctrl+Shift+R` / `Cmd+Shift+R`) to bypass the cache without clearing it entirely.

If the error persists after clearing the cache and refreshing, visit [status.clay.com](https://status.clay.com/) to check for any active platform incidents.

## Troubleshooting: slow cell loading with multiple workbook tables

Cell data may take longer to appear when a workbook contains large tables and multiple enrichments are running at the same time. Enrichment runs share a fixed pool of concurrency slots across your workspace — when many enrichments are active simultaneously, incoming requests queue behind earlier ones, which manifests as visible latency in loading cell data.

Performance impact is more pronounced with larger tables and more complex workflows, such as workbooks where tables are linked together (for example, a companies table feeding into a people table).

**To troubleshoot:** Hard refresh the page — press `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac) to reload and clear any stale browser state.
