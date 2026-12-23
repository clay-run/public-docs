---
title: Credit usage
description: Track credit consumption across your workspace.
last_synced: 2026-11-19T07:39:08.059Z
upstream_hash: 49adc53e477510baa3bbdef7bf19e66afe61d2d6471b8803966d822f686ba5a4
---

# Credit usage

Track credit consumption across your workspace.

Track, analyze, and optimize your credit consumption by breaking down usage across workbooks, tables, and integrations.

## Credit usage dashboard

To check the credit usage in your workspace:

1.  Click your account name in the corner.
2.  Go to `Settings` and then `Usage` in the sidebar.
3.  Within `Workspace`, you can view folders, workbooks, and tables sorted by their usage.

**Tip:** If your workspace is approaching or has reached its monthly credit limit, Clay displays an orange banner at the top of every page. Click **See usage** in that banner to go directly to the credit usage dashboard.

**Tip:** The credit indicator in the top navigation bar shows your **remaining** balance, labeled **"X credits available"** — this is how many credits you have left to spend this period, not how many you have already consumed. To see your credit consumption (how much you've spent), use the credit usage dashboard at `Settings → Usage`.

Sort the content by `Name` (alphabetically) or by number of `Credits used` by clicking the column titles. You can `Export` this content as a CSV.

### Filter and sort credit usage

The columns in this view display:

-   `Name:` The folder, workbook, or table. Click the dropdown next to a folder or workbook to see the contents.
-   `Usage:` Marked as `Recurring` when it contains recurring credit usage (e.g., scheduled runs or signals).
-   `Owner:` The workbook's creator or assigned owner — not necessarily who triggered the credit spend within it.
-   `Credits used:` The amount of credits used for this period. On the top-level **Workspace** row, this total also includes credits from tables deleted more than 30 days ago, which no longer have their own row. Hover over the ⓘ icon on the Workspace row to see that amount ("Includes N credits from deleted tables."). These credits are already counted in the Workspace total, not added on top of it. Tables deleted within the last 30 days still have their own rows, marked `Archived`. See [Why do archived or deleted tables still show credits used?](#why-do-archived-or-deleted-tables-still-show-credits-used)
-   `Credit spend limit:` Shown on Enterprise plans for workbooks that have a credit spend limit. Shows how many credits the workbook has spent against its limit, with a progress bar — for example, `112,550.9 spent` of `130,000`. This spend is tracked from when the limit was created or last reset, and it is not filtered by the `When` dropdown, so it can differ from the workbook's `Credits used` value. See [Why doesn't a workbook's Credit spend limit match its Credits used?](#why-doesnt-a-workbooks-credit-spend-limit-match-its-credits-used)

Filter any of the content on this page by:

1.  **When the credits were used** — use the `When` dropdown to select a preset period (`This week`, `Last week`, `This month`, or `Last month`) or choose `Custom range` to enter a specific start and end date. This lets you scope the dashboard to any window — for example, to see how many credits you used in a single day or between two specific dates.
2.  Owner of the workbook (its creator, not who ran the enrichments).
3.  Specific integrations being used.
4.  **Recurring runs only:** Toggle `Recurring` to show only credits from recurring or scheduled runs. By default (toggle off), the dashboard shows all credit consumption — both one-time manual runs and recurring automated runs. When this filter is on, only workbooks and tables with recurring usage are shown in the expanded list — but folder and workbook `Credits used` totals always reflect the complete spend for all their contents, including non-recurring workbooks. If a folder's total appears higher than the sum of the workbooks visible when you expand it, the difference comes from non-recurring workbooks hidden by the filter. Toggle the filter off to see all workbooks and their individual credits.

**Tip:** To review your credit usage for a specific past month, use `Custom range` in the `When` dropdown and enter that month's start and end dates. Workspace usage data is available going back to **December 18, 2024**. The workspace dashboard shows an aggregate total for the selected period — it does not automatically break the window down month-by-month. For a month-by-month graph of credit spend over time, open the [table credit usage dashboard](#understanding-table-specific-credit-usage) and use the Time view with monthly aggregation (table-level data is available from November 5th, 2025).

**Note:** The Workbooks tab groups credit usage by workbook or table. For per-user credit usage, see the **MCP** and **API** tabs. The Sales Rep role doesn't have access to the workspace Usage dashboard. A workspace admin can check a rep's MCP usage from `Agent users` where usage monitoring is available.

### Understanding table-specific credit usage

For deeper insights into credit spend within a specific table, you can access the table credit usage dashboard. This gives you realtime data on when and how credits were spent within that table.

**Note:** Historical data for the table credit dashboard begins on November 5th, 2025. You'll see a warning about incomplete data if your selected time range begins before this date.

**How to access the table dashboard:**

_From a table:_

-   Click the `Credit usage` button within the Credits popover and select `Table credit usage`.
-   Click the `History` button in the lower right corner of your table and select `Usage history`.

_From the workspace credit dashboard:_

-   Click the chart button next to any table's name to open its table-level dashboard.

**Dashboard views:**

The table credit dashboard offers three ways to analyze your credit spend:

`Time view:` See a time series graph of your table's credit spend over time. You can:

-   Choose your time range
-   Aggregate by different time units (day, week, month)
-   Break down each bar by action type to see what consumed credits

`Column view:` See your spend broken down by each column in your table, helping you identify which enrichments are using the most credits.

`Run view:` See spend events grouped by run, where a run could be:

-   A manual action (clicking the `Run` button on a column)
-   An automated action (scheduled source import or auto-update)

All views allow you to download the data as a CSV for further analysis.

### Understanding workflow-specific credit usage

On the **Workflows** tab, use **When**, **Integrations**, or **Owner**, then select **Apply filters** to narrow the workspace’s workflow spend.

For a detailed breakdown of credit spend within a specific workflow, access the workflow credit usage dashboard from two places:

_From the workspace credit dashboard:_

-   Go to **Settings → Usage → Workflows tab**, hover over any workflow row, and click the chart icon next to the workflow name.

_From within the workflow editor (workspace admins only):_

-   Click the workflow name in the topbar to open its dropdown menu, then select **Credit usage**.

If a workflow starts from a web intent signal, find visitor identification spend in **Settings → Usage → Signals**. See [Web intent pricing](website-tracking.md#how-does-pricing-work).

**Dashboard views:**

The workflow credit usage dashboard offers three ways to analyze your spend:

`Time view:` See a time series graph of credit spend over time. Choose your time range and aggregate by hour, day, week, or month.

`Run view:` See credit spend grouped by individual workflow run.

`Node view:` See credit spend broken down by each node in your workflow — useful for identifying which steps consume the most credits.

All views allow you to download the data as a CSV.

**Note:** Workflow credit data is available from May 7, 2026. You'll see a notice about incomplete data if your selected time range begins before this date.

**External API key costs:** When you use your own API key (such as an OpenAI or Anthropic key) in a workflow node, the dollar amount charged by that provider is billed directly by the provider and is not tracked in Clay's credit dashboard. To see your actual charges, check your provider's billing dashboard. AI runs on your own key don't consume Data Credits, so they appear in the **Settings → Usage → Integrations tab** (under **Artificial Intelligence**) only if they consumed Actions on your plan — and that tab never shows how many requests Clay sent to your provider. To find which workbooks and tables use a key, go to `Settings` → `Connections`, click the `…` menu next to the account, and select **View resources**. See [Tracing an unexpected bill from your own OpenAI or Anthropic key](/docs/actions-data-credits#tracing-an-unexpected-bill-from-your-own-openai-or-anthropic-key).

### Checking credit cost for a specific action on a row

The workspace and table dashboards break down spend by workbook, table, column, or run — but not by individual row. To see what a specific enrichment charged on a particular row, click on that **action cell** directly. The cell details panel shows a **Charged** line with the data credits consumed by that enrichment for that row.

This is useful for spot-checking costs before scaling a workflow: run a small batch of rows, click into individual action cells to see per-enrichment charges, then use those figures to estimate total credit cost at higher volumes.

## Credit spike alerts

**Note:** Credit spike alerts are available for Enterprise plan workspaces.

Clay automatically monitors workspace credit spend and proactively notifies workspace admins when it detects an unusually high burst of spend relative to your plan's monthly allocation. This helps catch misconfigured tables, accidental full-table reruns, or other runaway credit consumption before it quietly burns through a large portion of your credits.

**How spike detection works:** Clay continuously monitors your workspace's credit spend. When a short burst of spend is detected that is outsized relative to your workspace's monthly credit allocation, a spike is flagged and workspace admins are notified.

**Elevated Credit Usage Alert email:** When a spike is detected, all workspace admins receive an **"Elevated Credit Usage Alert"** email with a direct link to your Usage dashboard (`Settings → Usage`). A 24-hour cooldown between alerts prevents repeated notifications for the same sustained spend period.

**Spike markers on usage graphs:** Detected spikes appear as markers on the balance and spend breakdown graphs in your Usage dashboard. Click through from the alert email to see exactly when a spike occurred and drill into what drove it. Use the workbook, table, or integration breakdowns to identify what used the credits. You can also look back at past spike markers when auditing historical credit spend.

## **Credit usage breakdown**

The credit usage dashboard is organized into tabs, each covering a different slice of your workspace spend. Use the `When` dropdown and `Apply filters` to scope each tab to a specific time period. On plans that meter [Actions](actions-data-credits.md), **Overview** shows the Actions balance and the breakdown tabs include an **Actions used** column. Legacy plans show Data Credits.

-   **Overview** — the default tab when you open `Settings → Usage`. Shows a chart of your workspace credits over time that includes all credit activity, including spend that isn't tied to a table (such as paid Audiences imports). See [Reading the Overview chart](#reading-the-overview-chart).
-   **Workbooks** — shows credit spend broken down by folder, workbook, and table. Click the dropdown next to any folder or workbook to drill into its contents. Sort by `Name` or `Credits used`. Click `Export` to download a CSV for offline analysis.
-   **Functions** — shows spend by the function that performed the work. Nested functions appear separately. Open a function from its row to [find the results of a call](functions.md#where-can-i-find-function-results-from-the-cli-mcp-or-api).
-   **Workflows** — shows credit spend broken down by individual workflow. Expand any workflow row to see a node-by-node breakdown. Archived workflows with spend in the selected period stay listed with an `Archived` badge. Click the chart icon next to a workflow to open the workflow credit usage dashboard, which breaks down spend by time, by run, or by node. Sort by `Name` or `Credits used`. Click `Export` to download a CSV.
-   **Integrations** — shows credit spend grouped by integration across your entire workspace. Expand any integration row to see a breakdown by individual API key — useful when you have both Clay-managed and personal (BYOK) keys connected, or multiple keys for the same provider. If your workspace uses Audiences agent runs, credits for those runs appear as a **Clay Auto** row under the **AI** integration. Sort by `Name` or `Credits used`. Click `Export` to download a CSV.
-   **Signals** — shows credit spend broken down by individual signal. A totals row (`All Signals`) appears at the top, followed by a per-signal breakdown of `Credits used` and `Actions used`. Check this tab for spend from signals with no associated table, such as signals monitoring an Audiences segment. That spend has no table row in **Workbooks** or its CSV export. Click `Export` to download a CSV of the Signals tab for the applied date range: an `All signals` total row, one row per signal, and a `Deleted signals (unattributed)` row when deleted signals had spend. See [Signals](signals.md) for monitoring costs.
-   **MCP** — shows programmatic spend from team members who access Clay through ChatGPT or Claude, broken down by user. Expand any user row to see which Clay functions that user invoked via MCP and how many credits each consumed — the sub-row names match the function names configured for MCP access (see [MCP settings](/docs/mcp-settings)). Spend that cannot be attributed to a specific function appears as **Other**. The `MCP total` row includes spend Clay couldn't attribute to an individual user. Hover over the info icon on that row to see the unattributed amount. For per-user credit limits and live usage tracking, see `Agent users` in the workspace sidebar.
-   **API** — shows programmatic spend broken down by surface, with one row for each surface your workspace used — `API`, `CLI`, or `Chrome extension`. Frontier spend appears under `Chrome extension`. Click the caret next to a surface to expand it and see credits spent by each user (and actions used, on plans that show `Actions used`). Users who have since been removed from the workspace appear as `[Name] (removed)`, or `Former user · [user ID]` if their name is no longer available. Spend that can't be attributed to a specific user is included in the surface's total rather than listed as a separate row — hover the total to see how many credits had no attributed user (for example, from deleted accounts or older logs). Searching the API tab matches both surface names and user names, and sorting by `Credits used` sorts the user rows within each surface. Credits from Routines API runs started with a Clay API key appear in the `API` row.
-   **Budgets** — shows credit spend broken down by budget. Available to members who can manage credit controls in Enterprise workspaces with [Credit budgets](credit-budgets.md) enabled.

**Note:** The `Credits used` total on the **Workbooks** tab includes spend attributed to workbook tables. Function tables have their own **Functions** view. Some charges appear in more than one tab. For example, a Routines API charge attributed to a function can appear in both **API** and **Functions**. Clay charges it once. Paid Audiences imports are tracked separately from table spend (see [Why don't my Audiences import credits show up in the Workbooks tab?](#why-dont-my-audiences-import-credits-show-up-in-the-workbooks-tab)). Use the **Overview** chart for the workspace-wide total.

### Reading the Overview chart

The **Overview** tab of the credit usage dashboard (`Settings → Usage`) shows a chart with a toggle between two views:

-   **Balance** — your workspace's remaining credit balance over time. Hovering over a point shows the date and time and your balance at that moment (for example, "Nov 2, 10 PM" and "62,686.34 credits"). Credit spend shows up as a **drop** in the Balance line. A **rise** in the Balance line means credits were added to your workspace — for example, a plan renewal, a credit top-up, or a credit refund — not that credits were spent.
-   **Spend breakdown** — the credits spent in each time interval, shown as bars. Hovering over a bar shows the credits spent in that interval (for example, "1,234 credits spent").

The Spend breakdown interval depends on the time range you select in the `When` dropdown:

| Selected time range | Each bar shows spend per |
| --- | --- |
| Less than 6 hours | Minute |
| 6 hours to less than 7 days | Hour |
| 7 days or longer | Day |

To find out how many credits were spent on a specific day, select that day with `Custom range` in the `When` dropdown, then switch the chart to **Spend breakdown** rather than reading the Balance line.

### Reviewing MCP spend after a member leaves

Historical MCP spend stays under the person’s user row, labeled `[Name] (removed)` or `Former user · [user ID]` if their name is unavailable. Expand the row to review the spend breakdown.

### What "Other" means under AI in the Integrations tab

Available on all plans. In the credit usage dashboard (`Settings → Usage`), the **Integrations** tab lists an **AI** integration row. Expand the **AI** row to see your AI credit spend split into these sub-rows:

-   **Named API key rows** — one row for each AI API key connected to your workspace, labeled with the account name.
-   **Clay Auto** — credits spent by Clay Auto on your audiences (Audiences agent runs).
-   **Other** — "Usage that wasn't tracked, or couldn't be attributed to a specific API key." In the dashboard, hover over the ⓘ icon next to **Other** to see this description.

If all of your workspace's AI spend falls under **Other** (no spend from your own connected AI API keys and no Clay Auto usage in the selected period), the **AI** row has no expand arrow. In that case, the whole **AI** row total is **Other** usage.

Most AI credits in the **Other** row come from AI columns, such as **Use AI** and **Claygent**, that ran on Clay's own managed models using Clay credits instead of an API key you connected. These runs aren't tied to an account, so their credits are grouped under **Other** rather than getting their own named row.

The **Integrations** tab groups AI spend by API key, not by table. To find which tables drove your AI "Other" spend:

1.  Open the **Workbooks** tab and set the `When` dropdown to the period you're investigating.
2.  Filter by integration to show only spend from the **AI** integration.
3.  Sort by `Credits used` to bring the highest-spending tables to the top.
4.  Click the chart button next to a table's name to open its [table credit usage dashboard](#understanding-table-specific-credit-usage). Use the **Column view** to see which AI columns spent the credits, and the **Time view** to see which days the spend happened.

## Reporting on credit usage

Use the **Overview** chart for workspace-wide spend over a period. For downloadable breakdowns, use **Export** where available in the workspace Usage dashboard, or download a CSV from the **Time**, **Column**, or **Run** view in [table Usage history](#understanding-table-specific-credit-usage). For workflow step inputs, outputs, and credit usage, see [Workflows run history](workflows.md#testing-and-observability).

To report how many rows you enriched, track processed rows separately. A row can spend credits in several columns or across multiple runs. A [table CSV](csv-import-overview.md#exporting-downloading-your-clay-table-as-csv) gives you the current cell values. For reporting over time, [capture processed records as they change](send-table-data.md#guide-tracking-enrichment-data-changes-over-time).

## Credit estimates before running

Clay provides transparent cost estimates before you run enrichments or actions in your tables. This helps you understand and manage your credit usage.

### Per-row credit estimate on table cards

Each table card in the workbook canvas displays an estimated credit cost per row — shown as a `~X / row` pill beneath the table name. This gives you a quick way to estimate how many credits enriching your remaining rows will cost, without needing to initiate a run first.

To estimate your total enrichment cost for a table, multiply the per-row figure by the number of rows you still need to enrich.

**Note:** The `~` prefix means this is an approximation. The estimate is calculated from the configured credit cost of all active enrichment columns — actual costs are often lower, since some enrichments return no data for certain rows and conditional logic may skip columns based on existing values. For enrichments that charge **per result returned** rather than a flat per-row fee, the estimate assumes the maximum number of results configured — so if fewer results are returned, the actual charge for that row will be proportionally lower. To check what was actually charged on a specific row, click the action cell and look at the **Charged** line in the cell details panel.

### Run cost breakdown

When you run a column that has dependent columns (downstream enrichments that will automatically trigger), you'll see:

-   Total estimated credits for the run.
-   Breakdown by column showing which columns will run and their individual costs.
-   Number of rows that will be affected.

This estimate appears for any column run that would trigger dependent enrichment columns, including runs initiated by:

-   Manual column runs
-   Changes to data sources
-   Adding new rows

**Variable AI pricing estimates:** A `~` prefix on a cost in the estimate (e.g., `~65/row`) means that figure is approximate. This applies to AI columns using variable pricing — actual costs per row may be higher or lower depending on the complexity of each prompt and the data processed. To calibrate expected spend before running a large table, run the column on a small batch of 10–50 rows first, then check the per-row cost in the table. See [How AI is priced](/docs/ai-pricing) for full details on variable vs. fixed AI pricing.

### Expensive run warnings

Clay shows a warning when you're about to initiate a run that will use a significant portion of your workspace's monthly credit allotment. Specifically:

-   Runs that cost more than 10% of your monthly credit allotment.
-   With a minimum threshold of 500 credits.
-   Runs over 50,000 credits will always trigger this warning.

This helps prevent accidental large credit expenditures.

### Import warnings

When you import data to existing tables (via Copy Paste from URLs, adding a source, or CSV upload), you'll see a confirmation modal if the import would trigger downstream actions. This modal:

-   Warns you about potential credit usage from auto-running enrichments
-   Shows estimated credit impact
-   Gives you the option to toggle auto-run off for the table before importing

This prevents unexpected credit usage when you add new data to tables with existing enrichment workflows.

## Credit and Action errors

Use the full message in the cell or run details to identify which balance or limit was reached.

| Message | What to do |
| --- | --- |
| **Not enough Clay credits 😢** | Check the workspace’s Data Credit balance. Once credits are available, [rerun affected cells](actions-data-credits.md#what-happens-to-my-table-if-i-run-out-of-data-credits-in-the-middle-of-a-run). |
| **Not enough API credits 😢** | The external provider account connected with your own API key has insufficient provider credits. Check billing with that provider. If you have a different authorized connection with available credits, select it in the action and test one row. |
| **This integration couldn’t complete the request. Contact Clay support.** or **Error! Please contact Clay support** | The Clay-managed connection could not complete the request. Contact Clay Support with the integration name, time, and affected cell or run. |
| **Action execution limit reached** | Clay blocks runs at the Action limit only on the Free, Trial, and Flex plans. Check your Actions allowance and renewal date in **Settings → Plan & billing**. A workspace admin can [change the Action tier](actions-data-credits.md#what-happens-if-i-run-out-of-actions-but-not-data-credits), or you can retry after the allowance renews. A Data Credit top-up does not add Actions. |
| **Workflow credit limit reached** or **The workflow paying for this run has reached its credit limit** | Ask a workspace admin to review **Workflow settings → Credit limit** for the workflow paying for the run. See [Workflow credit limits](actions-data-credits.md#workflow-credit-limits). |
| **Workbook credit limit reached** or **Oh no! It looks like your workbook has reached its credit limit** | Review the [workbook’s Data Credit spend limit](credit-spend-limits-faq.md#what-happens-when-limits-are-reached). Users without access can ask a workspace admin to change it. |
| **Budget credit limit reached**, **Your budget has hit its credit limit**, or **The budget paying for this run has hit its credit limit** | Check the budget assigned to the resource that started the run. See [How credit budgets work](credit-budgets.md#how-credit-budgets-work) for reset, limit, and reassignment options. |
| **Audience bulk enrichment table credit limit reached** or **Oh no! It looks like your table has reached its credit limit** | If the run started from an Audiences bulk enrichment table, an admin can review that table’s cap using **Manage credit limit** in the failed cell. |
| **Monthly user credit limit reached** | Ask a workspace admin to check the initiating user’s [monthly limit in Agent users](mcp-settings.md#setting-credit-limits). |
| **Platform credit limit reached** | This can appear on older runs that used a previous platform credit limit. If you see it on a new run, contact Clay Support with the run link and timestamp. |

A **Plan limit reached** error can also refer to a feature allowance, such as the number of Classify runs. Read the details for the limit that was reached. See [Classify usage limits](workflows.md#classify).

## Troubleshooting unexpected credit usage

### Enrichments ran on all rows when setting up a new table

The import warning and the first-10-rows auto-run limit both protect you when **adding a People, Companies, or Jobs search source to an existing table** — but neither applies when you create a **brand-new table** with a source and enrichment columns for the first time.

-   **No import warning**: Clay shows the confirmation modal only when a source is added to a table that already has enrichment columns. A new table has no action columns at the moment the source first runs, so no credit-spend warning appears.
-   **Enrichments fire on all imported rows**: The first-10-rows auto-run limit only applies to People, Companies, and Jobs search sources when first added to an existing table. For a new table, enrichments with auto-run enabled queue on every row the source imports — not just the first 10.

To safely test a new table before committing credits at scale:

1.  Turn table-level auto-run **off** before running your source for the first time (click `⛭` → toggle **Auto-run** off).
2.  Import your source — rows load into the table without triggering any enrichments.
3.  Select 5–10 rows, right-click, and choose **Run rows** to manually test your enrichments on a small batch.
4.  Click individual action cells to see the **Charged** value and confirm the per-row cost.
5.  Once you're satisfied, turn auto-run back **on** and choose **Update cells** to process the remaining rows.

See [Ways to save Clay credits](clay-credit-conservation.md) for the full recommended testing workflow.

### Credits consumed while auto-run is off

If table-level auto-run is disabled but credits are still being consumed, the most likely causes are manual or team-triggered actions:

-   **Manual column runs** — any Editor on the workspace can right-click a column header and choose **Run column**, which bypasses the auto-run toggle and immediately dispatches enrichments.
-   **Scheduled columns** — a column may have a recurring schedule that runs independently of the table's auto-run setting. Open **Run Settings → Re-run columns on a schedule** to review which columns are scheduled and disable any you no longer need. See [Ways to save Clay credits](clay-credit-conservation.md) for guidance on auditing scheduled runs.
-   **Hidden columns with auto-run enabled** — columns that are hidden from view still run if their individual auto-run toggle is on. Open the columns panel to check for hidden columns and disable auto-run for any you don't need actively running. See [Table columns overview](table-columns-overview.md) for details.

To identify what triggered a specific run, use the **Run view** in the [table credit usage dashboard](#understanding-table-specific-credit-usage). Each entry shows whether the run was manual, automated, or scheduled, along with a timestamp.

### Credits consumed after clicking Stop or Cancel

Clicking **Stop** on a running table or canceling a column run does not immediately halt all enrichments. Clay cancels cells that are still queued (not yet dispatched), but any requests already sent to an external data provider will run to completion and consume credits. You may see a brief delay before the table fully halts while these in-progress calls finish.

To avoid unexpected spend before it starts, disable [auto-run](auto-run.md) before importing large batches of rows. See [Stopping a run](run-progress.md) for full details on stop and cancel behavior.

### Why do archived or deleted tables still show credits used?

In the **Workbooks** tab of the credit usage dashboard (`Settings → Usage`), an `Archived` badge next to a workbook or table means it was deleted and is in Trash. Tables don't have a separate archive state. The credits shown for an archived or deleted table are the credits it used in the period selected in the `When` filter, before it was deleted. They don't mean the table is still running.

-   **Tables deleted within the last 30 days:** Deleted tables stay in Trash for 30 days. During that time they still appear as their own rows in the Workbooks tab, with an `Archived` badge, and are included individually in the CSV export. To open an archived table, restore it from Trash first (see [Delete content within your workspace](delete-content-within-your-workspace.md)).
-   **Tables deleted more than 30 days ago:** These tables no longer have their own row. Their credits are still counted in the **Workspace** row total, and you can hover over the ⓘ icon on the Workspace row to see the amount ("Includes N credits from deleted tables."). On plans that show `Actions used`, a matching tooltip shows "Includes N action executions from deleted tables." In the CSV export, these credits appear as a single row labeled "Deleted tables (unattributed)", with no table name or ID.
-   **Deleted tables don't start new runs:** Deleting a table cancels its queued enrichments, scheduled runs, and source imports. Requests that had already been sent to a data provider when you deleted the table can still finish, so their final charge or refund may appear after the deletion time.

### Why doesn't a workbook's Credit spend limit match its Credits used?

Workbook credit spend limits are available on Enterprise plans. In the **Workbooks** tab of the credit usage dashboard (`Settings → Usage`), a workbook with a credit spend limit can show different numbers in the `Credit spend limit` and `Credits used` columns — for example, `112,550.9 spent` of `130,000` under `Credit spend limit`, but `82,821` under `Credits used`. Both numbers are accurate; the two columns measure different things:

-   **`Credit spend limit`** — all credits deducted from the workbook's limit since the limit was created or last reset. The dashboard describes it as "Credit spend is tracked from when the limit is created or last reset." This number ignores the `When` dropdown.
-   **`Credits used`** — credits spent by the tables currently in the workbook during the period selected in the `When` dropdown.

The most common reasons the two numbers differ:

-   **The `When` range doesn't match the limit period.** Spend that happened after the limit was set but outside your selected `When` range counts toward the `Credit spend limit` but not toward `Credits used`.
-   **Tables were moved into or out of the workbook.** `Credits used` follows each table to the workbook it's in now, including spend from before the move. The `Credit spend limit` keeps every credit charged while a table was in the workbook, even after the table moves out.

To compare the two numbers for the same period:

1.  Open the **Workbooks** tab in `Settings → Usage`.
2.  In the `When` dropdown, choose `Custom range` and set the start date to the day the workbook's limit was created or last reset, and the end date to today.
3.  Click `Apply filters` and compare the workbook's `Credits used` with its `Credit spend limit`. Any remaining difference can come from tables moved into or out of the workbook.

For how credit spend limits work, see the [Credit spend limits FAQ](/docs/credit-spend-limits-faq).

### Credits spiked after editing a formula or upstream column

When an upstream column runs and its output changes — whether it's a formula, AI, or Claygent column — Clay marks all downstream cells that reference it as stale. If **Keep existing results** is off, this triggers a re-run for every stale cell across all rows — which can fire every dependent enrichment column at once and produce a large, unexpected credit charge.

A common scenario: you revise a Claygent or AI column's prompt, run the column to apply your changes, and the new output automatically triggers all downstream enrichment columns to re-run across all rows. (Saving an enrichment column's settings alone doesn't trigger a cascade — it's the column running and producing new output that does.)

Before running an upstream column after making configuration changes, you have several options to prevent an unintended downstream cascade:

**Option 1 — Verify Keep existing results is on (passive protection)**

1.  Click `⛭` in the top toolbar to open Run Settings.
2.  Confirm **Keep existing results** is checked. (It is on by default for new tables — turn it off only when you explicitly want all cells to re-run.)

With **Keep existing results** on, auto-run only fires on cells that are empty or errored — cells that already have a result are skipped, even when their upstream column changes. This lets you update column configurations without re-running (and re-charging) your entire table.

**Option 2 — Turn off auto-run on the specific downstream columns before editing (targeted)**

For each downstream enrichment column you don't want to auto-run: click the column name → **Edit column** → toggle **Auto-run** off under **Run settings** → **Save**. Make your changes to the upstream column, then manually trigger only the rows or columns you need. Re-enable auto-run on the downstream columns when you're ready. This is more targeted than disabling table-level auto-run — it stops specific downstream columns from cascading while leaving the rest of the table's behavior intact.

**Option 3 — Turn off table-level auto-run before editing**

Turn auto-run **off** entirely before editing (`⛭` → toggle **Auto-run** off), make your changes, then manually run only the specific rows or columns you need.

**Tip:** Use [Sandbox mode](sandbox-mode.md) to test configuration changes on a small subset of rows before applying them to your full table — especially useful when editing a heavily-referenced column, so you can verify the output before triggering a downstream cascade across all rows.

See [Auto-run](auto-run.md) for full details on **Keep existing results** and column-level auto-run controls.

### Charged again after re-running a column on rows that already had results

If you re-run an enrichment column and are charged credits again for rows that already had a result (for example, a mobile phone or work email already found), the column was most likely force-run. A force run runs every row or cell it covers again, even rows that already ran successfully, and charges credits for each one again. Clay doesn't reuse the result already in the cell. This applies to every enrichment column, including **Execute subroutine** (Run subroutine) columns: on a force run, the subroutine runs all of its enrichments again.

These run options force-run, so rows that already have results run again and use credits again:

-   **Force run all [N] rows** (column header menu → **Run column**) — re-runs every row in the current view.
-   **Choose number of rows to run** (column header menu → **Run column**) — re-runs every row in the range you enter.
-   **Run [N] cells** (select cells in a column, then right-click) — re-runs every selected cell.

These run options skip rows that already ran successfully with unchanged inputs, so those rows aren't charged again:

-   **Run [N] empty or out-of-date rows** (column header menu → **Run column**) — runs only rows that have never run, errored, or are out of date because their inputs changed since the last run. Rows that ran successfully, including rows where the enrichment found no data, are skipped unless they're out of date.
-   **Run [N] rows** (select whole rows by clicking row numbers, then right-click) — runs the enrichment columns on those rows using the same rule.

**To re-run only the rows that are missing data:**

1.  Click **Filter** in the table toolbar and filter to the rows that are missing the data you want — for example, rows where both the mobile phone and work email columns are empty.
2.  Right-click the enrichment column header and choose **Run column** → **Run [N] empty or out-of-date rows**.
3.  Remove the filter when the run finishes.

Only use **Force run all [N] rows**, **Choose number of rows to run**, or **Run [N] cells** when you deliberately want a fresh lookup on rows that already have results. See [Run progress](run-progress.md#why-did-run-column-run-every-row-when-i-only-highlighted-a-few) for all column run options.

### Why don't my Audiences import credits show up in the Workbooks tab?

If your credit balance dropped but no table in the **Workbooks** tab, and no row in its CSV export, shows the spend, check whether you imported records into Clay Audiences during that period. Paid Audiences imports aren't tied to a table, so their credits are not listed in the **Workbooks** tab or its CSV export — every table can show 0 credits even when your balance dropped.

These Audiences imports charge credits for each record imported:

-   **Lookalike imports** — companies or people found with [Clay Lookalikes](clay-lookalikes.md) and imported into Audiences. The cost is charged per result imported. See [Clay Lookalikes](clay-lookalikes.md) for per-result rates.
-   **Search imports that include paid data fields** — the cost is charged per row imported, based on the paid fields included.

Importing people or companies with **Find people from this list** or **Find companies**, using only standard (non-paid) fields, and adding rows with the **Send to Audiences** table action don't charge credits for the import itself. Enrichment columns that run in a Clay table before **Send to Audiences** charge credits as usual and appear in the **Workbooks** tab under that table.

To find credits spent on Audiences imports:

1.  Go to `Settings → Usage`.
2.  On the **Overview** tab, set the `When` dropdown to the period you're investigating and switch the chart to **Spend breakdown** to see when the spend happened. See [Reading the Overview chart](#reading-the-overview-chart).
3.  Open the **Integrations** tab. Paid Audiences import credits are grouped under the **Companies, People, Jobs** integration.

Because Audiences import costs scale with the number of records, narrow your filters before importing, and run a small test import first. Then check the **Overview** chart to see what it cost before you import the full list.

### Accidental credit spend

Clay generally does not offer credit refunds for accidentally consumed credits — for example, from a misconfigured scheduled run or an unintended large batch. If you believe something went wrong, you can contact [Clay support](https://app.clay.com) and the team will investigate. When reaching out, include:

-   Your workspace name
-   The table where the credits were consumed (or the Audiences import, if the spend isn't tied to a table)
-   The number of credits used

To prevent accidental spend, turn off auto-run while building or testing workflows, and set credit spend limits for your workspace.

**Learn more:** For related information, check out our [credit limit FAQs doc](http://university.clay.com/docs/credit-spend-limits-faq).
