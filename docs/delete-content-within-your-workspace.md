---
title: Delete content within your workspace
description: Learn how to delete and recover tables, workbooks, and rows within your workspace.
last_synced: 2026-04-26T01:39:53.278Z
---

# Delete content within your workspace

Learn how to delete columns, workbooks, and tables within your workspace.

## Delete columns

To delete a column:

1. Click the column header to open the dropdown menu.
2. Scroll to the bottom of the menu and select `Delete`.
3. In the confirmation dialog, click **Delete column** to confirm. If the column has downstream dependencies — such as enrichments or formula columns that reference it — they will be listed in the dialog so you can review before deleting.

**Note:** Once deleted, a column is permanently removed from your table and from the columns panel — deleted columns do not go to Trash. If you still see a column in the columns panel after trying to delete it, it is likely **hidden** rather than deleted. Hidden columns appear in the columns panel with a closed-eye icon next to their name. To delete a hidden column, temporarily unhide it first, then delete it from the column header dropdown. If you need to recover a deleted column, you can restore an earlier [table version](table-versions.md) that includes it.

## Delete rows

To delete a single row, right-click anywhere on that row and choose **Delete 1 row**.

To delete multiple rows at once:

1. Click the row selector (the small checkbox on the left side of the row) to select the first row you want to delete.
2. Scroll to the last row in the range, hold **Shift**, and click its row selector. All rows between your first click and this one are selected.
3. Right-click anywhere on the selected rows and choose **Delete [N] rows**.
4. Confirm the deletion in the dialog that appears.

**Note:** Deleted rows do not go to Trash. A brief **Undo** alert appears immediately after deletion — click it to restore the rows before the alert closes. See [Recover deleted rows](#recover-deleted-rows) for options after the alert has closed.

## Delete tables and workbooks

### Within table or workbook

To delete your table, click on your table name to access the table settings dropdown. Select `Delete` and confirm.

### In your workspace

Click on `...` icon on to the right of the table you want to delete. Select `Delete` and confirm.

### Deleting workbooks

When you delete a workbook, all tables within it are deleted along with it.

## Recover deleted tables and workbooks

Once you delete a table or workbook, it will end up in your Trash. You can access Trash from the bottom left of the workspace sidebar. Deleted items are stored in Trash for **30 days**, after which they are permanently deleted. Once you open Trash you can:

-   Delete tables permanently.
-   Recover tables. You cannot edit a table in Trash unless you restore it.

**Note:** Deleting a table moves it to Trash and immediately removes its rows from your workspace row count — you do not need to take any additional action in Trash to free up that row capacity.

When you restore a table, all of your row data and column configurations are fully restored — your data comes back exactly as it was when the table was deleted.

When you restore a workbook, all of its tables are automatically restored as well.

## Recover deleted rows

If you accidentally delete a row within a table, a brief confirmation alert appears immediately after deletion — click **Undo** in that alert to restore the row before it disappears.

After that alert closes, there is no self-serve way to recover deleted rows. The Clay support team may be able to restore deleted rows within **30 days** of deletion, but recovery is **not guaranteed** — whether the data can be restored depends on the situation, and support can only confirm after investigating your specific case. To request row restoration, reach out to support and share:

-   Your table URL
-   Approximately when the rows were deleted

Note: rows cannot be restored if doing so would put your table over the 50,000-row limit.

## Recover rows removed by "Replace" on a Find People or Find Companies search

When you edit and re-run an existing Find People or Find Companies search on a table, Clay asks how to bring in the results:

-   **Add new results to table** — imports new matches without deleting anything already in the table.
-   **Replace existing results in table** — deletes all rows that came from this search, then imports only the rows that match the latest search filters. Clay shows a **Replace existing rows?** confirmation ("This action cannot be undone") before it runs.

**Note:** The Add/Replace choice is part of Clay's newer search experience, which is still rolling out — it may not appear in every workspace yet.

Rows removed by **Replace existing results in table** are permanently deleted. They don't go to Trash, there is no **Undo** alert for them, and Clay support can't restore them the way it can restore rows you deleted manually (see [Recover deleted rows](#recover-deleted-rows)). Any enrichment results on those rows are gone as well.

**To get the replaced people or companies back**, re-run the search with your original filters and choose **Add new results to table**. Replace clears the search's record of previously imported records, so the same people or companies are imported again instead of being skipped as already seen:

1.  Open the Find People (or Find Companies) search on your table.
2.  Set the filters back to your original search configuration.
3.  Run the search and choose **Add new results to table** (not **Replace existing results in table**).

The records come back as new rows, so enrichment columns need to run on them again. If you built the table over several searches with different filters, repeat these steps for each search configuration. If you don't remember your original filters, contact Clay support with your table URL — support can help look up the search configuration you used.

## Cell data cannot be recovered

Recovery only applies to deleted rows — **individual cell data cannot be recovered**, by you or by Clay support. If a cell's value is cleared or overwritten (for example, by clearing a cell, editing its contents, or re-running an enrichment that returns a different result), the previous value is gone. [Table versions](table-versions.md) do not help here either: they capture your table's structure and configuration, not cell data.

## Request deletion of records for data privacy compliance

If your end-customers request that their data be deleted — for example, under GDPR or CCPA — and that data has been processed in Clay (imported from a source, enriched, or stored in a table or audience), you need to submit a formal deletion request to Clay's Privacy team.

**Important:** Disabling a source sync prevents future records from being imported but does not remove data that has already been imported into Clay. To have existing records removed, you must submit a deletion request.

**Before submitting, gather the following:**

-   Your Clay workspace URL or ID
-   The specific records to be deleted, including identifiers such as email addresses, external IDs, or profile URLs
-   The relevant Clay table, audience, or data source
-   Whether you are requesting deletion of specific records, an entire source import, or the full workspace
-   Confirmation that the records have also been deleted or suppressed in the original source system, so they are not re-imported

**How to submit:**

Email **privacy@clay.com** or contact your Clay Growth Strategist. Clay's Privacy team will review the request, determine the appropriate deletion scope, and coordinate any required deletion actions in Clay or with relevant third-party providers.

Requests are generally processed within 30 days. If additional information is needed, the Privacy team will follow up.

### Find a person's records across your tables for a deletion request

Clay doesn't have a workspace-wide search for row values in the web app. To find where a person's data appears in Clay, search or filter each table individually. If you have many tables, you can locate matching rows programmatically with the Clay CLI or API:

-   `clay tables query` (CLI) or `POST /public/v0/tables/query` (API) queries tables that have **Enable for API** turned on in their table settings.
-   `clay tables rows list` (CLI only) reads rows from a single table and doesn't require **Enable for API**.

See the [Clay Tables API guide](https://developers.clay.com/tables) for query setup and plan requirements and the [Clay API and CLI setup guide](https://university.clay.com/docs/clay-api-cli) to install the CLI.

The Clay CLI and API are read-only for table data, so they can't delete rows. Once you've found a person's rows, delete them in the web app (see [Delete rows](#delete-rows)) or include them in a deletion request to **privacy@clay.com** as described above.
