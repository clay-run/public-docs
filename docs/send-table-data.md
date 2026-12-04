---
title: Send table data
description: Send data between tables to create simple multi-table setups.
last_synced: 2026-04-26T01:40:38.918Z
---

# Send table data

Send data between tables to create simple multi-table setups.

Send data between tables in Clay lets you route records between tables, making multi-table setups simple to manage and intuitive to use.

**Cost:** Send Table Data does not consume Actions or Data Credits — sending or copying a row to another Clay table is free, on all plans. Only enrichments or other action columns that run on the copied rows in the destination table consume Actions and Data Credits.

**Important:** Send Table Data is a point-in-time push — it captures each row's values at the moment the action runs, not a live sync. If source values change after a row has been sent, the destination row won't update automatically. Re-run the Send step with **Update existing rows on re-run** on (the default) to push the current values to the destination table.

**Note:** Send Table Data replaces the deprecated [Write to Other Table](https://university.clay.com/docs/write-to-table-integration-overview) action. If you previously used Write to Other Table, use Send Table Data for all new multi-table workflows going forward.

### When to use Lookup Rows vs. Send Table Data

Both Lookup Rows and Send Table Data move information between tables, but they work in opposite directions and serve different purposes. Use Lookup Rows to pull data into your current table; use Send Table Data to push data from your current table to another.

**Use Lookup Rows when...**

Lookup Rows **pulls** data from another table into your current table based on matching criteria. It's non-destructive and doesn't modify the source table.

-   You need to **enrich your current table** with data that already exists in another table
-   You want to **check if a record exists** in another table without modifying anything
-   You need to **count or aggregate** rows that share a trait (e.g., how many people work at each company)
-   You want to **reference** data from a central table (like a pricing list, messaging library, or Do Not Contact list)
-   You're working with **static reference data** that multiple tables need to access

[**Learn more about Lookup Rows →**](https://university.clay.com/docs/lookup-rows)

**Use Send Table Data when...**

Send Table Data **pushes** data from your current table into another table. It creates or updates rows in the destination table.

-   You need to **route or segment** your data into different tables based on logic or filters
-   You want to **flatten lists** into individual rows (e.g., turn a list of 5 people into 5 separate rows)
-   You need to **merge data** from several tables into one consolidated table
-   You want to **separate concerns** across multiple tables (e.g., companies in one table, people in another)
-   You're building **multi-stage workflows** where each table handles a specific step in your process

## Sending table data

To send data from one table to another:

1.  While in a table, select **Tools > Export > Send table data**.
2.  Select the destination table.
3.  Choose the method:
    -   `Send row`: Choose which columns to send as a row to the other table.
    -   `Send row for each item in a list`
4.  Select data to send over.
5.  Click `Save`.

### Using `Send row`

`Send row` sends each row as-is to another table. Use it to filter or segment data, or to separate logic across multiple tables. It transfers specific columns, keeping your data aligned and reducing manual entry. Any extracted basic field can be sent to the destination table using the checklist selectors.

**Additionally you can:**

-   Send nested data from the parent table: action columns (enrichments like **Enrich Person** or **Find Contacts at Company**) are not included in the default column checklist — only basic extracted fields appear there. To include an action column's output, scroll to the **Additional data** section in the Send Table Data settings and click **Add field**, then select the action column. After saving, re-run the Send Table Data column; the nested output arrives in the destination table's **"Rows from: …"** cell alongside any basic fields you selected.
-   Map any selected column to a specific existing column in the destination table. By default, each column routes to a destination column with the same name — hover over the row and click the **edit icon** to open a dropdown of all destination columns and choose a different target.

**Note:** When you first send a row, it creates a new row in the destination table. For subsequent sends, it updates that same row. This applies to both regular row data and nested data. You can turn this off to always create a new row via the `Update existing rows on re-run` setting.

### Using `Send row for each item in a list`

Each cell can hold a list of items — like a list of people found at a company, or a list of job postings returned by Find Active Job Openings. To turn each item in that list into its own row in another table, use `Send row for each item in a list`.

This is useful for **flattening lists**. For example, if you run Find Active Job Openings on a list of companies, each cell may contain multiple job postings — use this method to send each posting as its own row in a destination table, giving you a clean per-role breakdown you can filter and analyze. Similarly, if you find multiple people at a company, you can send each person as a separate row. **This method always creates a new row for each item.**

**Note:** This method sends a maximum of **20 items per row** per run. If the list has more than 20 items, only the first 20 will be sent—there is no setting to increase this limit. For workflows that need to process more than 20 items per row, use [Lookup Multiple Rows](https://university.clay.com/docs/lookup-rows) to query the destination table directly instead.

You can also select additional data to send along with the flattened list, just like with `Send row`.

**Getting each contact's details (name, email, title) into columns in the destination table**

When you use `Send row for each item in a list`, each new row in the destination table holds that one list item's own fields. For example, if you flatten a `records` or `People` list of contacts, each destination row holds one contact's name, email, title, and profile URL. These fields are stored in the destination table's leftmost **"rows from: [source table name]"** cell. Any additional data you selected (such as the account name or account ID) is stored in the same cell under a `parent` field.

**Auto-extract new columns** only creates destination columns for the additional data you selected. It doesn't create columns for the list item's own fields. So after the first send, you may see your account-level columns in the destination table but no columns for each contact's details. To add a list item's fields as columns in the destination table:

1.  Open the destination table and click a **"rows from: [source table name]"** cell.
2.  In the cell details panel, hover over the field you want (for example, the contact's email).
3.  Click **Add to column**.
4.  Name the column and click **Create column**, or select a column under **Map to an existing column**.
5.  Repeat for each contact field you need.

Each new column pulls that field from its row's **"rows from"** cell, so every row shows its own contact's details.

**Tip: Use "Take action on list" to set this up automatically**

The easiest way to configure `Send row for each item in a list` is to use the **Take action on list** shortcut from the cell details panel:

1.  Click on a cell in the column whose list you want to flatten (for example, a "Find Active Job Openings" or "Find Contacts at Company" result cell).
2.  In the Cell details panel, hover over the list section (e.g., "People") to reveal the **Take action on list** button.
3.  Select **Write each item to new row in other table**.

This opens the Send Table Data configuration with the correct list field already pre-populated — so you don't need to manually identify which field to use as the list source.

**Note:** When using **Send row for each item in a list** (including via the **Write each item to new row in other table** shortcut), all destination rows can still show the same contact's data even when the list source is set up correctly — for example, if "Find Contacts at Company" found 8 contacts but all 8 destination rows display the first contact repeated. This happens when formula columns in your source table that always extract a specific item from the list (such as "First Name", "Last Name", or "Title" sub-columns derived from the enrichment, whose formulas resolve to the first contact every time) are also included as additional data to send with each row. Those formula values are evaluated once per source row and stamped identically onto every fanned-out destination row. **Fix:** Uncheck those person-detail sub-columns from the additional data section of the Send Table Data configuration. The individual contact fields are already present in the destination table through the list expansion — open the destination table, click the **"rows from: [source table name]"** cell, and use **Add to column** to extract each field (first name, last name, title, and so on) into its own destination column.

**Selecting the right list field manually**

The list input shows a **"Type / to insert column"** placeholder when no column has been selected. Click in the field, type `/`, and pick the column that holds your array data (for example, `Job Openings` or `Contacts`). **If you save without selecting a column, the column will run but fail at runtime with `Invalid send table data inputs … "listData" … "Required"`** — meaning Clay has no list to iterate over.

When configuring the list field by hand, select the **list itself** (e.g., `People`), not an indexed element from within that list (e.g., `People.0`, which is just the first person). When you hover over an array-type column in the token picker, you'll see an **Insert all items** option — click it to insert the full list rather than a single indexed element. Selecting a single indexed element instead of the whole array is a common source of confusion: the configuration will show a **"Please add a valid list."** error because an indexed element isn't recognized as a list.

**If the column holds a stringified JSON array** — for example, a text value that looks like `[{"name": "Alice"}, {"name": "Bob"}]`, common when data arrives from an HTTP API call or webhook — Clay won't recognize it as a native list and will show the same **"Please add a valid list."** error. To fix this, click the **gear icon** on the right side of the list input to switch to formula mode, then enter `JSON.parse(/YourColumn)`, replacing `YourColumn` with the name of your column (use `/` to reference it). This converts the text string into a native array that Clay can iterate over.

If your table has no rows with data yet, Clay skips this validation and accepts the formula as-is. In that case, run a few rows first so the enrichment column has real output, then re-open the Send Table Data configuration to confirm the list field is valid before running the full table.

**Which sub-field to select when the list comes from a waterfall or a function**

When your contacts come from a people waterfall, the **Send table data** list can't point at the waterfall's output as a whole. This applies both to a waterfall in your table and to a function that wraps one (for example, a "Find ICP People" function). A waterfall tries each contact provider in order, such as **Find Contacts at Company** and then **Find people at company**, and stops at the first provider that returns contacts. Each provider step keeps its own result, and that provider's contacts are in a `people` list inside it. On any given row, only the provider that found contacts has a filled `people` list. The providers after it didn't run.

To pick the right sub-field in Send table data:

1.  Choose **Send row for each item in a list**.
2.  Click in the **Select a list** field and type `/`.
3.  Open the waterfall or function column's output and pick one provider's result (for example, **Find Contacts at Company**).
4.  Select that provider's `people` field, not the provider's whole result. Each person in the `people` list becomes its own row in the destination table.

If you select a provider's whole result instead of its `people` field, Clay shows **"Please add a valid list."** because the result is an object, not a list. A function only shows per-provider sub-fields if the function returns each provider's result as an output. If the function returns a single combined `people` field, select that field instead.

Because a different provider can fill the list on each row, one Send table data column only sends contacts from the provider you mapped. Rows where that provider didn't run fail with `Invalid send table data inputs … "listData" … "Required"`. To send contacts from every row, use one of these options:

-   **Add one Send table data column per provider.** Map each column to a different provider's `people` field. Give each column a run condition so it only runs when that provider's `people` list has a value.
-   **Send the first non-empty list.** Create a formula column that returns whichever provider's list is filled, for example `{{Provider A}}?.people || {{Provider B}}?.people`, with one entry per provider in waterfall order. Then select that formula column in **Select a list**. You can also enter the same expression directly in the list input's formula mode.

**Avoid duplicate contacts when you re-run.** `Send row for each item in a list` always creates new rows, and **Update existing rows on re-run** doesn't apply to it. Re-running a row that already sent its contacts sends them again as duplicate rows in the destination table. When you fix the list mapping, re-run only the rows that errored or show **Sent 0 rows**. Don't re-run the whole column.

### Routing data conditionally with multiple Send table data columns

You can add more than one Send table data column to the same source table. Each column can target the same destination table or a different one, and each can have its own **run condition** — so rows take different paths depending on conditions in your data.

**Example: branch based on how many contacts were found**

A common pattern with people-finding enrichments is to route contacts down one of two paths depending on how many were returned per company:

-   **When few contacts are found (e.g., fewer than 3):** A "Send table data" column with a run condition like `{{Find Contacts at Company}}?.peopleCount < 3` sends the raw `People` list directly to the destination table using **Send row for each item in a list**.
-   **When many contacts are found (e.g., 3 or more):** A second "Send table data" column with the inverse condition (`{{Find Contacts at Company}}?.peopleCount >= 3`) only fires when there are more contacts than needed. An upstream AI column first filters the full list down to the top picks — the AI column's prompt should ask for a **JSON array** of the selected contacts — and that AI column's output becomes the list source for this second Send table data column.

To add a second Send table data column, click **Tools > Export** and select **Send table data** again. Each column is configured and named independently (Clay auto-names them "Send table data", "Send table data (2)", etc.).

**Setting up run conditions:** In the column configuration panel, scroll to **Run settings**, enable **Only run if**, and enter the condition formula.

**Note on `peopleCount` when no contacts are found:** The `peopleCount` field on "Find Contacts at Company" results is always present — when the action finds no results, it returns `peopleCount: 0` (not `undefined`). This means a condition like `peopleCount < 3` evaluates to `true` for rows with zero contacts found (since `0 < 3`), so those rows **will** be routed by the first Send table data column along with rows that have 1 or 2 contacts. If you want to exclude zero-result rows from that path, tighten the condition (for example, `peopleCount > 0 && peopleCount < 3`) or add an explicit check using `Clay.getCellStatus()`.

**Tips:**

-   Make the run conditions mutually exclusive so each row takes exactly one path and is sent only once.
-   If both Send table data columns target the same destination table, be mindful of the **Update existing rows on re-run** setting — if both columns can match the same row, one could overwrite what the other sent.

### Can I export to a table from Clay Workflows?

Send Table Data is only available inside a Clay table, where you open it from **Tools → Export → Send table data**. Clay Workflows doesn't have a Send table data node or any other node that writes rows directly into a Clay table. If you search the **Export** tab of a workflow node, or open the **Send and export** menu on the workflow canvas, you won't find an "export to table" option. This applies to every workflow, including workflows that start from a segment or run a lookalike search like **Find company lookalikes**.

To get workflow results into a Clay table, send them to a table's webhook URL:

1.  Create a table with a webhook source (**Pull in data from a Webhook**), or open an existing table that already has a webhook source, and copy its webhook URL. See [Webhooks in Clay](webhook-integration-guide.md) for setup steps.
2.  In your workflow, add an **HTTP API** node after the step whose results you want to keep. Point it at the table's webhook URL and include the fields you want to send in the request body.
3.  Run the workflow. Each request the HTTP API node sends adds a new row to the webhook table.

This method only works with tables that have a webhook source, and each request creates a new row rather than updating an existing one. If you need Send Table Data features such as updating existing rows or `Send row for each item in a list`, run the enrichment in a Clay table instead and add a Send Table Data column there.

## Advanced settings

**Update existing rows on re-run**

Controls what happens when you re-run a source row that has already been sent. When on (default), re-running updates the corresponding destination row with the current source values. When off, re-running creates a new destination row instead. **Brand-new source rows — those being sent for the first time — always create a new row in the destination table, regardless of this setting.**

**Update existing rows on re-run is greyed out when you use `Send row for each item in a list`.** In list mode the toggle is locked off, and the settings panel shows: "Sending list data will always create a new row." This is expected — every run of a list-mode Send Table Data cell creates a new destination row for each item in the list, including re-runs of a source row that was already sent. To get the update-on-re-run behavior, use `Send row` instead. To avoid duplicates while keeping list mode, see the duplicate-rows entry in [Best practices & troubleshooting](#best-practices--troubleshooting) below.

This setting controls row-level behavior only. It is separate from the column-level overwrite that occurs when you map a source field to an existing plain-text destination column (see [Mapping table data in the destination table](#mapping-table-data-in-the-destination-table)). Turning this setting off does not prevent column-level overwrites triggered by column mapping or by the **Auto-map existing columns** setting below.

**Auto-extract new columns**

Automatically creates new columns in the destination table for any that don't already exist.

Auto-extract new columns checks the destination table's [column limit](table-columns-overview.md#column-limits) against every new column a Send table data column needs to create at once, not one column at a time. If the new columns would put the destination table over its column limit, none of them are created. See "A mapped column never appears in the destination table" under [Best practices & troubleshooting](#best-practices--troubleshooting).

**Include column colors**

When on (default), copies the source column's [view-level color](table-columns-overview.md#color-column-headers) to each new destination column created by **Auto-extract new columns**. Turn this off if you prefer auto-created destination columns to start without any color.

**Auto-map existing columns**

Automatically maps incoming fields to existing destination columns that share the same name. For columns that already have a formula, the new source is appended to the existing formula. For columns without a formula (e.g., manually entered or CSV-imported data), a new extraction formula is set — **this will overwrite any existing values in those columns**.

## Mapping table data in the destination table

When you send data to a destination table, it appears in the leftmost column as **"rows from: \[source table name\]"**. The data is stored within this cell and needs to be extracted into individual columns to use it in your workflow.

**Tip:** `Auto-extract new columns` is **on by default** and automatically creates a new column for each sent field — but only for fields that don't already have a matching column in the destination table. If your destination table already has columns with plain-text (non-formula) data, those columns won't be updated automatically. Use **Add to column** below to map those fields manually, or enable `Auto-map existing columns` in the advanced settings. With `Send row for each item in a list`, `Auto-extract new columns` only creates columns for the additional data you selected, not for each list item's own fields (such as a contact's name or email). Use **Add to column** to extract those fields — see [Using Send row for each item in a list](#using-send-row-for-each-item-in-a-list).

To manually map data from the source column to columns in the destination table:

1.  Click into the source cell (the "rows from: \[source table name\]" cell).
2.  Hover over any field you want to extract.
3.  Click `Add to column`.
4.  Choose to either:
    -   **Create a new column**: Name the column and click `Create column`.
    -   **Map to an existing column**: Select an existing column from the dropdown.
        -   **If the column contains plain-text data** — for example, values imported from a CSV or entered manually — Clay shows a **"Data overwrite"** warning: *"Mapping to this destination column will overwrite all of its existing data. This action cannot be undone."* Confirming permanently replaces every value in that column with a formula driven by the incoming Send Table Data source. There is no merge option — only cancel or overwrite.
        -   **To keep existing data while also bringing in new data:** Instead of mapping to the existing column, use **Create a new column** to extract the incoming field into a separate column. Then add a [Merge column](https://university.clay.com/docs/table-columns-overview#merge-columns) that references both the original column and the new one — it returns the first non-empty value per row, preserving whichever source has data.
        -   If the existing column is already empty, the warning is safe to dismiss.

Repeat this process for each field you want to extract into its own column.

## Guide: Merging two tables with Send table data

When merging data from multiple source tables into a single destination table, following a few key practices helps avoid mapping errors and data loss.

**Use a new table as the destination.** Do not send one table's data directly into an existing source table — this can cause irreversible mapping conflicts. Instead, create a dedicated destination table and send data from both source tables into it. Test with a small subset of rows before running your full dataset.

**Map all necessary columns during the initial setup.** Only the columns you explicitly select during Send Table Data configuration will appear in the destination table. If you need to add columns later, open the destination table, click the source cell, and use **Add to column** in the cell details panel to map additional fields.

**Extract enrichment column fields before merging.** System-generated enrichment columns — such as **Company Table Data** in a people table — cannot be transferred as-is. Extract the specific fields you need first:

1. Click a populated **Company Table Data** cell to open the cell details panel.
2. Hover over a field and click **Add as column** to extract it into a regular column in your source table.
3. In your Send Table Data configuration, include those newly created columns alongside your other data.

**Compare filters across source tables.** When consolidating results from multiple search sources (for example, two different people search tables), review each table's source configuration to understand where results differ:

1. In each source table, click the **Edit source** icon in the source column header.
2. Review the filter settings — such as keywords, titles, and locations — and compare them across tables. Variations in company selections, exact-match toggles, or leftover filters often explain why two searches return different results.

**Prevent duplicate rows in the destination with auto-dedupe.** When multiple source tables push records to the same destination, the same record can arrive more than once — for example, the same company appearing in two different searches. To handle this automatically, enable [auto-dedupe](table-management-settings.md#auto-dedupe) on a unique identifier column in the destination table (such as domain, email address, or account ID). Clay detects duplicate values in that column and removes the newer duplicate row on arrival, keeping the oldest row by default. This is row-level deduplication: whichever row is kept survives in full; the duplicate row is deleted entirely. Auto-dedupe does not merge field values from the two rows. For coalescing a single best value from multiple columns into one (for example, the best available email from two enrichment sources), use a [Merge column](table-columns-overview.md#merge-columns) instead.

## Guide: Tracking enrichment data changes over time

Use this pattern when you want to record how enrichment values change across repeated runs — for example, tracking which companies appear on or drop off a technology-adoption list, monitoring when company headcount or funding stage shifts, or building an audit log of CRM field values over time. The pattern stores one row per company in a current-state table and builds an append-only history log in a second table using Send Table Data.

**Table setup**

This pattern requires two tables:

-   **Table 1: Current state table** — Keep one row per company (or person, account, etc.). Run your enrichment here (for example, HG Insights technographic data). Store the current result in a field such as `HG Current Status`. Sync that field to Salesforce or your CRM.

-   **Table 2: History log table** — Stores one row per enrichment snapshot. Receives new rows from Table 1 via Send Table Data. Columns typically include: Account ID, a timestamp field, the enrichment status, and any relevant details.

**Configuring Send Table Data to append rather than overwrite**

1.  In Table 1, select **Tools > Export > Send table data**.
2.  Select the history log table as the destination.
3.  Choose **Send row** and check the fields you want to log: Account ID, the enrichment status column, and any other fields you want to retain.
4.  Open **Advanced settings** and turn off **Update existing rows on re-run**.
5.  Click **Save**.

With **Update existing rows on re-run** off, every time Send Table Data runs for a given row, it creates a new row in the history log instead of updating the previous one, building an append-only record of each enrichment check. First-time sends always create a new row regardless of this setting.

**Recording when each snapshot was taken**

Send Table Data does not automatically add a timestamp to each history row. To capture the date each enrichment was run, add a **Formula** column in Table 1 before configuring Send Table Data:

1.  Add a new column and select **Formula**.
2.  Enter `TODAY()` for a date or `NOW()` for a date and time.
3.  Include this column in your Send Table Data field selection so each history row records when the snapshot was taken.

**Logging only when the value changes**

By default, every Send Table Data run creates a new history row — even when the enrichment value has not changed since the previous run. To log only actual changes:

1.  Add a **Lookup single row** column in Table 1 that retrieves the most recently logged status from the history table for each company (matched by Account ID).
2.  Add a **run condition** on the Send Table Data column: only run when the current enrichment value differs from the last logged value — for example, `HG Current Status != Last Logged HG Status`.

This creates a new history row only when the value actually changes.

**Scheduling periodic enrichment re-runs**

Clay's auto-run is dependency-driven: a cell only re-runs when a column it reads as input has changed in Clay. If your company list is static — rows that already have enrichment results and unchanged input fields such as company domain — auto-run does not re-trigger the enrichment even when the provider updates their data on their end. To detect those provider-side changes, schedule the enrichment column to re-run on a recurring basis:

1.  Click the `⛭` icon → **Run Settings**.
2.  Under **Re-run columns on a schedule**, select **On a schedule** and choose a frequency (daily, weekly, or monthly).
3.  Select **Only selected columns** and check the enrichment column (and optionally the Send Table Data column if you want both to run on the same schedule).

Scheduled column re-runs force-run every row in the selected columns regardless of whether cells already have results, so each cycle fetches fresh data from the provider. See [Scheduled columns](scheduled-columns.md) for details and plan limits.

## Best practices & troubleshooting

-   **Enrichment columns in the destination table will run on rows you send there.** When rows arrive in a destination table via Send Table Data, they are brand-new rows from that table's perspective — even if those records were already enriched in the source table. Any enrichment columns with **auto-run enabled** will fire on every incoming row and consume credits. This is a common source of unexpected credit spend when moving or reorganizing data across tables. Send Table Data itself consumes 0 Actions and 0 Data Credits — only the destination enrichments that auto-run afterward consume Actions and Data Credits.

    **To prevent unintended enrichments:** Before running Send Table Data, open the destination table and disable auto-run on any enrichment columns you don't want to re-run. You can re-enable auto-run selectively once the rows have arrived. Clay also shows a **"Send data to table with auto-run on"** confirmation dialog before sending — check the estimated cost displayed there before confirming.

    **To copy enriched data without re-running enrichments (snapshot):** Use this three-step process when you want to move already-enriched rows to another table and keep those values without spending credits to re-enrich them:

    1.  In the destination table, open each enrichment column you want to preserve (**Edit column → Run settings**) and turn **auto-run off**.
    2.  Run Send Table Data from the source table. The action copies each row's existing enriched values as they are at that point in time — no credits are spent on the copy itself.
    3.  Once the rows have landed, turn auto-run back on for those columns. Auto-run will apply only to genuinely new rows added to the destination table going forward; the rows that just arrived will not be automatically re-enriched.

    **If enrichments have already started on the destination table:** Go to the destination table and click the **Stop** button in the run summary panel at the bottom-right. This cancels queued cells that haven't been dispatched yet — any enrichment calls already in progress will still run to completion and will consume credits. See [Run progress](run-progress.md) for details on Stop button behavior.

    **If you deleted the destination table to stop the run:** You can recover it. Click the **Trash** icon in the bottom-left of the workspace sidebar — deleted tables are stored there for 30 days and can be fully restored with all row data and column configurations intact. See [Recover deleted tables and workbooks](delete-content-within-your-workspace.md#recover-deleted-tables-and-workbooks).

-   **A Send Table Data column shows "Maximum number of table ID checks exceeded (limit: 20)":** When you save a Send Table Data column, Clay checks for loops by following the chain of tables your data can flow through after it leaves that column. The chain starts with the destination table, then takes in the tables that destination sends to, the tables those send to, and so on. Clay checks at most **20 tables** in a Send Table Data chain by default, on all plans. If the chain is longer, the column won't save and you'll see this error. The check runs only when you save the column, not when rows are sent. Saving an Execute Subroutine or Write to Other Table column runs the same check.
    -   **How the 20-table limit is counted:** Tables in other workbooks are part of the chain too. On each downstream table, Clay follows Send Table Data and Route to Campaign columns to find the next tables. **A table that the chain reaches by more than one path counts once for each path.** For example, say your destination table sends to 5 tables and each of those 5 sends to the same 2 tables. That chain uses 16 checks: 1 for the destination table, 5 for the middle tables, and 10 for the 2 shared tables (each one counted 5 times). If 7 tables sat in the middle instead of 5, the chain would use 1 + 7 + 14 = 22 checks, which is over the limit.
    -   **Only this column's downstream chain counts.** The limit is not a count of every table or every Send Table Data column in your workspace. Deleting Send Table Data columns that aren't part of this chain won't clear the error, and neither will deleting and recreating the column.
    -   **To get a Send Table Data chain under the 20-table limit:**
        1.  Start at the destination table and follow its Send Table Data columns downstream. Delete old or unused Send Table Data columns in that chain, especially ones that send to a table the chain already reaches by another path.
        2.  If a downstream table uses Send Table Data only to check or read data from another table (for example, a "Do Not Contact" or "Recently Contacted" list), replace that column with **Lookup Single Row** or **Lookup Multiple Rows**. Lookup Rows columns don't count toward this limit. See [Lookup Rows](https://university.clay.com/docs/lookup-rows) for setup instructions.
        3.  If your workflow needs a longer chain, contact Clay support. Support can raise the limit for your workspace.
        4.  Save the Send Table Data column again. If the error is gone, the column saved successfully.
-   **A Send Table Data column fails with "Destination table already has the maximum number of routing sources (20)":** Each destination table can receive data from at most **20 source tables**. When a new Send Table Data connection is attempted and the destination is already at 20, Clay rejects the registration and the column fails to save. To free up a slot, open the destination table, right-click the **"Rows from: \[source table name\]"** column header, select **Edit source**, and remove any old or unused sources. Alternatively, point this workflow at a fresh destination table, which starts with zero sources.
-   **A Send Table Data column fails at runtime with `"Invalid send table data inputs"` and the error details include `"path": ["sourceId"]` and `"message": "Invalid input: expected string, received undefined"`:** This error means the column is missing an internal value called `sourceId` — Clay generates this automatically the first time you create a Send Table Data column through the UI, and it stores the connection between the column and its destination table. If that value is absent, the column cannot find its destination and fails every time it runs. The most common cause is **copying or duplicating a workbook or table** that already contains a Send Table Data column — the duplicate loses its source connection. The fix is to delete the broken Send Table Data column and create a new one from scratch: select **Tools → Export → Send table data**, reselect your destination table, and re-map your fields. Clay regenerates the `sourceId` automatically on column creation; it cannot be repaired on an existing column. If recreating the column still shows this error, check whether the destination table has already reached its routing-source limit — see the "Destination table already has the maximum number of routing sources (20)" entry above. This error also appears when a Send Table Data column was blocked by a write to table cycle and then re-saved — see the "Found write to table cycle" entry below.
-   **A Send Table Data column shows "Missing source id for routing action with destination \[table\_id\]":** This error means the column has no valid source registration linking it to the destination. The most common cause is **duplicating a table** that already contains a Send Table Data column — the copy loses its source-destination link and cannot run. The fix is to delete the broken Send Table Data column and create a new one from scratch: select **Tools → Export → Send table data** and reselect your destination table. Avoid using table duplication as a shortcut to pre-configure a Send Table Data column — duplicated columns always need to be fully reconfigured.
-   **A Send Table Data column shows "Destination table '[table\_id]' was deleted. Please either restore that table from the trash, or create a new Send table data column.":** The destination table this column was configured to write to has been deleted. To fix it:
    -   **Restore from Trash:** Open **Trash** from the bottom-left of your workspace sidebar, browse the list of recently deleted items by name, find the deleted table, and click **Restore**. The Send Table Data column will reconnect automatically once the table is back. Deleted items remain in Trash for **30 days** before being permanently removed.
    -   **Create a new column:** If the table was permanently deleted from Trash or you no longer need that destination, delete this Send Table Data column and add a new one pointing to a different table: select **Tools → Export → Send table data** and select your new destination.

    **Note:** The table ID shown in the error (e.g., `t_0tbdt...`) is an internal identifier — you cannot search for it in Trash. Browse the list of recently deleted items by name to find the right table.
-   **Saving a Send Table Data column shows "The destination table "[table name]" is in sandbox mode. Publish or turn off its sandbox to edit this column.":** Clay blocks creating or editing a Send Table Data column while its destination table has [sandbox mode](sandbox-mode.md) turned on, because a table's regular (live) version is read-only while its sandbox is open. The column won't save until the destination table's sandbox is closed. To save the Send Table Data column:
    1.  Open the destination table named in the error.
    2.  Either publish its sandbox changes with **Review changes**, or click **Exit Sandbox** to turn sandbox mode off. **Exit Sandbox** discards all unpublished sandbox changes, so publish first if you want to keep them. See [Publishing sandbox changes](sandbox-mode.md#publishing-sandbox-changes).
    3.  Return to your source table and save the Send Table Data column again. Once the destination table is out of sandbox mode, the column saves normally.

    This message appears only if you have edit access to the destination table. If you don't, or if the destination table can't be edited for another reason, editing the column shows the generic error "route-row destination authorization audit failed" instead (creating the column shows "There was an error creating the column.").
-   **The Send Table Data configuration shows a "Deleted fields — Action required" warning with one or more field names listed:** This warning appears when columns in the source table (the table that contains this Send Table Data column) that were previously included in the field mapping have since been deleted from that table. The action cannot send data from fields that no longer exist, and those stale mappings must be removed before the column can run. Click the trash icon next to each field listed under "Deleted fields" to remove it from the configuration, then save.
-   **You want to route data to a different destination table, but the configured destination cannot be changed:** Once a Send Table Data column is created, the destination table is fixed and cannot be edited. To route data to a different table, add a new Send Table Data column: select **Tools → Export → Send table data** and choose the new destination. After confirming the new column runs correctly, delete the old Send Table Data column if it is no longer needed.
-   **Data can only be sent in a linear direction** (A → B → C). In other words, loops are not possible (A → B → C → A).
    -   If you want to receive data in the table you're also sending data from, use one of these other actions:
        -   `Lookup Multiple Rows in Other Table`
        -   `Lookup Single Row in Other Table`
-   **A Send Table Data column shows a warning icon with the tooltip "Found write to table cycle" and won't run:** Clay checks for loops when you save a Send Table Data column. If the column would let data flow back into a table it came from — directly (A → B → A), through a longer chain (A → B → C → A), or by sending to its own table — Clay blocks it, shows **"Found write to table cycle"** on the column header, and the column can't send any data. Its cells stay blank, even if you run them manually.
    -   **What counts as a loop:** The loop check looks at which tables send to which across your whole workspace, including tables in other workbooks. It counts Send Table Data, deprecated Write to Other Table, Execute Subroutine, and Route to Campaign columns. It ignores auto-run settings and run conditions, so turning off auto-run on the column that sends data in the other direction does not remove the loop. `Lookup Single Row in Other Table` and `Lookup Multiple Rows in Other Table` columns are not counted.
    -   **Re-saving the blocked column doesn't fix it:** Because the save was blocked, the Send Table Data column is never connected to its destination. If you edit and re-save the blocked column, the "Found write to table cycle" warning can go away, but the missing connection is not created — running the cells then fails with `"Invalid send table data inputs"`, `"path": ["sourceId"]`, and `"Invalid input: expected string, received undefined"`.
    -   **To fix a write to table cycle:**
        1.  Find the column that sends data back toward this table — for example, an older Write to Other Table or Send Table Data column in the destination table (or further down the chain) that sends rows to the table you're sending from. Delete that column. If you still need its data, replace it with a lookup (see below) or a new Send Table Data column that points at a table outside the loop.
        2.  Delete the blocked Send Table Data column.
        3.  Create a new one: select **Tools → Export → Send table data**, select your destination table, and re-map your fields.
        4.  Re-run the rows.
    -   **To get data back into the table you're sending from:** Send in one direction only, and use `Lookup Multiple Rows in Other Table` or `Lookup Single Row in Other Table` in the original table to pull the values back. Lookups don't count as loops. A lookup reads the other table at the moment it runs, so see [Timing considerations in multi-step workflows](lookup-rows.md#timing-considerations-in-multi-step-workflows) if the values you need are still being enriched.
-   **The destination table has reached its 50,000-row limit and is no longer accepting rows — how do I continue?** Each destination table can hold a maximum of **50,000 rows** from a Send Table Data source. When the table is full, new rows from the upstream Send Table Data action will be rejected. The most reliable approach is to route the remaining rows to a **new downstream table** with a fresh source.

    To avoid sending duplicate rows to both tables, add a run condition to the new Send Table Data action:

    1.  Add a **Lookup single row** action on the upstream table that looks up each row in the **first** downstream table (match on a unique identifier such as a record ID, email, or company name).
    2.  Set the run condition on the **new** Send Table Data action to fire only **when that lookup returns empty** — meaning the row hasn't been sent to the first table yet.

    If the remaining rows still exceed 50,000, apply the same lookup-and-condition pattern into a third table.

    **Sending to a new table does not re-trigger upstream enrichments.** Send Table Data copies existing column values from the upstream table — it does not re-run any enrichment actions. However, rows in the new destination table are brand-new rows. If the new table has enrichment columns with **auto-run enabled**, those enrichments will fire on the incoming rows and consume credits. To move your data without spending additional credits, set any enrichment columns in the new destination table to **manual run**.

    **For continuous high-volume workflows** that will routinely exceed 50,000 rows, consider enabling [auto-delete in passthrough mode](auto-delete.md) from the start (Enterprise plan). This bypasses the 50,000-row cap entirely for Send Table Data sources, allowing a destination table to keep accepting rows indefinitely.

-   **A Send Table Data column fails with "Record limit reached" even though the destination table has fewer than 50,000 rows:** Each Send Table Data connection can send up to **50,000 records** to its destination table. A connection is one Send Table Data column plus the source it creates in the destination table. Clay tracks this limit separately for each connection, apart from the destination table's total row count. That means one Send Table Data connection can reach its 50,000-record limit while the destination table holds fewer than 50,000 rows. Webhook sources follow the same 50,000-records-per-source limit (see [Webhooks in Clay](webhook-integration-guide.md#limits)). Upgrading to a higher non-Enterprise plan does not raise the Send Table Data 50,000-record limit.

    **To keep sending after a Send Table Data connection hits "Record limit reached," use one of these options:**

    1.  **Create a new Send Table Data column.** Select **Tools → Export → Send table data** and choose a destination. The new column registers a new source with a fresh 50,000-record limit. In most cases, point the new column at a **new destination table**, and use a **Lookup single row** plus a run condition so rows already sent by the old connection aren't sent twice (see the lookup-and-condition steps in the entry above).
    2.  **Enterprise plan: enable [auto-delete (passthrough)](auto-delete.md) on the destination table.** With auto-delete on, the destination table skips the 50,000-record source limit for Send Table Data sources, so a single Send Table Data connection can keep sending indefinitely.

-   **Some rows fail with "Your payload is too large. Please reduce the size and try again."** This error means the combined size of all columns selected in a Send row exceeds the 100 kB per-row payload limit. Rows with smaller values in the same run succeed; only rows whose combined column values tip over 100 kB are rejected. The most common cause is sending a large free-text field — such as a full call transcript or an accumulated call history — alongside many other columns in a single Send action.

    **To reduce the payload size, use one or more of these approaches:**

    1. **Drop fields the destination doesn't need.** Uncheck any large columns from the selected columns list — for example, raw transcripts or large JSON objects — if the destination table uses a summarized version or doesn't need that field. This is often enough on its own.
    2. **Split into two Send Table Data actions.** Because **Update existing rows on re-run** is on by default, two Send actions pointed at the same destination table will update the **same row** rather than creating duplicates. Put the large text fields in one Send action and the remaining columns in a second — neither payload then carries everything at once.
    3. **Trim or summarize large text fields.** Cap a growing text field to a maximum character length using a formula column — for example, `LEFT({{Column Name}}, 7000)`. Alternatively, add a **Use AI** column to summarize the raw content and send the summary instead.
    4. **Extract only the specific keys you need from large JSON or object fields.** Rather than sending a whole object, pull just the keys your destination actually uses into individual formula columns and send those.
    5. **Pass a reference instead of the full content.** If the large field already lives in an external system (Salesforce, Airtable, etc.), send only the record ID or a URL — the destination can look it up when needed.

-   **"✅ Sent" means Clay dispatched the data — not that individual columns in the destination table have been populated.** The `Sent At` timestamp and `Number Of Rows Sent` confirm that Clay placed those rows into the **"rows from: [source table]"** column in the destination table. For fields that don't yet have a matching column, `Auto-extract new columns` (on by default) creates them automatically — except for each list item's own fields when you use `Send row for each item in a list`, which you extract with **Add to column**. Also, if the destination table already has columns with plain-text data — for example, rows filled in manually or imported from a CSV — those existing columns won't be updated automatically. In that case, open the destination table, click the source cell, and use **Add to column** to map each field. See [Mapping table data in the destination table](#mapping-table-data-in-the-destination-table) above.
-   **A mapped column never appears in the destination table even though `Auto-extract new columns` is on, while other mapped columns work:** The destination table has most likely hit its column limit. `Auto-extract new columns` checks the column limit against the total number of new columns a Send table data column needs to create, not one column at a time. If the destination table's current column count plus those new columns is more than the table's column limit (**100** by default, or a higher custom limit if Clay support raised it for your workspace), **none** of the new columns are created, and no error message appears. Mapped fields that already have a matching column in the destination table still receive data, which is why some columns keep working while the new ones are missing.

    **Example:** A destination table has 111 columns and a custom column limit of 120. A Send table data column maps 63 fields, and 51 of them don't have a matching destination column yet. 111 + 51 = 162, which is over 120, so none of the 51 new columns are created. A Send table data column that needs only 1 new column gives 111 + 1 = 112, which is within 120, so that column is created.

    **To get the missing column into the destination table:**

    1.  Count the destination table's columns (including hidden ones) and compare the count with the table's column limit. See [Column limits](table-columns-overview.md#column-limits).
    2.  In the source table, select **Tools → Export → Send table data**, choose the same destination table, and select only the field (or fields) that are missing.
    3.  Keep the number of new columns small enough that the destination table's current column count plus the new columns stays at or under the column limit, then run the new Send table data column.
    4.  If the destination table has no room left, delete unused columns in the destination table first.
-   **The column shows "✅ Sent" after re-running, but rows you deleted from the destination table do not reappear:** When destination rows are deleted, Clay removes the internal tracking records associated with those rows. However, each Send Table Data cell in the source table retains a cached record of the last inputs it sent. On a re-run, if the source data being sent has not changed since the previous send, the cell detects no difference and skips execution entirely — keeping its old "✅ Sent" display without actually sending anything. No new rows are created in the destination.

    Using the column-level **Run column** or **Force run** option from the column header does not resolve this — those options only target cells that are empty or out of date, not cells that already have a result. To bypass the input-hash check, you must right-click an **individual cell** and select **Force run this cell**. This re-sends that row's data and creates a new row in the destination table.

    **To re-send all affected rows at once, recreate the column:**
    1. Delete the Send Table Data column from the source table.
    2. Select **Tools → Export → Send table data**, reselect the destination table, and re-map your fields. The new column has no cached state — its first run will treat every row as new and create fresh rows in the destination table.
    3. Before running the new column, enable [auto-dedupe](table-management-settings.md#auto-dedupe) on a unique identifier column in the destination table (such as email address or domain) to prevent duplicate rows if the destination already contains any records that overlap with what you are sending.
-   **Some cells show "Run condition not met" while others appear blank — what's the difference?** "Run condition not met" means the row's run condition evaluated to false and the action was deliberately skipped — no credits are consumed for those rows. Blank or out-of-date cells (shown with a clock icon and the tooltip "This cell is out of date") mean the action hasn't run for that row yet — for example, the run was stopped before reaching those rows, or auto-run wasn't enabled when they were added. To process the remaining rows, right-click the column header and select **Run column → Run [N] empty or out-of-date rows**. See [Run progress](run-progress.md) for a full explanation of cell states.
-   **Send table data shows "This cell is out of date" and upstream formula or enrichment columns in the source table also show the clock icon:** Send table data reads the current computed value of each source column at run time. If an upstream column is stale because it is actively queued to run, has a formula error, or is missing a required input field, Send table data is blocked for that row and waits until the upstream column resolves. Check the upstream formula or enrichment columns for errors or missing inputs, let any queued runs complete, and re-run those columns until they show valid outputs. Once the upstream columns have valid outputs, re-run Send table data.
-   **The "Send data to table with auto-run on" confirmation dialog shows a higher cost estimate than you expect to pay.** The dialog calculates "Estimated total cost" by multiplying the per-row credit estimate by the total number of rows being sent — it does not filter for run conditions. If your Send table data column has a run condition, only rows where the condition evaluates to true will actually run and consume credits; rows that show "Run condition not met" are skipped at no cost. The dialog's own tooltip notes this is a *maximum* estimate: "actual usage may vary based on your data and configurations."
-   **Some columns in the destination table are blank or show outdated values, even though the source table has the correct data:** Send Table Data is a point-in-time push — values are captured at the moment each row is sent, not kept in sync dynamically. Two common causes:
    -   **Source values changed after the row was sent:** If data in your source table was updated after the row was originally pushed (for example, a plan type, status field, or enrichment result that changes over time), the destination row still reflects what existed at send time.
    -   **Field names were renamed in the Send step configuration after rows were already sent:** Rows pushed before the rename carry the old field name. The destination column using the new name won't find that data until you re-run.

    To resolve both: re-run the Send step with **Update existing rows on re-run** on (the default) to push the current values. For fields that change frequently, consider scheduling regular re-runs of the Send step. If you need a value that refreshes on every read without re-running, use [Lookup Rows](https://university.clay.com/docs/lookup-rows) instead.

-   **All rows in the destination table show the same contact's data (for example, the same email or LinkedIn URL repeated across every row):** the field mappings within the list are referencing a fixed indexed position (like the first contact) instead of each item's own data. Delete the Send Table Data column and recreate it using **Take action on list** from the cell details panel (see [Using Send row for each item in a list](#using-send-row-for-each-item-in-a-list)), which auto-configures both the list source and the correct per-item field mappings.
-   **Using `Send row for each item in a list`, all rows in the destination table show the same person's data — even though the list source is correctly set to the whole list (not an indexed element):** You also have list sub-columns (for example, "First Name - People", "Last Name - People", "Title - People") checked in the **Send additional info** section. The "Send additional info" columns are evaluated once per source row, not once per list item — so they carry the same fixed value (typically the first item's data) across every expanded row, making all destination rows appear identical for those fields. **Fix:** Uncheck the list sub-columns from **Send additional info**. Each list item's own fields are already included in the destination table through the list expansion itself. To surface those fields after sending, open the destination table, click the **"rows from: [source table name]"** cell, and use **Add to column** to extract the specific fields you want into destination columns.
-   **Some rows show `"Invalid send table data inputs … 'listData' … 'Required'"` while others succeed (using `Send row for each item in a list`):** This error means the list column had no data for that specific row — for example, an enrichment returned no results for that company, or a webhook event didn't include the expected field. Clay validates each row individually at runtime, so rows with a valid list array succeed and rows without one fail. **Fix:** Add a [run condition](https://university.clay.com/docs/conditional-runs) to the Send Table Data column so it only runs when the list column is not empty. For example, if your list column is `Find Contacts at Company`, set the condition to run only when `Find Contacts at Company` has a value.
-   **A Send Table Data column fails with `"Invalid send table data inputs … 'listData' … Expected array, received string"` (using `Send row for each item in a list`):** The column selected as the list source contains plain text, not an actual array. "Send row for each item in a list" requires the source field to hold a native list — for example, the output of a "Find Contacts at Company" or "Find Active Job Openings" enrichment column. A column that holds a company name, email address, status, or other plain text value is not a list and cannot be iterated over row by row. **Fix:** Open the Send Table Data configuration and switch the method from **Send row for each item in a list** to **Send row**. "Send row" works with any column value including plain text and does not require a list. If the column does hold valid list data but it's stored as text (for example, a stringified JSON array like `[{"name": "Alice"}, {"name": "Bob"}]`), switch the list input to formula mode and enter `JSON.parse(/YourColumn)` instead — see [Selecting the right list field manually](#using-send-row-for-each-item-in-a-list) above.
-   **Send to Table is creating new columns in the destination table instead of populating my existing ones.** By default, `Auto-extract new columns` creates a new column for each incoming field. To route incoming data into an *existing* column instead: open the destination table, click the **"rows from: [source table name]"** cell, hover over the field you want to map (e.g., an email address), and click **Add to column** — then select an existing column from the dropdown (labeled **Map to an existing column**). Repeat for each field you want to map. If the existing column is empty, dismiss the data-overwrite warning safely. To map multiple fields at once, enable **Auto-map existing columns** in the action's advanced settings — Clay will automatically set formulas on all destination columns whose names match incoming fields. Note that for columns with manually entered or CSV-imported values, this will overwrite that existing data.
-   **`Send row for each item in a list` is creating duplicate rows in the destination table, and Update existing rows on re-run is greyed out:** In list mode, Send Table Data always creates new rows, so the **Update existing rows on re-run** toggle is locked off. Each time the Send Table Data cell runs again on a source row that was already sent, every item in that row's list is added to the destination table again. Clay doesn't check whether those items were sent before. Re-runs can come from a manual re-run, running the whole column, or auto-run: if a column the Send Table Data column depends on (the list column, or a column used in its run condition) re-runs with auto-run on, the Send Table Data column re-runs on that row too. The same item can also arrive twice when it appears in the lists of more than one source row — for example, a contact linked to two companies.

    **To prevent duplicate rows from list-mode sends:**

    1.  Only run the Send Table Data column on rows that haven't been sent yet. Avoid re-running the whole column after rows have been sent.
    2.  Once the list column and any run-condition columns are filled in, turn off auto-run on those columns (**Edit column → Run settings**) so a refresh of them doesn't trigger another send.
    3.  In the destination table, enable [auto-dedupe](table-management-settings.md#auto-dedupe) on a column that uniquely identifies each item, such as email address or professional profile URL. Clay then removes newly arriving rows whose value in that column matches an existing row (with the default **Keep oldest row** option). When you first save the dedupe column, Clay also removes duplicates already in the table.

    If each source row only needs to send one destination row, switch the method to `Send row` — the **Update existing rows on re-run** toggle is available there, and re-runs update the same destination row instead of creating new ones.
-   **Rows created by `Send row for each item in a list` don't have an automatic array-index column.** When Clay expands a list into individual rows in the destination table, it passes each item's own fields plus any additional columns you selected — but it does not include the item's numeric position in the original array. There is also no built-in row ID variable accessible in formula columns. If you need a unique identifier per expanded row — for example, to populate an External ID field for a Salesforce upsert — combine stable fields from the list item. Add a formula column in the destination table that concatenates fields which together uniquely identify each record. For employment history data, for instance, combining contact ID, company name, and start date (`{{Contact ID}} + "-" + {{Company Name}} + "-" + {{Start Date}}`) produces a stable composite key per job entry. Use enough fields to make the combination unique for your data. (Note: Clay's formula engine does not support object spread syntax like `{ ...item, _index: idx }`, so you can't pre-augment list items with an index in a formula column before sending.) **For upsert workflows, use only deterministic (stable) field values in your ID.** Avoid basing the ID on `Math.random()`: because `Math.random()` generates a new value every time the formula column re-runs, re-running the column assigns a different ID to each existing row and causes the upsert target to create duplicates instead of updating the originals.
-   **Some fields are missing from the Selected columns list or return "No properties" in the Additional data picker when configuring a Send Table Data action:** The Send Table Data configuration discovers sub-fields from action column outputs and "rows from" cells by scanning the first **100 rows** of the current table view. Fields that have no values in those first 100 rows — because active view filters push the relevant rows beyond that range, or because only rows further down the table have data in that field — will not appear in the picker even if the data exists elsewhere in the table.

    **To surface a missing field:**

    -   **Temporarily remove or loosen the view's filters.** Filters determine which rows are scanned. Clearing them (or adjusting them to bring rows that contain the field into the first 100 positions) lets the picker discover the field. After selecting the field and saving the configuration, re-applying your filters does not remove it from the selected columns.
    -   **Sort the view so rows with the missing field appear in the first 100 positions.** Sort by any column that brings rows containing the field to the top, then open or reopen the Send Table Data configuration — the picker will rescan and the field will appear. Once saved, the selection persists through any subsequent re-sorts or re-filters.

-   **A field from a "rows from" cell doesn't appear as a selectable input when configuring an enrichment or function column.** When data arrives via Send Table Data, it lands in a "rows from: [source table]" cell. Because Clay has no predefined schema for what fields this cell may contain, the input picker discovers available fields by scanning the first **100 rows** of the current table view. If a field only has values in rows beyond the first 100 — for example, because only a small number of rows were re-run through Send Table Data after the field was added — it won't appear in the picker dropdown, even if it has data.

    **To fix this, use either workaround:**

    -   **Extract the field to a standalone column.** Click the "rows from" cell, hover over the field, and click **Add to column → Create a new column**. Once the field exists as its own column in the destination table, it will appear in the **Suggested** section of the input picker.
    -   **Sort the view so that rows with the field value appear in the first 100 rows.** Sort the table by any column that brings rows containing your field to the top, then reopen the input configuration — Clay will scan the updated view and surface the field.

    **Note:** This scanning behavior applies only to "rows from" (Send Table Data) cells, which have no fixed schema. Regular enrichment columns have a defined output schema and are always fully represented in the input picker regardless of how many rows have run.
