---
title: Sources
description: Every Clay table begins with a source. Sources are the foundation
  of how data gets into your tables.
last_synced: 2026-04-26T01:40:43.486Z
---

# Sources

Every Clay table begins with a source. Sources are the foundation of how data gets into your tables.

Sources are the foundation of Clay and determine how data flows into your table—think of them as the roots of a tree feeding information into your database. Just like a tree needs strong roots to grow and thrive, every Clay table needs well-configured sources to function effectively.

Every Clay table starts with a source. You can import customer data from a CSV file, connect to your CRM system, or receive real-time updates through webhooks. Sources are your gateway to organizing and managing data in Clay.

## Types of sources

-   List builders ([Find Companies](https://www.clay.com/university/guide/find-companies), [Find People](https://www.clay.com/university/guide/find-people-overview))
-   CRM systems ([Hubspot](https://www.clay.com/university/guide/hubspot-integration-overview), [Salesforce](https://www.clay.com/university/guide/salesforce-integration-overview))
-   [Webhooks](https://www.clay.com/university/guide/webhook-integration-guide)
-   [CSV files](https://www.clay.com/university/guide/csv-import-overview)

## Adding sources to table

**Add to a new table:**

1.  Click `+ Add` at the bottom of a workbook to create a new table.
2.  Search for and select your desired data source (such as Salesforce or Find People).
3.  Configure the source settings.
4.  Review the preview and click `Import to new table`.

**Add to an existing table:**

1.  In a table, click `Tools` → `Import`.
2.  Search for and select your desired data source (such as Salesforce or Find People).
3.  Configure the source settings.
4.  Review the preview and click `Import`.

**Note:** When adding a People, Companies, or Jobs list-builder search source to an existing table, Clay automatically runs enrichments on only the **first 10 imported rows**. The remaining rows are added to the table but do not trigger auto-run. This is intentional behavior to prevent large, unintended credit burns. To process the remaining rows after import, manually run them: select all rows, right-click, and choose **Run [N] rows** — or right-click the first column in your workflow and select **Run column**. This limit applies only to the initial source setup; subsequent scheduled runs of the same source run enrichments on all newly imported rows.

### Importing CSV

**To import a CSV file into a new table:**

1.  Click `+ Add` at the bottom of a workbook to create a new table.
2.  Click `Import from CSV` and select your file.
3.  Click `Complete import`.

**To import to an existing table:**

1.  In a table, click `Tools` → `Import`.
2.  Click `Import from CSV` and select your file.
3.  Select and map columns from your CSV to the Clay table.
4.  Click `Add to table`.

## Exporting table data

To download your table data as a CSV:

1.  **Uncheck all rows.** If any row checkboxes are selected, the toolbar switches to row-level bulk action mode — run, delete — and table-level functions including Export are not shown. Uncheck all rows first.
2.  Click **Tools** in the top-right corner of your table, then click `Export`.
3.  Click `Download CSV`. Clay processes the export in the background and the file downloads automatically. The completed export is also saved to the **Exports** tab on your workspace homepage — select **Exports** from the left sidebar of your homepage to view and re-download recent exports. Exports are available for up to 24 hours after they complete — after that they are no longer accessible and you will need to re-run the export from the table.

**Why can't I see Export?** The most common cause is having one or more rows checked. The toolbar shows different options depending on row selection state: when no rows are selected, you see the `Tools` button with table-level functions such as Export and Import; when rows are selected, an `Actions` button appears instead with bulk row operations (Run rows, Delete rows). Uncheck all rows to restore access to Export.

**Export is unavailable on trial workspaces.** CSV export requires a paid plan. If you see an error when trying to export and you are on a trial workspace, [upgrading your plan](plans-and-billing.md) will enable it.

**Long text or AI column data appears truncated or shows `[object Object]` in the export.** If a column stores enrichment or AI-generated output as nested structured data — such as the output of a Use AI, Claygent, or enrichment integration column — the CSV export may show only a short preview ending in "..." or the text `[object Object]` rather than the full value. Both occur when the export encounters a structured object rather than a plain extracted field.

To export the complete text, extract the specific field into a dedicated column first:

1.  In your table, click `+ Add column` and add a new column.
2.  Map it to the specific sub-field from the enrichment output (for example, the personalized message text from a Use AI column).
3.  Run the new column to populate it with the full text values.
4.  Export the table — the new column will contain the untruncated text in the CSV download.

**Export fails with an unexpected error.** If you encounter an unexpected error while exporting, your session may have expired. Log out of Clay and log back in, then retry the export. For full troubleshooting steps, see [Your session has expired error](workspace-administration-documentation.md#your-session-has-expired-error).

**Accented characters appear garbled when opening the CSV in Excel.** Clay's CSV export is encoded as UTF-8. Excel does not automatically detect UTF-8 encoding when you double-click a downloaded CSV file, which causes accented characters (such as é, ñ, or ü) to appear as garbled codes or question marks.

To open the file with correct encoding in Excel:

1.  Open Excel.
2.  Go to **Data** → **From Text/CSV**.
3.  Select your downloaded file.
4.  In the import dialog, set **File Origin** to **65001: Unicode (UTF-8)**.
5.  Click **Load**. Accented characters will display correctly.

Alternatively, upload the CSV to Google Sheets — Google Sheets detects UTF-8 automatically. From Google Sheets, download as a `.xlsx` file (`File → Download → Microsoft Excel (.xlsx)`) to open in Excel without any encoding setup.

### Exporting a specific subset of contacts

To export only specific contacts from a table — for example, contacts at a particular company or contacts matching a custom condition — first narrow the view to those rows, then export.

**Step 1: Identify the contacts**

Use any of the following to target the rows you want:

-   **View filter:** Click **Filter** in the table toolbar and add conditions (for example, Company Name equals "Acme"). Only rows that match all conditions remain visible. See [Filter rows](table-columns-overview.md#filter-rows) for full syntax.
-   **Checkbox column:** Add a checkbox column (`+ Add column` → **Checkbox**), mark the rows you want, then filter where that column equals `true`.
-   **Formula column:** Add a formula column that evaluates to `true` for qualifying rows (for example, `{{Company Name}} === "Acme"`), then filter where that column is `true`.

**Step 2: Export the filtered contacts**

-   **Download as CSV:** With the filter active, click `Tools` → `Export` → `Download CSV`. The export uses the active view, so only the rows currently visible are included in the download.
-   **Route to another Clay table:** Add a [Send Table Data](send-table-data.md) column and set a run condition that targets the rows to export (for example, where a checkbox column is `true` or a formula column evaluates to `true`). Only matching rows are sent; others show "Run condition not met."
-   **Push to Google Sheets, Airtable, or a CRM:** Add the corresponding integration column with the same run condition. Only matching rows are pushed to the external destination.

## Importing accounts and contacts together

The recommended setup for working with both companies and people in Clay is two linked tables in the same workbook — one for accounts/companies and one for contacts/people.

### Step 1: Create your accounts table

1.  In a new workbook, click `+ Add` at the bottom to create your first table.
2.  Add your company/account data using one of these sources:
    -   **CSV:** Select `Import from CSV` and upload your accounts file.
    -   **Salesforce or HubSpot (live sync):** Search for `Salesforce` or `HubSpot`, select the accounts/companies object, and configure the connection.

### Step 2: Create your contacts table

Click `+ Add` again to add a second table for your contacts/people. The same source options apply:

-   **CSV:** Select `Import from CSV` and upload your contacts file.
-   **Salesforce or HubSpot:** Select the contacts/people object from your CRM.
-   **Find People:** Use the `Find People` source to search Clay's database for contacts matching your criteria.

### Step 3: Link contacts to their accounts

How the link is created depends on which source you used for contacts:

**If you used Find People at These Companies** (launched from your accounts table): A **Company Table Data** column is automatically added to the contacts table, linking each person back to their company row. No additional setup is required to establish this link. **Note:** Company Table Data retrieves basic column types only (text, number, formula, etc.) — enrichment columns are not included. To access company enrichment data in the contacts table, add a **Lookup single row in other table** column instead (see [Lookup Rows](lookup-rows.md)).

**If you imported contacts from CSV or CRM:** Add a **Lookup Rows** action on the contacts table to pull account-level data into each contact row:

1.  In your contacts table, click `+ Add column` and select `Lookup single row in other table`.
2.  Set `Table to search` to your accounts table.
3.  Set `Target column` to your match key in the accounts table (typically **company domain** or **Account ID**).
4.  Set `Row value` to the corresponding column in your contacts table.
5.  Run the lookup.

This gives you account-level attributes (company name, industry, revenue, etc.) directly on each contact row. For more details on configuring lookups, see [Lookup Rows](https://university.clay.com/docs/lookup-rows).

### Tips for CRM imports

-   **Scope your source before the first sync.** When connecting Salesforce or HubSpot, use a pre-filtered list view or segment (e.g., filtered by account stage, owner, or segment) as your source. This ensures you bring in only the records you plan to work with — not your entire CRM.
-   **Sources are additive.** Once records are imported, narrowing your source filter does not remove rows already in the table. See [Will rows already in my table be removed if they no longer match the source filter?](#will-rows-already-in-my-table-be-removed-if-they-no-longer-match-the-source-filter) below.

## Combining data from multiple sources

Adding a second import source to a Clay table brings in separate rows. For example, a HubSpot import and a Salesforce import can feed the same table, but rows from the two CRMs won't automatically match on email or domain.

-   **Pull matching data onto existing rows.** Keep the second source in a separate table. Add a [Lookup Multiple Rows in Other Table](lookup-rows.md) column to your existing table and match on the same kind of identifier in both tables, such as company domain for accounts or email for people. Run the lookup, then open a result cell and use **Add as column** to extract the fields you need. If your goal is to check intent for companies already in your table, see [Topic intent](topic-intent.md) for ways to use your existing list.
-   **Pool records for reporting.** Import from [HubSpot](hubspot-integration-overview.md) and add [Salesforce](salesforce-integration-overview.md) from **Tools** → **Import** in the same table. To put a field such as email in one shared column, keep the two source fields in separate columns and use [Merge columns](table-columns-overview.md#merge-columns) to take the first populated value on each row. Use [Auto-dedupe](table-management-settings.md#auto-dedupe) only if you want Clay to keep one row and delete the others. To keep values from both matched records, use the two-table lookup above.

CRM imports pull records when you run them or on their configured [schedule](scheduled-sources.md). To send updates back to a CRM, add a write action from that integration. For reporting, download the table from **Tools** → **Export** → **Download CSV**, or use the [Google Sheets](google-sheets-integration-overview.md) **Add row** action.

## Modifying sources

1.  In a table, click the source column title.
2.  Click `Sources` and the name of the source.
3.  Click `Edit source` and adjust the settings as needed.

### Use a different source type with the same table setup

To try a different input type without changing the original table, start with a [duplicate](table-management-settings.md#duplicate-table). The copy includes the existing source configuration and published column setup. If you're changing the inputs for the same source type, use **Edit source** instead.

1.  In the copy, use **Tools** → **Import** to add and configure the new source. If you add a webhook, use the URL for the new webhook and send a test payload. See [Webhooks in Clay](webhook-integration-guide.md).
2.  Use a sample row from the new source to update any formulas, enrichment inputs, or run conditions that reference fields from the old source. Test the updated columns on that row.
3.  Once the new source and downstream columns work, [delete the old source](#deleting-sources) from the copy.

## Deleting sources

1.  In a table, click the source column title.
2.  Click `Sources` and the name of the source.
3.  Click `Delete source`.

**Note:** CSV Import sources cannot be deleted directly from the workbook canvas — there is no delete option when you right-click a CSV node in the workbook overview. To remove a CSV Import source from a workbook, delete the table it feeds into. Deleting the table also removes the associated CSV source.

## Scheduled sources

Scheduling source runs is one of the most powerful features, as it keeps your information automatically up to date. To learn more, check out [scheduled sources](https://www.clay.com/university/guide/scheduled-sources).

## FAQs

### Why is the Submit button greyed out when configuring the "Find local businesses using Google Maps" source?

**The Submit button stays disabled until all required fields are filled in — including fields that appear dynamically after you make a selection.**

When you choose a **Search Type** (either **Business types** or **Free text**), a new required field appears directly below it. Because this field loads below the visible area of the dialog, it's easy to miss.

To fix this:

1.  After selecting a search type, **scroll down** inside the source configuration dialog.
2.  Fill in the required field that appeared:
    -   If you selected **Business types**: choose at least one business type from the dropdown.
    -   If you selected **Free text**: enter a search query (for example, "coffee shops" or "HVAC contractors").
3.  Once all required fields are filled, the Submit button will become clickable.

### Does the "Find local businesses using Google Maps" source charge credits for businesses already in my table when I re-run or schedule it?

**No — the Google Maps source deduplicates results against every business it has previously found, so you are only charged for net-new businesses on each run.**

When you re-run or schedule a "Find local businesses using Google Maps" source, Clay checks each incoming result against the full history of businesses that source has ever imported. Businesses already in that history are skipped — they are not re-added to your table and no credits are charged for them. The success message *"The number of results added may be less than requested, as a result of deduping"* confirms this filtering occurred.

Key details:

-   **Deduplication is cumulative across all runs.** On every re-run (including scheduled runs), the source compares against every business it has ever found — not just the most recent run. A business found in week 1 is still tracked and skipped in week 52.
-   **Deduplication is tied to the source definition.** If you delete and re-add the source, or create a new source with the same search criteria, deduplication starts over. The new source has no history, so all businesses it finds are treated as new and credited accordingly.

### Can I save my Openmart or Google Maps source inputs to reuse them in a new table?

**No — source inputs for "Find local businesses using Openmart" and "Find local businesses using Google Maps" are not saved or carried over when you duplicate a table or start from a Clay template.** Business types, locations, radius, and other search criteria must be configured each time you set up a new source.

The behavior differs slightly depending on how you create the new table:

-   **When you duplicate a table:** The source column appears in the duplicated table, but it has no source attached. Click the source column header, select **Edit source**, and enter your search inputs — business types, locations, and any other criteria — for the new search.
-   **When you create a table from a Clay template:** The source column is not present in the copied table. Add a new source from scratch by clicking **Tools → Import** (or by clicking **Add source** when creating a new table).

**Recommended approach for running the same sourcing workflow across multiple locations or business types:** Build one table with your enrichment columns, formulas, and run settings fully configured, then duplicate it each time you want to run a new search. The duplicate preserves the table structure — you only need to enter the source inputs (business types, location, and other search criteria) for each new search.

### Why doesn't my Clay table update when I change the source filters?

**Editing the source of a Clay table after it's been run won't retroactively update the results, because Clay doesn't reprocess previously generated data automatically.**

Even if the source preview shows the new filters, the table won't refresh until you explicitly re-run the source. Rows already in the table **stay** — they are not automatically removed if they no longer match the updated filters (for example, companies that were part of a HubSpot list but have since been excluded by a filter change).

To control which rows are in your table after updating source filters, you have two options:

-   **Remove specific rows manually:** Apply a table filter to isolate rows you no longer want, select them, and delete them. This preserves the rest of your table without re-running the source.
-   **Reset the table to match current filters:** Delete all existing rows and re-run the source (or duplicate the table with the updated source). This clears the table and re-imports only records that match the current source filters. **For CRM, database, Google Sheets, Google Maps, and Find People sources (Salesforce, HubSpot, Snowflake, Google Sheets, Find local businesses using Google Maps, Find People):** deleting rows and re-running the same source will not re-add the deleted records — the source permanently tracks every record it has already imported. Duplicate the table (or delete and re-add the source) to get a fresh import history. See [I deleted rows from my table and re-ran the source, but they didn't reappear](#i-deleted-rows-from-my-table-and-re-ran-the-source-but-they-didnt-reappear) for more.

### Will rows already in my table be removed if they no longer match the source filter?

**No. Clay sources are additive only — they add rows (and optionally update them), but they never automatically remove rows from your table.**

If you narrow a source filter — for example, by updating a HubSpot list or segment so that certain contacts or companies no longer qualify — the rows already in your Clay table will stay. They are not deleted automatically.

The **Update existing rows** toggle (available when re-running a source) controls whether Clay refreshes the data in existing rows on re-run. It does not remove rows that are no longer included in the source.

**Exception: Find People and Find Companies sources can replace their rows when you choose to.** When you edit an existing Find People or Find Companies source, you choose between **Add new results to table** (keeps existing rows) and **Replace existing results in table** (deletes every row the source previously added, then imports only results matching the latest filters). Replace only happens when you pick it and confirm it in the **Replace existing rows?** dialog. If auto-run is on, the re-imported rows are treated as new and every enrichment runs on them again, which charges credits again. See [Why did changing my Find People filters use up my credits?](find-people-overview.md#why-did-changing-my-find-people-filters-use-up-my-credits).

To remove rows that no longer match your filter, you have two options:

-   **Delete them manually** — select the rows in the table and delete them.
-   **Delete and re-run the source** — this re-imports records based on the current filter. You will need to clear any previously imported rows first if you want a clean slate. **For CRM, database, Google Sheets, Google Maps, and Find People sources (Salesforce, HubSpot, Snowflake, Google Sheets, Find local businesses using Google Maps, Find People):** the source tracks previously imported records and will not re-add deleted rows even after re-running. Duplicate the table (or delete and re-add the source) instead.

**Note:** This additive behavior applies to CRM and filter-based sources. If you edit the SQL query text itself on a Snowflake or BigQuery source, the behavior is different — see [What happens to existing rows when I change the SQL query on my source?](#what-happens-to-existing-rows-when-i-change-the-sql-query-on-my-source) below.

### Re-import records removed by Replace

If you replaced the results of a Find People or Find Companies search, open the source, restore your original filters, and run the search again. When Clay asks how to import the results, choose **Add new results to table**. This can bring back previously replaced records that still match the search and aren't already in the source's current results.

The search imports these records as new rows. To populate their enrichment columns, run the enrichments again or let the table's auto-run settings handle them.

### What happens to existing rows when I change the SQL query on my source?

**For SQL-based sources (Snowflake, BigQuery), changing the query text and re-running causes Clay to fully invalidate the existing import and reimport from the new query.** The practical result:

-   **Records returned only by the old query are removed** from your table — they no longer appear in the new results and are deleted when the reimport completes.
-   **Records returned by both the old and new query are upserted on their unique identifier** — they are updated in place, not duplicated. The unique identifier is the field you designated when configuring the source (for example, a Snowflake ID or email column).
-   **Records returned only by the new query are added** as fresh rows.

This differs from narrowing a CRM source filter, where existing rows stay in the table regardless of whether they still match the new filter.

**Whether enrichment columns re-run on the matched (upserted) rows depends on your "Keep existing results" setting:**

-   **Keep existing results ON** (the default for new tables): Enrichment cells that already have a successful result are preserved and skipped — only new or empty cells run automatically. Rows that existed in both the old and new query keep their enrichment data without spending credits to re-run them.
-   **Keep existing results OFF**: All enrichment cells on reimported rows are eligible to re-run, including cells that already have results.

To check or change "Keep existing results": click the table name → **Edit table settings** → scroll to **Run settings** — or click the **⛭** icon in the top toolbar.

**Note:** This full-invalidation behavior applies specifically when you edit the SQL query text itself. For scheduled re-runs of the same unchanged query, Clay uses normal dedup logic — only net-new records are added by default, unless you enable **Update existing rows** in the source settings. See [Auto-run](auto-run.md#update-existing-rows-toggle-for-scheduled-source-imports) for details on how "Update existing rows" and "Keep existing results" interact on scheduled runs.

### I deleted rows from my table and re-ran the source, but they didn't reappear

**For Salesforce, HubSpot, Snowflake, Google Sheets, Google Maps searches, Find People, and other CRM or database sources, re-running the same source after deleting rows will not restore those records.** Clay's import source tracks every record it has ever introduced to the table — including rows you've since deleted. When the source runs again, it recognizes and skips any record it has already seen, preventing both duplicate imports and unintentional revival of deleted rows.

A source can report success and find records upstream even when it adds no rows. For example, the HubSpot source can report **Found 89 objects** after you delete the imported rows and rerun the source. If all 89 records were already seen by that source, none are added.

Open **View Run History** from the source column to see how many records came in and how many created new table rows. **Rows imported** can include records matched to existing rows. **Rows added** counts new table rows and can be zero even when the source found records.

**To restore deleted records or get a fresh import:**

Duplicate the table (or delete and re-add the source). A new source definition starts with a clean record history, allowing the same records to be imported again. Before doing this, enable [auto-dedupe](table-management-settings.md) on a unique identifier column to avoid creating duplicates of rows still present in your table.

**Can I turn off source record tracking?** No — source-level deduplication for CRM and database sources cannot be disabled. The only path to re-import records a source has already seen is a fresh source definition (delete and re-add the source, or duplicate the table). If you want to disable the *table-level* deduplication that removes rows with duplicate column values, that is a separate setting — see [Auto-dedupe](table-management-settings.md#auto-dedupe) to toggle it on or off.

**Note:** This tracking behavior applies to **CRM and database sources** (Salesforce, HubSpot, Snowflake, and similar), to **Google Sheets sources** (which generate a unique ID per row by hashing the **"Fields to deduplicate by"** fields configured on the source), to **Google Maps sources** (Find local businesses using Google Maps), and to the **Find People** list builder source (which tracks previously-seen profiles and skips them on subsequent runs). **Find Companies** does not track records this way — deleting rows and re-running will re-import matching companies, subject to your table's auto-dedupe settings.

### My Google Sheets source found rows but fewer rows appear in my table than expected

Two separate behaviors can cause a Google Sheets source to report finding rows while fewer (or none) land in your table:

**Source-level deduplication: deleted rows not re-added**

The Google Sheets source generates a unique ID for each row by hashing the **"Fields to deduplicate by"** fields you configured when setting up the source. Clay tracks which IDs it has already imported, and subsequent runs — including runs after you delete rows from the table — skip any row whose hash was seen in a previous import. Deleting rows from the table does not clear this tracking.

To re-import the same rows after deleting them: delete the existing Google Sheets source and re-add it. A fresh source has no import history and will treat every matching row as new. Before re-adding, enable [auto-dedupe](table-management-settings.md) on a unique column (such as Email) to prevent duplicate rows if some rows are still in the table.

**Non-unique deduplication fields: rows collapsing into one**

If the fields you selected under **"Fields to deduplicate by"** are not unique per row — for example, if you selected **Company** and multiple rows in your sheet share the same company name — those rows produce identical hashes and collapse into a single record. The run history may report *N* rows found while only one row appears in your table per unique hash value.

To get one Clay row per sheet row, set **"Fields to deduplicate by"** to a field that is genuinely unique per record, such as **Email**, **Profile URL**, or a dedicated ID column. Avoid fields like Company or Title that many rows may share.

### I am trying to add a source to an existing table, but I get an error

When adding a new source to an existing table, you must have the appropriate columns set up. For example, to add a `Find company` source, you need professional social URLs or Company Domains columns.

**If you see "You must be able to update a table to create a source within it."** Clay couldn't confirm you can edit the destination table. Choose a table you can edit, or ask its owner or a workspace admin to check your access. If you can create tables in the workspace, you can also save the results to a new table. See [Roles and permissions](roles-and-permissions.md).

### I see "You do not have update access to the source's subscribed tables" when saving a search

**Cannot save changes to this table while it has an active sandbox. Publish or turn off the sandbox to continue.** Clay shows this error when an active sandbox blocks an otherwise permitted change, such as saving search results to an existing table or updating its search source. If you see "You do not have update access to the source’s subscribed tables," check your edit access to each table the source updates and whether it has an active sandbox.

While a table is in sandbox mode, the original table is locked: changes can only be made in the sandbox copy. Saving a search writes directly to the original table, so Clay blocks it. Sandbox mode can be turned on without you clicking **Sandbox Mode** yourself. When the AI chat ([Sculptor](sculptor.md)) builds or updates columns in a table, it automatically puts that table into sandbox mode.

**To fix this error, take the destination table out of sandbox mode in one of two ways:**

-   **Publish the sandbox (keeps the sandbox changes):** In the table, click **Review changes** in the tab bar above the table, then click **Publish and don't run** or **Publish and run** in the **Sandbox review** window. This copies the sandbox changes, including any columns the AI chat added, into the original table and ends sandbox mode.
-   **Turn off sandbox mode (discards the sandbox changes):** Click the **⚙️** icon on the right side of the tab bar above the table (the bar with the **Test data** and **All data** tabs), select **Turn off sandbox mode**, and confirm. This deletes the sandbox copy and all unpublished changes in it, and leaves the original table as it was. Discarded sandbox changes can't be recovered, so only use this option if you don't need what was built in the sandbox.

Once the table is out of sandbox mode, save the search again. The save should now go through.

### I see "Limit of 20 sources for source field reached" when adding a source

**Each Clay table supports a maximum of 20 sources.** If you try to add a 21st source, Clay shows the error: *"Limit of 20 sources for source field reached. Please create another table to add more sources."*

This limit applies to all source types — CRM imports, Find People/Companies searches, CSV files, webhooks, and other tables feeding rows in via Send Table Data.

**To continue your workflow with a new source:**

1. **Save your current table as a template** to preserve its column structure and enrichment setup.
2. **Create a new table from the template.**
3. **Add your new source to the new table.**

Alternatively, if you no longer need one of the existing sources, you can delete it to free up a slot:

1. Click the source column title in the table.
2. Click **Sources** → the source name.
3. Click **Delete source.**

### Why did my source import fewer rows than the number of records it found?

**If your source found N records but only added fewer rows than expected, the most likely cause is that auto-dedupe is enabled on your table.** When auto-dedupe is active, Clay checks each newly added row against existing rows in the same table. If a new row has the same value in the dedupe column as an existing row, the duplicate is deleted — reducing the final row count below the number the source found. Clay indicates this with the message: *"The number of results added may be less than requested, as a result of deduping."*

**Note:** Auto-dedupe only deduplicates within the same table — it does not remove rows based on records in other tables or other tabs in your workbook.

To check or adjust your deduplication setting:

1.  Click the **gear icon** in the table footer (bottom-right), or open the table name dropdown and select **Edit table settings**.
2.  In the settings panel, find the **Deduplication** section.
3.  Toggle auto-dedupe off if you don't want deduplication, or change which column is used for matching.

For a full explanation of how auto-dedupe works — including column type requirements and simultaneous-insert limitations — see [Auto-dedupe](table-management-settings.md#auto-dedupe).

A second common cause of fewer-than-expected rows is reaching the table’s capacity or the source’s record limit — see [What are the row limits for Clay tables and sources?](#what-are-the-row-limits-for-clay-tables-and-sources) below.

A third cause — specific to **CRM, database, and Google Sheets sources** (Salesforce, HubSpot, Snowflake, Google Sheets) that have been run at least once before — is **source record tracking**. Each CRM source definition remembers every record it has ever imported, including rows you've since deleted from the table. On subsequent runs, the source skips previously-seen records and only adds genuinely new ones. When all incoming records were previously imported by the same source definition, the run reports 0 rows added even though the source found records upstream. See [I deleted rows from my table and re-ran the source, but they didn't reappear](#i-deleted-rows-from-my-table-and-re-ran-the-source-but-they-didnt-reappear) for the fix.

### **What are the row limits for Clay tables and sources?**

Check the [table row limit for your plan](plans-and-billing.md#table-row-limits) and the [workspace row limit](plans-and-billing.md#workspace-row-limit). A source can reach its own limit while the table still has room. For example, a CRM source can count records you previously imported and since deleted.

**Source-specific limits:**

-   **Salesforce Reports**: 2,000 records (API restriction) — to import more than 2,000 records, use the [Salesforce SOQL source](salesforce-soql.md) instead (supports up to 50,000 records)
-   **Salesforce List Views**: Up to 50,000 records for SOQL-compatible views; 2,000 records for views that are not SOQL-compatible — to import more than 2,000 records from a non-SOQL-compatible view, use the [Salesforce SOQL source](salesforce-soql.md) instead
-   **Find Companies and Find People sources**: subject to a per-source cumulative limit that varies by billing plan (for example, 100 records on free workspaces, 25,000 on Explorer-tier plans, 50,000 on Pro plans and above). Unlike other source types, these display an explicit error message when the limit is reached — see [Finding companies and people in Clay](finding-companies-and-people-in-clay.md) for the workaround.
-   **Many other sources**: 50,000 records by default. For table webhooks and supported passthrough tables, see [Webhook limits](webhook-integration-guide.md#limits) and [Auto-delete source compatibility](auto-delete.md#source-compatibility).

**What happens when you hit the limit?**

A CRM or database source at capacity can return zero new records. A **Find Companies** or **Find People** source can show “Your source has exceeded your plan’s limit of [N], so future runs will not add new records.” For [CSV imports](csv-import-overview.md#troubleshooting-csv-field-issues), check the import dialog for the capacity warning. For [Send table data](send-table-data.md#best-practices--troubleshooting) and [table webhooks](webhook-integration-guide.md#what-http-responses-does-a-monitor-webhook-return), check the action cell or sender’s delivery log.

**Solutions for large datasets:**

-   Split your data using filters or date ranges into multiple tables
-   Create a new import source — for Salesforce, HubSpot, Snowflake, and other CRM/database sources that have hit the limit, adding a new source definition starts at a fresh 0/50,000 record count (see [FAQ below](#my-salesforce-hubspot-snowflake-or-crm-import-is-returning-0-new-records))
-   For larger Salesforce, HubSpot, or other CRM imports, check whether your plan supports Audiences syncs and review your [Audiences workspace limit](audiences.md#how-does-the-audiences-record-limit-work-what-counts-toward-it).
-   Use [auto-delete](auto-delete.md#source-compatibility) (Enterprise plan) to process more records over time with compatible sources while keeping the table below its row capacity
-   Use [Workflows](https://university.clay.com/docs/workflows) to process large datasets

### Does manually deleting rows free up space toward the 50,000-row limit?

Deleting rows frees space in the table. For standard CRM and database imports, the source keeps its cumulative count. A source can reach its own limit while the table still has room. Table webhook sources handle row deletion differently. See [Webhooks in Clay](webhook-integration-guide.md#limits) for that behavior and [Auto-delete in tables](auto-delete.md#source-compatibility) for passthrough source compatibility.

### My Salesforce, HubSpot, Snowflake, or CRM import is returning 0 new records

If a Salesforce, HubSpot, Snowflake, or other CRM or database import returns zero new records, check whether the source has reached its record limit.

At the cap, a scheduled or manual refresh can return zero new rows even when your query finds new records. Check the source count before changing the query or schedule.

**Important:** This is the *source record count*, not the table's visible row count. The source tracks every record it has ever introduced to the table, including rows you have since deleted. A table can show far fewer than 50,000 visible rows while the source has already accumulated 50,000 records. Deleting rows from the table does not reset the source record count.

Auto-delete can make space in the table while the CRM or database source keeps its existing count. See [source compatibility](auto-delete.md#source-compatibility) for supported passthrough sources.

**To resolve this:**

1.  **Stop recurring runs on the old source.** Open its settings, change **Run this source** to **Manually**, and save. The rows it imported stay in the table.
2.  **Add a new import source.** If the old source column has a **+** button, use it to add a fresh source to that column. A new source starts with its own count. Narrow the query or date range to avoid importing records the old source already brought in, since records re-imported by the new source can count toward its limit. [Auto-dedupe](table-management-settings.md#auto-dedupe) can help manage duplicate rows in the table.

Check the new source's record count to monitor its import limit. [Table alerts](table-alerts.md) can warn you as the table fills up. Their default threshold is 45,000 table rows.

### Why is Edit inputs disabled for my source?

Open the source column menu, select **Sources**, and select your source. For action sources such as **Import from Snowflake**, click **Edit inputs** to change the query or other settings.

If the button shows **Editing sources is disabled for Import from Snowflake**, check whether your source is near its [50,000-record limit](#my-salesforce-hubspot-snowflake-or-crm-import-is-returning-0-new-records) or whether Clay disabled the schedule after repeated failures. Check **View Run History** for the latest results.

If you need to change inputs while editing is disabled, add a fresh source of the same type with the new settings. If the sources may import the same records, configure [auto-dedupe](table-management-settings.md) on a unique identifier before running the replacement. Check that the new source works before removing the old one.

### Why did my source run automatically even though it's set to "Run manually"?

**"Run this source: Manually" only prevents the source from running on a recurring schedule — it does not prevent all forms of automatic triggering.**

The **Run this source** setting in the source panel controls the schedule:

-   **Manually** — the source will not run on a schedule. It runs when you click **Run now**, or when a non-schedule trigger fires.
-   **On a schedule** — the source runs automatically at the selected interval (hourly, daily, weekly, or monthly).

Beyond the schedule, sources can also run in response to other events. For example, if your Find People source uses a Clay companies table as its input (via the **Companies** filter), adding new rows to that input table can trigger the source to re-run for those new entries. This input-update trigger fires independently of the source's schedule setting.

**Note:** The table's **auto-run** setting is a separate control. It determines whether enrichment columns (action fields) run automatically when new rows arrive — it does not trigger sources. See [Auto-run](auto-run.md) for more.

To investigate why a source ran unexpectedly, click the source column title and select **View Run History**.

### My source is set to "Run this source: Manually" but credits are still being consumed — why?

**"Run this source: Manually" controls only when the source re-imports rows — it does not stop enrichment columns from running automatically.**

Clay has two independent run controls:

-   **Source schedule** ("Run this source: Manually" / "On a schedule") — determines when the source queries your external system to add or update rows. Set to "Manually," the source adds rows only when you click **Run now** or when a non-schedule trigger fires. It has no effect on whether enrichment columns run.
-   **Table-level Auto-run toggle** (click the ⛭ icon → **Run Settings**) — determines whether enrichment columns fire automatically whenever rows arrive or their inputs change. This toggle is independent of the source's schedule setting.

If the table-level Auto-run toggle is **on**, enrichment columns run automatically whenever rows are added or dependencies change — regardless of whether the source is scheduled or manual. Credits are charged for each enrichment that runs.

**To stop enrichment columns from running automatically:**

1.  Click the ⛭ icon in the table toolbar to open **Run Settings**.
2.  Toggle **Auto-run** off. The toggle shows "Manual" when disabled.

With table-level Auto-run off, no enrichment columns run automatically — you must click individual cells or trigger runs manually.

For more granular control, you can also disable auto-run per column: click the column name → **Edit column** → toggle **Auto-run** off under **Run settings** → **Save**. Column-level auto-run only takes effect when table-level Auto-run is on.

See [Auto-run](auto-run.md) for full details on table-level and column-level auto-run controls.

### What happened to the Action button and Source option?

The toolbar button previously labeled **Action** has been renamed to **Tools** — this applies to all workspaces. Within the **Tools** panel, the tab previously labeled **Sources** is called **Import** in workspaces where the Functions feature is enabled (currently in beta — contact support to enable it); workspaces without Functions enabled continue to see a **Sources** tab in the same panel.
