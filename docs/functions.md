---
title: Functions
description: Functions let you convert any enrichment sequence into a reusable
  workflow. Once created, you can use it across any table — and any updates you
  make to the…
last_synced: 2026-11-18T19:56:07.816Z
---

# Functions

Functions let you convert any enrichment sequence into a reusable workflow. Once created, you can use it across any table — and any updates you make to the function automatically apply everywhere it's used.

**Functions** let you turn any enrichment sequence you've built in a table into a reusable, centrally managed workflow that you can use anywhere — so you can standardize your best logic, stop rebuilding the same columns across tables, and propagate updates everywhere the moment you make them.

## What functions are for

Functions are built for workflows you'd otherwise rebuild from scratch in every table. Common use cases include:

-   Company enrichment: Given a domain or LinkedIn URL, return firmographic data (revenue, employee count, website traffic) — collapsing 15+ columns into one.
-   ICP scoring: Enrich sourced accounts against a pre-defined scoring methodology and update your CRM with the result — governed centrally so logic never drifts between tables.
-   Inbound qualification & routing: Run enrichments to identify and score inbound leads, apply routing logic, and update your CRM — all from a single function.

## Creating a function

**Create from existing workflow:**

1.  Open any Clay table with the enrichment sequence you want to make reusable.
2.  Select the columns to include in the function:
    -   **Individual selection:** Hold `Cmd` on Mac or `Ctrl` on Windows and click each column header you want to include.
    -   **Range selection (recommended for waterfall sequences):** Click the first column header, then hold `Shift` and click the last column header to select the full contiguous range. For waterfall enrichments, selecting the full range ensures only the entry-point inputs appear in the function dialog — not every internal provider or validation step.
3.  **With your columns highlighted**, right click on a column and select `Save as function`.
4.  In the dialog that appears:
    -   **Confirm function name/description** — We've auto-filled these fields using AI given the selected workflow. Please audit this to make sure there is a descriptive name/description that you can use to find this function later.
    -   **Define your inputs** — the values that will change from table to table (e.g., `Domain`). Everything else is fixed logic that stays the same.
    -   **Define your outputs** — the value that you will return from the function.
    -   Note: You can change all the above settings after you create the function as well.
5.  `Replace columns with function` is checked by default. Uncheck it before creating the function if you want to keep the original columns in your table.
    1.  If you leave it checked, Clay copies existing values for the outputs you selected into the new function column. This can take a few minutes for larger tables. See [How do I find my original columns and data?](#what-happened-to-my-original-columns-and-prompts-after-i-used-replace-columns-with-function).
6.  Click `Create` → `Create`. Your function now appears in the left-hand column of your table.
    1.  You can also click `Create + Open in Function Editor` to view/edit the new functions immediately (See "Editing a function" for more details).
7.  The function is now ready to be used in your workflow and will also appear under the `Functions` tab on your Clay homepage.

**Create function from scratch:**

Creating a new custom function from scratch is available on paid plans, including Trial. Functions aren't available on the Free plan.

1.  From the homepage, click `Functions` in the sidebar.
2.  Click `New` in the top right. (If a menu appears, select `Function`.)
3.  The **Browse Clay managed functions** window opens. Click `Create from scratch` at the bottom left of the window.
4.  Clay creates a blank table function named "New Function" and opens it so you can edit it directly: rename it, and add inputs, outputs, and columns.

**Create a function by duplicating an existing one:** To make a second version of a function you already have (for example, the same enrichment logic with different formulas or a different destination), duplicate it instead of starting from scratch. See [How do I duplicate a function within my workspace?](#how-do-i-duplicate-a-function-within-my-workspace).

To install a prebuilt function maintained by Clay, see [Adding a managed function](https://university.clay.com/docs/managed-functions#adding-a-managed-function). The browse filter starts by showing functions that have yet to be added to your workspace.

## Calling a function from a table

1.  Open any table where you want to run the enrichment.
2.  Click `Tools` and select an option under `Functions`.
3.  In the configuration panel:
    -   **Search/Choose which function to run.**
    -   **Map your inputs** — connect the function's input fields to the corresponding columns in this table (e.g., map `Domain` in the function to the domain column in your table).
        -   You can also add a static value for an input (if a value is not changing for a function) by toggling the inputs mode button at the right of each input.
4.  Run the column. Clay spins up a background mini-table, runs every enrichment step, and returns the outputs to your table as a single column.

**Note:** All enrichment logic runs in a background mini-table invisible to you. Your main table stays clean — what used to be 20–50 enrichment columns becomes a single `Run Function` column.

## Editing a function

1.  On your Clay homepage, go to `Functions` and select the function you want to edit.
2.  Select `Edit function` in the top of the function's settings panel.
3.  While your function is in edit mode, you can safely modify and test your function. This is where users with edit access can save column **Run settings**, including **Auto-run**.
    -   You can click `Add test inputs` to:
        1.  Manually enter test data.
        2.  Select recent inputs to replay inputs received by your live function.
    -   Additionally you can select up to 50 archived rows from your live function and `Debug` in edit mode to help safely investigate in a running mode.
    -   **Inspecting out-of-date cells:** When a cell in Edit mode shows a clock icon (out of date), click it to open the **Cell details** panel. The panel shows a dependency graph — stale upstream cells appear in red and the selected cell appears in yellow. Click **Re-run these cells** to re-run those cells and their stale dependencies within the sandbox. Results appear in the sandbox only and do not persist to your live function or to any calling table.
    -   **Edit mode runs in a manual-run sandbox.** Table-level auto-run is intentionally off while you are in Edit mode, so that modifying and testing your function cannot trigger real side effects — such as external API writes or CRM updates. Column-level Auto-run settings on individual columns do not override this. When you manually rerun a column inside Edit mode, dependent downstream columns are skipped (shown as "Table auto-run is off") and keep their previous results, even if their run conditions evaluate to true. There is no setting inside the function UI to enable automatic dependent reruns in Edit mode — this behavior is by design. Automatic dependent reruns work as expected once the function is saved and invoked from a regular table with auto-run enabled.
    -   **Conditional-run previews ("Will run" / "Will not run") use values from when the panel opened.** The preview is evaluated in the browser and does not recalculate on re-renders — so time-varying expressions like `Date.now()` stay frozen at their value when you opened the panel. The preview also uses each column's display value rather than its full underlying value, which can differ for HTTP response and JSON columns. As a result, the preview can disagree with a live formula column evaluating the same condition. If the preview looks wrong, save the condition and test on real rows — the actual run results are the authoritative source.
    -   Note that no changes made here will apply to the live function until published.
4.  Once your changes are ready, click `Review changes` to view your pending changes and click `Publish to function` to apply your changes to your live function.

## Managing MCP access and credit budgets

When you enable functions for MCP (Model Context Protocol), admins can control who can access Clay from tools like ChatGPT and Claude, and set credit limits. You can set default budgets, override limits for specific users, monitor usage, and sync identities from Salesforce.

For a full walkthrough, see [MCP settings](https://university.clay.com/docs/mcp-settings).

## FAQs

### What plans are functions available on?

Functions is available on all paid plans at no additional cost, including paid legacy plans. Advanced capabilities such as MCP access are gated to higher tiers.

### Can I run a function that includes a phone number enrichment on a free or trial plan?

No. Phone number enrichments aren't available on free or trial plans, and that applies to functions too. If a function contains a phone number enrichment and your workspace is on a free or trial plan, the function won't run.

-   **In a table:** when you choose that function in a function column's configuration panel, Clay shows a **Paid plan required** notice that reads "Phone number enrichments need a paid plan." with an **Upgrade plan** button.
-   **In Browse Clay managed functions:** Clay-managed functions that include a phone number enrichment show a **Paid plan required** badge, and the same notice appears when you open one.
-   **Through the API or MCP:** running the function returns the same "Phone number enrichments need a paid plan." message with an upgrade link.

To run the function, upgrade to a paid plan, or remove the phone number enrichment from the function. Editing a Clay-managed function detaches it from Clay's updates — see [What happens when I try to edit a Clay-managed function?](#what-happens-when-i-try-to-edit-a-clay-managed-function).

### Does running a function cost extra credits?

No. Functions do not add their own credit or action cost. Credits are consumed by the individual enrichment actions inside the function (e.g., a profile lookup, an email waterfall step) and are attributed to the table where the function is called, not to the function itself. If a function only contains formula columns and no enrichment steps, it will cost zero credits. Estimated cost is visible in the function editor panel and also in the table where the function is referenced.

When a function contains a waterfall, the estimated cost shown (marked with a `~` prefix) is an **average** across all providers in the waterfall sequence — not a guaranteed per-row charge. The actual credit cost for each row depends on which provider in the waterfall resolves it: if an earlier, cheaper provider finds a result, that row costs less than the estimate; if the waterfall falls through to a later, more expensive provider, that row costs more. Hover over the estimated cost badge to see the maximum possible cost per row.

### Is there a row limit for functions?

A function's live view keeps up to **1,000 completed rows**. When archiving is enabled, completed rows that leave the live view are available for **30 days**. The function continues processing new rows and returning results to the calling table as older rows leave the live view. When the function is called from multiple tables, the live view allocates up to **50 rows per calling table** (prioritizing the most recently active tables first), with any remaining capacity filled by the globally newest rows. Rows that haven't completed — rows showing **Run stopped**, errored rows, and queued or in-progress rows — aren't removed, so the live view can show more than 1,000 rows in total.

To review completed rows that are no longer in the live view, click **View archive** in the function's footer, then click **Export full archive** in the archive table's toolbar to download them as a CSV. The function's row-retention setting isn't editable from the function itself; contact support if you need the function to keep more rows. See [Why does my function show fewer rows than the run count in "View run stats"?](#why-does-my-function-show-fewer-rows-than-the-run-count-in-view-run-stats) for details.

### Can I set up auto-delete on a function?

You don't need to set up auto-delete on a function, because functions already auto-delete. Every function is a passthrough table with auto-delete always turned on, so the **auto-delete icon** and **Enable auto-delete** option you see on regular tables aren't shown in functions. You don't need to configure anything for a function's rows to be cleaned up.

How function auto-delete works:

-   **Completed rows are removed automatically.** Once a row finishes and sends its data back to the calling table (or its run condition isn't met), it's eligible for removal. The function's live view keeps the **1,000 most recent completed rows**.
-   **Rows that haven't completed stay.** Rows showing **Run stopped**, errored rows, and queued or in-progress rows aren't removed.
-   **Removed rows are archived.** Click **View archive** in the function's footer, then **Export full archive** to download them as a CSV.

For more detail, see [Is there a row limit for functions?](#is-there-a-row-limit-for-functions) and [Why does my function show fewer rows than the run count in "View run stats"?](#why-does-my-function-show-fewer-rows-than-the-run-count-in-view-run-stats). To turn on auto-delete for a regular table, see [Auto-delete in tables](auto-delete.md).

### Why does my function show fewer rows than the run count in "View run stats"?

A function's **View run stats** chart and the function's row list measure different things, so their numbers don't match:

-   **View run stats** counts every run (execution) of the function in each time period.
-   **The function's row list** shows only the rows the function is currently keeping.

For example, a function that ran about 6,000 times in a period can show only about 1,900 rows in its list. This is expected: the row list isn't a log of every run, and completed rows that leave the list have already sent their results back to the calling table.

Functions are passthrough tables, so Clay cleans up the function's row list automatically:

-   **Completed rows are removed.** Once a row finishes and sends its data back to the calling table (or its run condition isn't met), it becomes eligible for removal. The function keeps the **1,000 most recent completed rows** and removes older ones.
-   **Rows that haven't completed stay.** Rows showing **Run stopped**, errored rows, and queued or in-progress rows aren't removed, and they're listed on top of the 1,000 completed rows.

For example, a function list showing 1,930 rows can be 1,000 recent completed rows plus 930 rows where **Send data back** was stopped.

**To view or download completed rows that were removed from a function:**

1.  Open the function from **Functions** on your Clay homepage.
2.  Click **View archive** in the function's footer, at the bottom of the screen. This opens the function's archive table.
3.  The archive shows up to **1,000 archived rows** at a time. Use the archive date filter to narrow the view. To search for a field value such as a company name or domain, click **Export full archive** in the toolbar and search the CSV. The export includes archived rows beyond the display limit.

Archived function rows are kept for **30 days** after they're removed from the function's row list. Archiving is turned on by default for new functions. If you don't see **View archive** in a function's footer, archiving isn't enabled for that function — contact support.

### Where can I find function results from the CLI, MCP, or API?

Open the table-backed function from **Functions** on the Clay homepage and look for the row from your call in its **Live** view. If the row has already moved out of the live view, check **View archive** when archiving is enabled. See [how function rows are retained and exported](#why-does-my-function-show-fewer-rows-than-the-run-count-in-view-run-stats).

### Why does "Go to row in function" say the function row has been archived?

When you click a cell in your table that was processed by a function and see **"The corresponding function row has been archived and is no longer available to view"** on the **Go to row in function** button, the intermediate processing record for that row has aged out of the function's Live view.

**Your results are not lost, and you do not need to re-run anything.** The function already ran successfully, wrote the output back to your calling table, and charged credits at the time of execution. The "archived" message means only that the drill-through record inside the function's own view is no longer accessible — not that the enrichment failed or that data is missing from your table.

This happens because the function's Live view retains at most 1,000 completed rows, with up to 50 rows allocated per calling table. On high-volume runs — or when the same function is called from many tables — earlier rows age out of that window as newer ones arrive.

To view historical rows that have aged out, click **View archive** in the function's footer. Archived rows are kept for 30 days, and you can download them as a CSV with **Export full archive** in the archive table's toolbar.

### How do I find which table a row in my function came from?

A function can be called from many tables, so each row in a function stores where it came from in an **Origin** object in its **Function inputs** column. Use the Origin to trace a function row back to the table and row that sent it, for example when something breaks.

**To open the source table and row from a function:**

1.  Open the function from **Functions** on your Clay homepage.
2.  Click the **Function inputs** cell on the row you want to trace. The **Cell details** panel opens on the right and shows the **Origin** object, including:
    -   **Table Id** (`t_...`): the table that called the function.
    -   **Field Id** (`f_...`): the function column in that table.
    -   **Record Id** (`r_...`): the row in that table that sent the data.
3.  Click **Go to row in origin table** at the top of the **Cell details** panel. The source table opens in a new tab, scrolled to that row with the row selected.

**Go to row in origin table** appears when the function was called directly from a table. If you don't see the button, you can still open the source table by adding its **Table Id** to your workspace URL: `https://app.clay.com/workspaces/<your workspace ID>/tables/<Table Id>`. Your workspace ID is the number after `/workspaces/` in your browser's address bar.

**To find the function column in the source table:** in the source table's toolbar, click the columns button (for example, **8/10 columns**), then paste the **Field Id** into the **Search for a column** box. Column search matches column names and exact column IDs, so the function column appears in the results.

**Searching by ID on the Clay homepage isn't supported.** The homepage **All files** search matches table, workbook, and folder names only, so pasting a **Table Id** there shows "No results found." Use the **Go to row in origin table** button or the workspace URL above instead.

### What's the difference between an input and a column in a function?

Inputs are the values that change from table to table — typically identifiers like a company domain, a person's full name, or a LinkedIn URL. You define them when saving the function, and map them when calling the function from a different table. Columns that aren't marked as inputs are fixed enrichment logic that runs the same way every time.

### Why can't I run/edit a function in "Live" mode directly?

Viewing a function in "Live" mode provides visibility to current/past function runs and mainly serves as an "audit log" of data processing. Once run, rows are effectively archived and cannot be modified from within the function itself.

-   If you want to edit/test your function logic, click `Edit function` to safely change, test, and publish your changes.
-   If you want to re-run past rows in a function, re-run the function column/cells in the origin table that called the function itself. This will generate a new row in your function which will be automatically run on the latest configurations.

### How do I re-run function rows that stopped when I ran out of credits?

Once your workspace has enough [data credits](actions-data-credits.md), open the calling table. Filter or select the affected rows, then re-run their cells in the function column. Start with a small batch if you want to check the result and credit use before re-running the rest.

Each re-run starts a fresh invocation on the published configuration. It can run paid enrichment steps again and use more credits.

### How do I avoid re-running contacts through a function they've already been processed by?

You cannot look up directly into a function's background table — the **Lookup single row** action only shows regular Clay tables in its "Table to search" dropdown, and function tables don't appear there. A function's result lives in the function column of whichever table called it, so that's the table you look up against.

**Recommended pattern — use a master table as your source of truth:**

1. **Keep (or create) one master table** where contacts are enriched by the function. The function column in that table holds each contact's result.
2. **In the table you're working from**, add a **Lookup single row** column:
   - **Table to search** → your master table
   - **Target column** → the identifier column (email or LinkedIn URL)
   - **Row value** → the matching identifier from the current row
3. If the lookup finds a match, **pull the function's output into a dedicated column**: click the returned value in the lookup result → **Create column for it**. That's the contact's existing result — no re-run needed.
4. **Gate the function column** with a [conditional run](conditional-runs.md): set **Only run if** the lookup result is empty. Contacts already in the master table are skipped automatically; only genuinely new contacts are processed.

**If the same contact may arrive through multiple tables**, add a **Send Table Data** column that pushes each newly enriched row's identifier and function result into the master table after the function runs. This keeps the master table as a cumulative log that any table can check via Lookup.

### Can functions call other functions?

Yes. Functions can be nested — a function can call another function as part of its enrichment sequence, letting you compose complex workflows from smaller, validated building blocks.

To use a table function's outputs in a standalone workflow, start in Workflows. Add a **Table function** step and map its outputs into later steps. Clay blocks adding a new **Run workflow** column to a table function when the column targets a standalone workflow. See [Functions in Workflows](workflows.md#function).

### Can I call a Workflow Function from a table?

Yes, in workspaces where workflow functions are enabled. Workflow functions aren't enabled in every workspace yet — if you don't see them, contact support. A Workflow Function (a function built in Clay Workflows) can be called from a table column as well as from inside another workflow:

-   **From a table:** when you add a column, search for the workflow function by name, or choose it in a **Run workflow** column. Then map your table's columns to the workflow function's inputs. Only published workflow functions can be called from a table.
-   **From a workflow:** add it as a step (it's labeled **Workflow function** in the step picker).

A table column that calls a workflow function is pinned to the published version you selected when you set up the column. Publishing a new version of the workflow function doesn't change which version that column runs.

A workflow function column can't be started from inside a workflow run. If it is, the column fails with the error `Workflow function columns require a published version and must be started outside a workflow run.`

Table functions, which are the table-based functions described on this page, can be called from both tables and workflows:

-   **From a table:** click `Tools` and select an option under `Functions`. See [Calling a function from a table](#calling-a-function-from-a-table).
-   **From a workflow:** add a **Table function** step.

If workflow functions aren't enabled in your workspace and you need the same logic in both tables and workflows, build it as a table function.

For CLI capabilities, see [Editing functions through the Clay CLI](clay-api-cli.md#can-i-edit-a-function-through-the-clay-cli).

### What happens if I edit a function while it's running in a production table?

While in edit mode, your function continues to process inputs it receives from production tables. When you publish an edit to your function, the changes apply to all inflight and future rows that the function processes. Note that you can pause your function before publishing changes to ensure that inflight rows are applied with the changes.

### How are functions different from column templates?

Column templates are saved configurations for a single column that you apply manually to new tables — they're useful for one-off enrichments but aren't synced across your workspace. Functions are live, centrally managed workflows: edit the function once and every table calling it updates automatically. Functions also run as single columns in your main table, reducing potential column-limit constraints from your workflows.

### What happened to column group templates?

Column group templates are deprecated — functions have replaced them. Templates could only be used in tables, while functions store the same reusable logic but can be called from multiple surfaces and add capabilities like permission handling and observability. The **Save as template** option in the column right-click menu has been replaced by **Save as function**.

If you have existing column group templates, you can convert each one to a function using a guided migration workflow: open the template's configuration panel (by applying the template, or via their settings in the enrichment panel or Command Center) and click the migration button in the notice at the top. See [Column group templates](column-group-templates.md) for details.

### Is there version history for functions?

No, table functions don't currently have a version history. Workflow functions (functions built in Clay Workflows) do have versions: each workflow that calls a workflow function can follow the `Latest` published version or be pinned to a specific version. See [Workflow functions](https://university.clay.com/docs/workflows#workflow-functions).

### What is the main use case for functions?

Functions eliminate duplicate work when you need the same workflow in multiple tables. Build your logic once as a function, then reference it anywhere — no more copying enrichment sequences table by table. Common examples include qualification and routing workflows, or repeatable enrichment sequences like "get firmographics from domain."

### Does saving columns as a function rerun those columns and consume credits?

No. Saving columns as a function preserves the existing data without rerunning the enrichments. You won't be charged credits twice.

### Do run conditions carry over when I save columns as a function?

Yes. When you save columns as a function using **Save as function** from the right-click menu, run conditions on the original columns are automatically carried over to the new function. Clay copies the run condition formulas and remaps formula references to the new function context — so the columns inside the function will have the same run conditions as they had in your original table.

**One edge case to be aware of:** If a run condition references a column that was not included in the function and is not wired as a function input, that reference is carried over verbatim but will point to the original table's field ID — which doesn't exist inside the function. In that situation the run condition needs to be updated manually. To access column settings inside a function: open the function in edit mode (click **Live function** → **Edit draft** from the function's live view, or **Edit function** from the settings panel), then click the column header and select **View column** to open the settings panel on the right.

### Can I set a run condition on a function so it only runs when a column is populated?

Yes. You set the run condition on the **function column in the table that calls the function**, not on the function itself. A function column has the same **Run settings** as any other enrichment column, so you can make a function run only on rows where another column has a value. For example, you can make an "Enrich Management Contact" function run only when the "Management Contact 2" column is populated.

To add a run condition to a function column:

1.  In the table that calls the function, click the function column header → **Edit column**.
2.  Scroll to **Run settings** and check **Add run condition** ("Only run if this formula resolves to true").
3.  Enter the condition. Type `/` to reference the column, for example `/Management Contact 2 is not empty`. See [Conditional runs](conditional-runs.md) for formula tips.
4.  Click **Save**.

Rows where the condition isn't met show **"Run condition not met"** in the function column, and those rows aren't sent to the function, so they use no credits.

**Functions don't have a run condition at the function level.** The function's own settings panel has no run condition that applies everywhere the function is used. If you call the same function from several tables, add the run condition to the function column in each of those tables. The columns *inside* a function can also have their own run conditions, which you edit in the function's edit mode. These control which steps run within the function for each input it receives.

### What happened to my original columns and prompts after I used "Replace columns with function"?

When you check **Replace columns with function** during function creation, Clay doesn't delete your original columns — it moves them inside the function. All column configurations, AI prompts, enrichment settings, and run conditions are preserved intact inside the function's internal table.

**To view and copy your original prompts:**

1.  In your table, click the function column's header (for example, "Enrich with all columns for…").
2.  Select **Edit function** to open the function editor.
3.  Your original columns appear inside the function exactly as they were — click any column header to see its full configuration, prompt text, and settings. From here you can copy any prompt out to reuse elsewhere.

To see the copied output values for a row, click its cell in the new function column and open **Cell details**. The values appear under their output field names.

**To restore the original separate columns:**

There's no one-click way to split a function back into standalone columns. If you need the original column layout back, use [table version history](table-versions.md):

1.  In your table, click **History** (bottom-right corner) → **All configuration versions**.
2.  Find a version taken before you created the function.
3.  Click **Restore Configuration** and confirm.

Restoring removes the function column (which was added after the snapshot) and brings back your original columns with their configurations. Note that table versioning restores **structure and configuration only** — cell value data is not affected by a version restore. See [Table versions](table-versions.md) for full details on what changes.

### Can I use a function someone else on my team built?

Yes. All workspace functions are available to use in your tables — no special permissions needed. Use them as-is, duplicate and modify for your needs, or request edit access from the owner to collaborate directly.

### What is the difference between editing a function and pausing a function?

**Editing** enters a sandbox mode where you can make changes while the function continues running live. Your edits only take effect when you publish them.

**Pausing** prevents the function from accepting new rows into its processing queue. Rows already queued or in progress before you paused will still run to completion. Click **Resume** from the function's ellipsis (⋯) menu to re-enable the function. Use Pause when you need to gate new work without disrupting rows already in flight — for example, while updating an API key or fixing a configuration error.

### What is the difference between pausing a function and stopping a function?

**Pause** prevents new rows from entering the function's processing queue. Rows already queued or actively running will continue to completion. Click **Resume** from the function's ellipsis (⋯) menu when you're ready to accept new rows again.

**Stop** attempts to cancel both actively running rows and rows already waiting in the queue. Allow a few minutes for the cancellation to fully take effect.

Use **Pause** when you want to temporarily suspend new work (for example, while fixing a configuration error) without discarding rows already in flight. Use **Stop** when you need to halt all processing — rows that were queued will be cancelled and would need to be re-triggered manually.

### If I edit a function while it's live, will rows that already ran show as stale?

No. Previously processed rows remain unchanged and won't be marked as stale. Only new rows processed after you publish your changes will use the updated logic.

### Do changes to a function apply to rows that have already run?

No. Changes to a function don't backfill — they won't reapply to rows that have already been processed. Past outputs stay exactly as they were. Only rows that run after you publish your changes will use the new version of the function.

To apply the updated logic to a row that already ran, re-run that row's function column in the calling table. This dispatches a fresh invocation against the current function configuration.

### Why is a new function column filled in while editing, but empty after I exit edit mode?

When you add a new column to a function (for example, a second AI column like **Industry**), it can look populated in edit mode but empty in the live function after you click **Exit edit mode**. Nothing is broken. You're looking at two different sets of rows:

-   **In edit mode**, the rows are sandbox test rows. Rows copied from your live function show as **Row (copy)** in the **Function inputs** column. They run on your draft configuration, so the new column fills in. Results on these test rows stay in the sandbox and are never sent back to your calling table.
-   **In the live function**, the rows are the real runs your function already processed. Publishing a new column adds it to the live function but doesn't run it on rows that already exist there. On those rows, the new column stays empty and nothing new is sent back to the calling table.

If **Review changes** shows "This function has no unpublished changes," your new column is already published. Rows the function receives from now on run every column, including the new one.

**To fill in the new column for rows that already ran:**

1.  Open the calling table, which is the table where the function column lives.
2.  Select the affected rows and re-run the function column for them.
3.  Each re-run sends a fresh row to the function. The new row runs on the published configuration, including the new column, and **Send data back** returns the new value to your calling table.

You can't re-run past rows from inside the live function itself. See [Why can't I run/edit a function in "Live" mode directly?](#why-cant-i-runedit-a-function-in-live-mode-directly).

### What columns should I include when building a function?

Include action columns (enrichments, Claygents, waterfalls) — not static input columns like company name or domain. Action columns contain the reusable logic you want to apply across tables.

Remember: every column you include becomes a required input. More columns mean more inputs users must provide when calling the function.

### How do I save a waterfall as a function, and why do I see "Function inputs must be unique"?

**Saving a waterfall as a function:**

The correct method is to right-click the **final waterfall output (merge) column** — the combined result column at the end of the waterfall group — and choose **Save as function** from the column dropdown. Individual waterfall step columns (the per-provider sub-columns) do not expose "Save as function" by design. Only the merge column does.

Selecting just the merge column captures the full waterfall sequence — every provider step, run condition, and validation step — and packages it into the function. You do not need to include the individual step columns separately.

**"Function inputs must be unique" error:**

This error means two or more inputs in the "Save as function" dialog share the same name. Clay auto-generates a unique name for each input when you open the dialog, but if you manually rename an input to match another already in the list, the validation fails.

To fix it: review the input names in the dialog, make sure each one is unique, and then click **Create**.

### How do I get specific Claygent output fields as separate columns inside my function?

When a Claygent or Use AI column runs inside a function, all its output fields are stored together inside the result cell as a structured object — they don't automatically appear as standalone columns you can select in the "Send data back" checklist. To promote individual output fields into their own columns:

1.  Open the function in edit mode (from your Clay homepage → **Functions**, click **Edit function**).
2.  Click any populated cell in the Claygent or Use AI column to open the **Cell details** panel on the right.
3.  Hover over the specific output field you want to add (for example, **Agency Name** or **Buying Model**).
4.  Click **Add to column** — this creates a standalone basic column for that field in the function table.
5.  Repeat for each output field you want to expose.
6.  Click **Review changes**, then click **Publish to function**.

After publishing, each promoted field appears as its own column in the function and is listed in the **"Choose output data to send"** checklist. Check those columns there to have them returned to the calling table and included in any export. See [How do I configure which columns are returned from my function to the calling table?](#how-do-i-configure-which-columns-are-returned-from-my-function-to-the-calling-table) for the next step.

### How do I configure which columns are returned from my function to the calling table?

Every function includes a built-in **"Send data back"** column — the final step that controls what data is returned to the table calling the function. Opening that column's settings reveals a **Configure** section with a **"Choose output data to send"** checklist. Only columns that are checked will be sent back to the calling table; unchecked columns are not returned, even if they contain data.

**To access and configure this setting:**

1.  Open the function in edit mode (from your Clay homepage → **Functions**, or click the function column in your table and select **Edit function**).
2.  In the function editor, locate the **"Send data back"** column — the last column in the function.
3.  Click its column header to open the settings panel.
4.  Under **Configure → Choose output data to send**, you'll see a checklist labeled **"Selected columns (N of M)"** listing the function's columns.
5.  Check each column whose values you want returned to the calling table.
6.  Click **Review changes**, then click **Publish to function** to apply.

If a column's data is not appearing in the calling table, check whether that column is selected here — it may exist in the function but be unchecked in this list. Publishing an output change applies it to future runs. To return the field for rows that already ran, re-run their function cells in the calling table. A fresh run can use additional credits.

### Why does my function output a field like "Website (2)", and how do I get that value into my "Website" column?

A function's output fields are named after the columns inside the function. Column names in a Clay table must be unique, so when a column is added to the function with a name that's already taken — for example, a second **Website** column extracted from another enrichment — Clay automatically names it **Website (2)**. Both columns then show up in the function's output (and in the **Cell details** panel in your calling table) under those names: one called **Website** and one called **Website (2)**, which may hold the value you actually want. The **"Choose output data to send"** checklist doesn't let you rename an output; each output uses its function column's name.

To put the **Website (2)** value into an existing **Website** column in your calling table:

1.  In the calling table, click any populated cell in the function column to open the **Cell details** panel.
2.  Hover over the **Website (2)** field.
3.  Click **Add to column**, then under **Map to an existing column**, select your **Website** column.

What happens to the destination column depends on what's already in it:

-   **The Website column already has a formula:** Clay keeps the existing formula and adds the function's **Website (2)** value as a fallback. Rows keep their current value and only use **Website (2)** when the existing formula returns nothing.
-   **The Website column holds manually entered or imported data (no formula):** Clay shows a **Data overwrite** warning — "Mapping to this destination column will overwrite all of its existing data. This action cannot be undone." If you need to keep that data, add **Website (2)** as a new column instead of mapping it.

For details, see [Map child columns to an existing column](table-columns-overview.md#map-child-columns-to-an-existing-column).

### Why doesn't my function send back large outputs that show "Cell data size exceeds limit (8 kB)"?

Functions follow Clay's standard cell size limits: formula, text, and other basic columns hold up to **8 kB** per cell, while action columns — such as enrichments, **Run workflow**, and the function's own **"Send data back"** column — hold up to **200 kB** per cell. See [Manage cell data](manage-cell-data.md) for the full list of limits.

If a formula or text column inside your function goes over 8 kB — for example, a `Csv` column that pulls a large CSV string out of a Clay Workflow's output — that cell shows **"Cell data size exceeds limit (8 kB)"** and its value isn't saved. The **"Send data back"** column can still show **"Data sent successfully"** for that row, but the value it returns for the oversized column is empty. The calling table — or an AI agent (such as Claude) calling the function over MCP — doesn't receive the data.

**Fix: send the field directly from the action column with Additional outputs.** Instead of returning the oversized formula column, return the field straight from the action column that produced it:

1.  Open the function in edit mode (from your Clay homepage → **Functions**, then click **Edit function**).
2.  In the function's settings panel, go to the **Outputs** section.
3.  Under **Additional outputs**, click **Add field** and use the field picker to select the specific field inside the action column's output — for example, the `Csv` field inside your **Run workflow** column.
4.  Click **Review changes**, then click **Publish to function** (or **Publish** if the function has never been published).

Because the value is read from the action column's stored output, it isn't subject to the 8 kB formula-column limit. The total data sent back for each row must still fit within the **200 kB** limit of the "Send data back" column. If your output can exceed 200 kB, return only the fields your calling table or agent actually needs — see [Why does my function's "Send data back" column show "Cell data size exceeds limit (200 kB)"?](#why-does-my-functions-send-data-back-column-show-cell-data-size-exceeds-limit-200-kb).

### Why does my function's "Send data back" column show "Cell data size exceeds limit (200 kB)"?

A function's **"Send data back"** column is an action column, so each of its cells holds up to **200 kB**. Everything checked under **Configure → Choose output data to send** is returned together in that one "Send data back" cell for the row. When the combined data for a row is larger than 200 kB, the "Send data back" cell shows **"Cell data size exceeds limit (200 kB)"**, the data isn't saved, and the calling table doesn't receive the function's output for that row. Rows with smaller outputs still send their data back normally.

This 200 kB cell size limit is fixed and applies on every plan; it can't be raised. Splitting your outputs across more columns inside the function doesn't help, because all the selected outputs still come back in the same "Send data back" cell.

Function outputs usually go over 200 kB for one of these reasons:

-   **The same large data is sent back more than once.** For example, a jobs list from a job-postings enrichment (such as **Find jobs** or **Find Active Job Openings**) is checked as an output and a copy of the same list (such as a **Jobs 2** column) is checked too, so the size doubles.
-   **An enrichment returns many items with lots of detail.** Job-postings enrichments return one entry per job, and each entry can include a full company profile, so companies with many openings produce very large outputs. The enrichment column itself is also an action column with a 200 kB limit, so on some rows the enrichment can go over the limit on its own.

**To fix "Cell data size exceeds limit (200 kB)" on "Send data back":**

1.  Open the function in edit mode (from your Clay homepage → **Functions**, then click **Edit function**).
2.  Click the **"Send data back"** column header to open its settings.
3.  Under **Configure → Choose output data to send**, uncheck any duplicate columns and any columns your calling table doesn't need.
4.  If an enrichment inside the function returns a list, lower the number of results it returns (for example, the result limit on a job-postings enrichment) so each row's output is smaller.
5.  Click **Publish Changes**.
6.  Rerun the enrichment on the affected rows, then rerun **"Send data back"** (or rerun the function column for those rows in the calling table). The calling table updates once the data comes back.

For the other cell size limits in Clay, see [Manage cell data](manage-cell-data.md).

### Why doesn't my function output appear in the formula column's `/` field picker?

When you type `/` in a formula column to reference another column, Clay scans the first **100 rows** of the table to determine which column outputs are available. If your function column has no populated results in those first 100 rows — for example, because the function has only run on rows further down the table — its outputs won't appear in the picker even if they're correctly configured.

**To fix this:**

1.  Confirm the output is selected in your function's **"Choose output data to send"** checklist (see the FAQ above). If the column isn't checked there, no data will return regardless.
2.  Run the function on at least a few rows so that output values are populated.
3.  If those populated rows fall past row 100 in the table, sort the table by any populated column (for example, a domain or name column) to bring rows with function results to the top.
4.  Re-open the formula column and type `/` — the function outputs should now be discoverable.

### Why aren't fields from a row input available in the "Choose output data to send" checklist?

When you configure a function input as a **"Rows from..."** input (passing an entire row), that row is stored as a source field inside the function. Source fields are excluded from the **"Choose output data to send"** checklist — only the function's top-level data columns (enrichment results, formula columns, and other data columns) appear there.

To return a value that comes in through a row input as function output:

-   **Create a formula column inside the function** that extracts the specific value you need from the row input. That formula column will appear in the "Choose output data to send" checklist as a selectable output.
-   **Or, map individual column values as inputs instead of passing the whole row.** In the function's input configuration, map each specific value you need as a separate named input — those values are then directly accessible in the function's columns and can be selected as outputs.

### How do I return a single output field when two enrichment columns each cover the same data but only one runs per row?

If your function uses two enrichment columns that cover the same data (e.g., two person enrichment providers where only one runs per row based on a run condition), the "Send data back" step maps column values by reference — it does not accept inline formulas to merge or transform values within the step itself.

The workaround is to create a **formula column** (Merge columns) inside your function that coalesces the two enrichment columns, then use that formula column as the output:

1.  Add a **Merge columns** column inside your function. Use the `||` operator to pick whichever enrichment is populated:

    `{{Enrichment A}}?.person || {{Enrichment B}}?.person`

2.  Give the column a clear name (e.g., `Merged Person Data`).

3.  In your function's "Send data back" step, select `Merged Person Data` as the output. Your caller table receives one field instead of two.

**Note:** Formula columns store their result as **text**. If you're coalescing JSON objects, the output will be a serialized string. To make this explicit, wrap with `JSON.stringify`:

`JSON.stringify({{Enrichment A}}?.person || {{Enrichment B}}?.person || null)`

To access the object's sub-keys downstream, parse it back with `JSON.parse({{Merged Person Data}})`.

### How do I merge multiple list outputs from different enrichment columns into one combined list?

If your function has several enrichment columns that each return a list of items — for example, multiple Claygent columns that each find contacts in a different industry segment — each column's output lands in the calling table as a separate field. By default, you'd need one **Send row for each item in a list** action per output column.

To reduce this to a single **Send table data** action that covers all columns at once, use formula mode in the list input to concatenate the arrays:

1.  In the calling table, add or open your **Send table data** column.
2.  Choose **Send row for each item in a list**.
3.  In the list input field, click the **gear icon** on the right and select **Formula** (instead of "Text with Tokens").
4.  Enter a formula that concatenates all of the function's list outputs using `.concat()`:

    `({{Run Function}}?.Claygent1?.contacts || []).concat({{Run Function}}?.Claygent2?.contacts || [], {{Run Function}}?.Claygent3?.contacts || [])`

    Replace `Claygent1`, `Claygent2`, etc. with the actual field names your function returns, and replace `contacts` with the sub-field that holds the list items within each output.

5.  Save the column. Clay iterates over the merged list and writes each item as a row in the destination table.

**Why this is needed:** Referencing multiple list-valued outputs side by side without a formula does not merge them — Clay receives separate arrays rather than a single list, and the column will fail at runtime with a list error. The `.concat()` formula produces one unified array from all the sources.

### What does "Awaiting Callback" mean on a function column?

When you call a function from a table, that column shows **Awaiting Callback** while the calling table waits for the function to finish processing and return results. The status resolves once the function's **"Send data back"** column runs successfully and sends results back.

If the **"Send data back"** column has a **run condition** that is not met for a particular row, the function will not return data for that row. The calling table's cell will remain in **"Awaiting Callback"** until a 24-hour timeout expires, at which point it resolves to an error state. Downstream columns in the calling table that depend on the function output will not run until the cell resolves — those cells display **"Waiting for another column to finish"** while they wait.

**To check and fix a run condition on "Send data back":**

If multiple rows are stuck and the function appears to have run (you can see values or "has no results" statuses in the enrichment columns inside the function), a restrictive **"Only run if..."** condition on the **"Send data back"** column is likely the cause. To fix it:

1.  Open the function in edit mode (from your Clay homepage → **Functions**, or click the function column in your table and select **Edit function**).
2.  Locate the **"Send data back"** column — the last column in the function.
3.  Click the column header to open its settings, then check whether an **"Only run if..."** run condition is set.
4.  If the condition requires a specific enrichment field to have a value, rows where that enrichment returned nothing will never trigger the callback — leaving the calling table stuck until the 24-hour timeout.
5.  Remove the run condition, or loosen it so **"Send data back"** runs for every row — including rows where the enrichment returned nothing. Sending back an empty result still resolves the calling table's "Awaiting Callback" status immediately.
6.  Click **Review changes**, then click **Publish to function** to apply.

After fixing the condition, re-run the stuck rows in the calling table (see "To re-run rows stuck in Awaiting Callback" below).

**To re-run rows stuck in Awaiting Callback:**

Go back to the origin table and re-run the function column for those rows. Each row's pass through a function is a one-way trip — you cannot re-trigger processing from within the function itself. Re-running the function cell in the origin table dispatches a fresh invocation that runs on the latest function configuration.

There is no per-row force-stop for cells in Awaiting Callback. To halt all processing immediately, you can pause the entire function — but this stops all rows, not just the stuck ones. Paused rows will resume when you unpause.

**To prevent downstream columns from waiting:**

-   Add a **run condition** on downstream columns in the calling table so they only run once the function column has returned a value (e.g., only run if `{{Function Column}}` is not empty).
-   Use `Clay.getCellStatus({{field_name}})` in a formula column to check the function column's status, then use that formula as a run condition on dependent columns.

### Why does Send data back say the data was already sent?

**Data already sent successfully, cannot send again** usually means the **Send data back** cell no longer has a pending callback for that invocation. Check the function cell in the calling table for the result. If you need a fresh result, re-run that cell to start a new invocation.

### My enrichment data appears missing after a function ran against those columns — where did it go?

The data hasn't been deleted. When a function column runs, it receives data from any Claygent or enrichment columns wired as its inputs, processes it, and stores the results in the **function result column** in your main table. The original Claygent or enrichment column cells may appear empty or replaced — the processed data now lives in the function result column.

To find your data:

1.  **Filter the function column by "has results."** Click the filter button in the table toolbar, select the function column as the field, and choose **has results** from the status dropdown. This surfaces every row where the function ran and returned data successfully.
2.  **Click into any row marked success** to open the cell details panel on the right, where you can see the full data the function returned for that row.
3.  **Adjust what data comes back to your table.** Click the function column header to open its settings. Under **Configure → Choose output data to send**, check or uncheck which fields are returned to your main table. After saving, re-run the function on those rows for the changes to take effect.

Other useful column status filters you can apply to any function or enrichment column: **has no results** (ran but returned nothing), **has not run** (not yet processed), **is queued** (waiting to be processed), **is retrying** (a retry is in progress), and **is awaiting callback** (waiting for the function to finish and return results).

### Can I share a function with someone outside my workspace, or copy a function to another workspace?

Yes. To share a function with another workspace, or to duplicate a function from one workspace to another, use the **Share as template** toggle in the function's settings panel to generate a shareable link. Anyone with the link can create a copy of the function in their own workspace.

You need edit access to the function to see the **Share as template** option. The destination workspace must be on a plan that includes Functions (Functions aren't available on the Free plan).

**To generate and share the function link:**

1.  Open the function from your Clay homepage. Make sure you are **not** in edit mode — the Share as template section is only visible when viewing a function live, not while editing it. If you see an edit-mode banner, click **Exit edit mode** first.
2.  Open the function's settings panel by clicking **Details** in the function toolbar. **Details** is available both on the function table and on the function's run stats page (the page with the **View runs** button).
3.  In the settings panel on the right, scroll down to the **Share as template** section (a collapsible panel near the bottom of the settings panel).
4.  Toggle on **Share as template**. A shareable link is generated automatically — copy it from the **Template link** field. To restrict who can open the link, add addresses under **Share with specific email(s)**; leave it blank to let anyone with the link open it.
5.  Send the link to whoever needs the function, or open it yourself while signed into the destination workspace.
6.  When the link opens, Clay shows a preview of the function. Click **Create function using template**, choose the destination in the **Workspace** dropdown, and confirm to create the copy.

The copy is fully independent of the original. Any changes you make to the original function after sharing do not sync to the copy — each workspace's version is maintained separately.

If the function contains a **Run workflow** column, it can't be copied to another workspace. Clay shows: *This table has a "Run workflow" column, and workflows can't be copied to another workspace yet. Remove the "Run workflow" column from the original table and try again.*

### How do I duplicate a function within my workspace?

To duplicate a function, open the function from your Clay homepage or directly in the function editor, then click the function name at the top. In the dropdown that appears, select **Duplicate function**. Clay creates a new, independent copy in the same workspace — you can rename it and modify it freely without affecting the original.

To start from a Clay-managed function you haven't added to your workspace, select it in **Browse Clay managed functions** and click **Duplicate as custom**.

### Can a function be enabled for MCP tools like ChatGPT, Claude, or Glean?

Yes. To enable a function for MCP tools like ChatGPT, Claude, or Glean, open the function's settings and check `Users` in the `Integrations` section, then set a `Routine name` and `Description`. If your reps have the **Sales Rep** permission type, also check `Sales rep` under `Roles`. For setup instructions, see [MCP settings](https://university.clay.com/docs/mcp-settings#enabling-a-function-or-workflow-for-mcp).

### Can I call a function programmatically via the API?

Yes — currently in beta. Clay's public API lets you invoke a function against input data without opening the app, making it useful for agent workflows, CI pipelines, and system-to-system integrations. To get access, contact your GTM engineer or [our team](https://www.clay.com/contact-form) to have the public API beta enabled for your workspace.

**Finding your function's Routine ID:**

Each function has a unique **Routine ID** (format: `function:t_...`) that identifies it in API calls. The Routine ID appears in the **Integrations** section of the function's settings panel — but this section is only visible when you are **not** in edit mode.

To enable API access and find your Routine ID:

1.  Go to **Functions** on your Clay homepage and open the function.
2.  If you see an "Editing function" toolbar or an orange banner reading "Changes in Edit Mode will not go live until you review and publish," click **Exit edit mode** at the bottom of the editor.
3.  In the settings panel on the right, scroll to the **Integrations** section.
4.  In **Integrations**, select `Users` to expose the function through the Clay public API, CLI, and MCP.
5.  Copy the **Routine ID** — it has the format `function:t_...`. Use this as `{routine_id}` in API calls.

**Calling the function via API:**

Once you have your Routine ID and a [workspace-scoped API key](https://developers.clay.com/public-api/authentication), send a POST request:

`POST https://api.clay.com/public/v0/routines/{routine_id}/run`

Set the header `clay-api-key: YOUR_API_KEY`. The request body is a JSON object with an `items` array — each item has an `id` (any string you assign, for tracking) and an `inputs` object whose keys match the function's declared input names:

```json
{
  "items": [
    {
      "id": "person-1",
      "inputs": {
        "full_name": "Ada Lovelace",
        "domain": "example.com"
      }
    }
  ]
}
```

Clay returns a run ID immediately — poll `GET /routines/run/{run_id}/results` to retrieve results. For the full API reference, see [developers.clay.com/routines/api](https://developers.clay.com/routines/api).

**Required inputs must be non-blank.** Passing an empty string (`""`), whitespace-only value, or `null` for a required input is treated the same as omitting the key entirely.

-   **Inline run:** returns `400` naming the offending field. No items are processed.
-   **Batch run:** if any row has a blank required input, the entire batch returns `validation_failed` (with the line number, field, and message for each invalid row) — no rows in the batch dispatch. Fix the data or make the input optional before retrying.

To allow a field to have no value, make the input optional — see [How do I make a function input optional?](#how-do-i-make-a-function-input-optional).

To query records in regular Clay tables, see [structured table queries](clay-api-cli.md#can-i-query-a-table-function-with-structured-table-queries).

For rate limits, batch sizes, and concurrency limits, see [What are the concurrency and rate limits when calling a function via the API?](#what-are-the-concurrency-and-rate-limits-when-calling-a-function-via-the-api).

### What are the concurrency and rate limits when calling a function via the API?

When you call a Clay function from an external system through the public API, throughput is limited at the workspace level, not per function or per API key. These function API limits are the same for every paid plan, and there's no per-workspace setting to raise them. The limits are:

-   **Rate limit:** 300 requests per minute across all public API endpoints in your workspace, with short bursts of up to 30 requests. Polling for results counts toward this limit. If you exceed it, the API returns a `429` error with a `Retry-After` header (at least 5 seconds) — wait that long before retrying.
-   **Inline run (single request):** Up to 100 items per call. Submit your items as a JSON array and Clay returns results asynchronously — poll the run ID to retrieve them.
-   **File upload batch:** Up to 100,000 items per batch. Upload a JSONL file, start the batch run, then poll for a downloadable results file when processing is complete.
-   **Concurrent batch runs:** Up to 20 file upload batch runs can be in progress at once per workspace. If 20 batches are already running, starting another returns a `429` error: *"Workspace has 20 batch runs in progress (limit 20). Wait for one to finish before starting another."* A batch stops counting toward the limit once it completes or fails. Wait for an in-progress batch to finish, then start the next one. Inline runs don't count toward this limit.

**Note:** Function processing speed via the API is subject to workspace-level throttling. If you upload several large batches at once, expect slower completion rates as Clay distributes the workload across your workspace.

### How can I limit who can edit my functions?

1.  Click on the function.
2.  In the function's settings panel, scroll to the bottom to find `Access permissions`.
3.  Set it to `Admins and invited collaborators only` to restrict editing permissions to workspace admins and specific collaborators you invite.

### How do I debug specific rows while editing a function?

![](https://cdn.prod.website-files.com/687e604972375496b891fe58/69debe23823b4f78eeda763e_Functions%20Notion%20\(1\).webp)

You can test your function changes against real-world inputs by debugging selected rows:

1.  Open your function and click `Edit function`.
2.  Select one or more rows from your function table (including archived rows).
3.  Right-click on the selected rows and choose `Debug selected rows in edit mode`.
4.  The selected rows will run through your function using your current edits, allowing you to see how your changes affect specific inputs.
5.  Review the results to validate your changes before publishing.

This is especially useful when you want to test edge cases or troubleshoot specific inputs that previously failed or produced unexpected results.

### How do I make a function input optional?

When you create a function — including from a table that contains a Claygent step — all inputs default to required. This happens regardless of how the inputs are configured inside the source Claygent; the required/optional setting lives at the function level and must be set independently.

Each function input has a **Required input** setting. When this is enabled and no value is provided for that input on a given row, the row will not run — you'll see a "Missing required inputs" error on that cell.

To make an input optional:

1.  From your Clay homepage, click **Functions** and open the function you want to change.
2.  Click **Edit function** in the settings panel.
3.  In the inputs list, find the input you want to make optional and toggle off its **Required input** setting.
4.  Click **Review changes**, then click **Publish to function** to apply.

After this change, rows that don't have a value for that input will still run — they'll pass an empty value for that field instead of being skipped.

### Why do I see "please select a valid value" on a function input, and how do I fix it?

This error means a column reference in your function's input mapping has become stale. The most common cause is that a column in the source table was renamed or deleted after the function was set up — Clay loses the connection to that column ID even though the input mapping still appears configured.

To fix it:

1.  Open the affected function column in the table where the function is called.
2.  Click the **X** next to any input field showing the "please select a valid value" error to remove the broken mapping.
3.  Re-select the correct source column from the dropdown.
4.  Save the column.

If you haven't renamed or deleted any columns recently, the reference may have become stale after a table update — the remap will resolve it either way.

### Why does my function return "no inputs could be resolved" when Claude (or another AI tool) passes an email value?

If your function has an input whose **Semantic type** is **Email**, Clay validates that the value must be a plain email address string (e.g., `jane@example.com`). When an AI tool like Claude maps a value that arrives wrapped in an object — for example, `{"Work Email": "jane@example.com"}` instead of just `"jane@example.com"` — every contact fails the check. When all contacts fail, the function returns the error **"no inputs could be resolved."**

**Why this happens:** When a function input is created from an existing column, Clay automatically copies that column's semantic type. An email-type column produces an input with the **Email** semantic type, which enforces email-format validation on every value passed to it. The semantic type is shown in the **Edit input** panel (look for the `@` icon next to the input in the inputs list). It is set automatically and is read-only — you cannot change the semantic type of an existing input through the UI.

**How to fix it:**

1.  Open the function and click **Enter edit mode**.
2.  Click **Function inputs** and find the affected input (e.g., **Email**).
3.  Click the input, then click **Remove input**.
4.  Click **+ Add input** and create a new input with the exact same name (e.g., **Email**). A freshly created input has no semantic type restriction and accepts any string value, including values that arrive as objects.
5.  Click **Review changes**, then click **Publish to function**.

Columns inside the function that reference this input by name continue to work without modification — inputs are looked up by name.

**Tip:** If the data source your AI tool is mapping from is a regular Clay table (rather than a function), email values may arrive wrapped in an object. Rebuilding that lookup as a Clay function that returns just the plain address is a more durable fix.

### How do I control which Clay-managed Functions reps can run?

To control one Function, open its **Integrations** settings, select **Configure**, and set `Users`. That setting also controls access through the Clay public API and CLI. Changing it keeps the Function attached to Clay’s managed updates.

There is no workspace-wide toggle for hiding every Clay-managed Function from reps — the **Hide default functions from agents** toggle has been removed from `Agent users`. To let reps use only selected managed Functions, adjust `Users` on each Function. See [MCP settings](https://university.clay.com/docs/mcp-settings).

### What happens when I try to edit a Clay-managed function?

Clay-managed functions receive automatic updates from Clay in the background — you don't need to maintain them yourself. When you try to enter edit mode on a Clay-managed function, you'll see a **"Detach from Clay updates?"** prompt before the editor opens. The prompt reads: *"Editing this function will detach it from Clay's managed updates. This action cannot be undone."*

**What detaching does:**

-   Creates an editable copy of the function that you fully control
-   Your workflow continues running normally — detaching doesn't break anything or affect in-progress runs
-   The function will no longer receive Clay's automatic background updates; you take ownership of maintaining it going forward

**When you need to detach:**

Some customizations require entering edit mode — for example, adding a [run condition](conditional-runs.md) so the function only runs when a particular column is already populated. In those cases, detaching first is required.

**Is there a changelog for Clay-managed function updates?**

No. Clay pushes updates automatically in the background, and they're designed to be non-breaking. There's no notification or changelog for individual updates.
