---
title: How to import your CSV into Clay
description: Import your CSV into Clay, and download (export) your Clay table as a CSV file.
last_synced: 2026-04-26T01:39:49.725Z
---

# How to import your CSV into Clay

Import your CSV into Clay.

Within Clay you can import CSV as a source to an existing or new table.

## Preparing your CRM data for import

When exporting contacts from your CRM (such as HubSpot, Salesforce, or Pipedrive) as a CSV, include the following columns to get the most from Clay's enrichment features:

| Column | Why it matters |
|--------|----------------|
| First Name | Required input for the Work Email and Phone Number waterfalls |
| Last Name | Required input for the Work Email and Phone Number waterfalls |
| Email | Lets Clay validate existing email addresses or skip re-enrichment on rows that already have one |
| Company Name | Needed to look up company domains when a domain is not already in your export |
| Company Domain | The most important enrichment column — required by the Work Email waterfall; a company name alone is not sufficient |
| Job Title | Useful for filtering and targeting contacts by role |
| Phone Number | Can be validated or used to cross-match records |
| LinkedIn Profile URL | Required by several phone number enrichment providers |
| CRM Contact ID | Preserves a reference to the original CRM record for tracking or future updates |

You can include any subset of these — only the fields relevant to the enrichments you plan to run are required. If your CRM export does not include company domains, Clay can find them automatically after import using the Company Domain waterfall (see [Next steps after importing](#next-steps-after-importing)).

**Direct CRM sync vs. CSV import:** Importing a CSV works on all Clay plans, including Free (up to 200 rows per table). If you want Clay to pull new and updated records directly from your CRM automatically — without a manual export — that requires Growth plan or higher. See [HubSpot integration](hubspot-integration-overview.md), [Salesforce integration](salesforce-integration-overview.md), and [Plans & billing](plans-and-billing.md) for details.

## Importing a CSV into Clay

1.  Open the source panel:
    -   **For a new table:** From your workspace home, click `+ Create new` and search for `CSV`.
    -   **For an existing table:** Open the table, click `Tools` and select `Import`.
2.  Upload your file by clicking `Browse Files` or dragging and dropping your CSV into the upload area.

    > **Note:** If your CSV has more rows than your plan allows in a single table, the upload dialog will either block the import with an error or show an **"Import First N Rows"** button that imports only up to your plan's limit. If you see fewer rows than expected after importing, you've likely hit your plan's row limit — upgrade your plan or contact Clay support to increase it.

3.  Select your destination:
    -   `Add to current table` — appends the CSV rows to your existing table.
    -   `Create new table` — creates a new table populated with your CSV data.
    -   `Replace current table` — overwrites the current table's rows with the CSV data.

    > **Note:** None of the three destination options above — Add to current table, Create new table, or Replace current table — update existing rows. `Add to current table` always appends each CSV row as a new row — it does not match records by a column value or update rows that already exist in your table. If you need to add a column's values to rows that are already in Clay (for example, a "Keep/Remove" status matched on a profile URL), see [Adding a new column to existing rows](#adding-a-new-column-to-existing-rows) below.

4.  Map your CSV columns to the correct Clay table fields.
5.  Choose how to handle the imported rows:
    -   `Save and run rows in this CSV` — imports the rows and immediately queues all enrichment columns to run on every imported row. If your table has enrichment columns configured (email finders, waterfalls, AI columns, etc.), they will all fire and consume credits.
    -   `Save and don't run` — imports the rows without triggering any enrichments for this batch. This is a one-time skip for the current import only — it does not change your table's [Auto-run](table-management-settings.md) setting.

    > **Tip:** If you're importing into a table that already has enrichment columns and you don't want them to run on the new rows, choose `Save and don't run`. If you want to prevent enrichments from automatically running on all future row additions as well, turn off **Auto-run** in your [table settings](table-management-settings.md) before importing.

## Exporting (downloading) your Clay table as CSV

Each **Download CSV** export covers one Clay table. For segment exports, see the [Audiences CSV guide](audiences.md#how-do-i-export-an-audience-segment-to-csv-or-excel).

To download the data in a Clay table as a CSV file:

1.  Open the table you want to download.
2.  Click **Tools** in the top right corner of the table.
3.  In the sidebar that opens, click the **Export** tab.
4.  Click **Download CSV**.

A modal appears while your export is processing. If you stay on the page, your browser downloads the CSV when it is ready.

**If the file doesn’t download automatically:**

1.  From your workspace home, click **Exports** in the left sidebar.
2.  Find the export by **Name**. The **Exported** and **Expires** columns show when you started the export and when the download expires.
3.  Open the three-dot menu on the export’s row and choose **Download**.

You can download table exports you started in that workspace. Each download is available for up to 24 hours after the export finishes. If it expires, export the table again.

The exported CSV includes only the columns and rows visible in your current view. Columns hidden in the view and rows filtered out by active view filters are not included. To export your full table, make sure no view filters are active and all columns are visible before starting the download.

A table CSV contains column names and cell values as plain text. Multi-select cells export as comma-separated option names. Formula columns export their results. Column settings such as formula definitions, enrichment settings, and waterfall steps are excluded.

If you need field IDs, names, or types from a table with API access, see the [Tables API guide](https://developers.clay.com/tables) for the query response’s `fields` object.

Downloading a table as CSV does not consume any Actions or Data Credits.

**Leading apostrophes in exported values**

When you download a Clay table as CSV, Clay prefixes text values and column names that begin with `=`, `+`, `-`, `@`, a tab, or a carriage return with an apostrophe (`'`). This helps spreadsheet apps read those values as text. For example, a phone number stored as text `+14155550100` appears in the CSV as `'+14155550100`.

## Next steps after importing

Once your data is in Clay, you can enrich rows to pull in additional information.

**If you imported a list of companies and want to find contacts and their email and phone numbers:**

1.  **Find company domains (if your list has company names but no domains).** The Work Email waterfall requires a company domain for each row — a company name alone is not enough. In your table, click **Tools**, switch to the **Enrich** tab, and search for **Company Domain** to add the Company Domain waterfall. Map the column containing company names as the input and click **Save**. The waterfall cascades across multiple providers to find a domain, stopping as soon as one returns a result.
2.  **Find contacts at each company.** Click **Tools**, switch to the **Import** tab, and select **Find People at These Companies**. In the setup panel, use **Job title keywords** to target a specific role — for example, "Head of E-commerce" or "VP of Sales" — and add seniority or location filters as needed. Clay runs this search across every company in your table in one batch — you configure it once and it processes your entire list without needing to trigger it per company. Each match is returned as a separate contact row in a new linked people table.
3.  **Add email and phone enrichments to the contacts table:**
    -   **Work email:** Click **Add enrichment**, search for **Work Email**, and select the waterfall. It requires each person's full name and company domain.
    -   **Mobile phone:** Click **Add enrichment**, search for **Phone number**, and select the waterfall under **Waterfalls**. It requires the person's professional profile URL, which is returned by the people search.

Importing a company list does not automatically add contact rows, emails, or phone numbers — you need to run these steps explicitly. Once enrichments are configured, Clay auto-runs them on any new records added to your table. For full setup instructions, see [Finding companies and people in Clay](finding-companies-and-people-in-clay.md), [Work Email waterfall](work-email-waterfall.md), and [Waterfalls](building-a-data-waterfall.md).

**If your CSV already has partial data and you want to verify or fill in only what's missing:**

When you import a CSV that already contains some fields — such as email addresses, LinkedIn URLs, or company names — you do not need to re-enrich everything from scratch. Use **run conditions** on each enrichment column to skip rows that already have data, so you only spend credits on rows that actually need it.

-   **To validate emails you already have:** Add a column → `Tool` → search for **Validate Email** → map the input to your existing email column. In **Run settings**, set the condition to `/Email is not empty` (replace `Email` with your actual column name). The tool runs only on rows that have an email; rows without one are skipped and no credits are consumed.

-   **To find emails only where they're missing:** Add a column → `Tool` → search for **Work Email Waterfall** → map the inputs (LinkedIn URL, first name, last name, company). In **Run settings**, set the condition to `/Email is empty`. The waterfall only runs on rows that don't yet have an email, leaving rows that already have one untouched.

-   **The same pattern applies to any field:** to enrich a column only where the current value is blank, set the run condition to `/ColumnName is empty`. Rows where the condition is not met show **"Run condition not met"** and consume no credits — even when you click **Run all rows**.

For a full reference on run condition syntax, see [Conditional runs](conditional-runs.md).

**If you want to add a new column's values to existing rows using a shared identifier:**

CSV import cannot update rows that already exist in Clay — there is no upsert mode. If you have a spreadsheet with new column values to bring into your existing Clay table (for example, a "Keep/Remove" status column matched on LinkedIn Profile URL), use this two-step approach instead:

1.  Import the enriched CSV as a **new** Clay table (choose `Create new table` at step 3 above).
2.  In your original table, click **Add enrichment** and search for **Lookup Single Row in Other Table**.
3.  Set the matching column (e.g., LinkedIn Profile URL) so Clay finds the right row in the new table.
4.  Map the column you want to populate (e.g., "Keep/Remove\") as an output.

Each existing Clay row fetches the matching value from the new table without creating duplicates.

## Troubleshooting CSV field issues

**If columns appear mixed up or data lands in the wrong fields:**

Clay auto-detects the separator character (delimiter) used in your CSV. Supported separators are comma (`,`), semicolon (`;`), tab, and pipe (`|`). Clay samples the file and picks the separator that appears most consistently across rows.

Fields can end up in the wrong columns when:

-   **The file mixes separator characters.** If some rows use commas and others use semicolons as the separator, Clay picks one for the whole file and the rows using the other separator will misparse. Each CSV should use a single, consistent separator throughout.
-   **Data values contain the separator character without quoting.** If your separator is a comma and a field value also contains a comma — for example, a company name like `Smith, Jones & Co.` — the parser may split that value into two separate fields. Wrap such values in double quotes (`"Smith, Jones & Co."`) or remove the separator character from the value before importing.

To confirm which separator your file uses, open it in a plain text editor. Once you've identified it, check that no data values contain that same character without surrounding double quotes.

### File upload and parsing errors

| Message | What to check |
| --- | --- |
| **This file is too large** | The upload exceeds the file size limit of 1,073,741,824 bytes (1 GiB). Export a smaller file or split it into multiple CSVs. Each import still has to fit within the table and workspace limits below. |
| **This file is not a CSV** | Export the data as a `.csv` file from your spreadsheet or CRM. Renaming a file from another format leaves its contents unchanged. |
| **This file is empty**, **No rows to insert**, or **There appears to be no data in this CSV. Please upload another file.** | Open the file and check that it contains at least one data row. If you selected the header option, the header itself does not count as a data row. |
| **This file could not be parsed** | Read the detail beneath the message, then check the encoding and separator. Exporting again as UTF-8 CSV can fix files with unsupported encoding. |
| **We couldn’t upload this file** | Check your connection and retry the upload. If it keeps failing, try another CSV to see whether the issue affects one file or all uploads. |

**If you see “Column limit exceeded” or “The number of columns in the file exceeds the limit for this workspace”:**

For a standard table import, the CSV can have up to your workspace’s [total column limit](table-columns-overview.md#column-limits). Remove extra columns before uploading.

**If you see “The number of rows in the file exceeds the limit for this workspace”:**

The upload exceeds the row capacity available for the import. Check the [table and workspace row limits](plans-and-billing.md#table-row-limits). If the wizard offers **Import First N Rows**, import the portion that fits. Free workspace capacity before importing more if the workspace is full. For larger datasets processed outside a standard table, see [Bulk enrichment](bulk-enrichment.md).

**If you see “Not all selected columns assigned”:**

In the column mapping step, assign each checked CSV field to a destination column. Pick an existing column or choose **New Column** if you need a new one. Uncheck CSV fields you want to leave out, and keep at least one mapped field before continuing.

**If you see “Workspace limit reached”:**

The import would exceed the [workspace’s combined row capacity](plans-and-billing.md#workspace-row-limit). The warning shows the projected row count and your workspace limit. If Clay offers **Import First N Rows**, import the portion that fits. To import more, remove rows you no longer need from the workspace before retrying. Creating a new table in the same workspace still uses the same capacity.

**If your upload fails with an encoding error:**

Clay requires **UTF-8 encoded** CSV files. Files saved with other encodings (such as Latin-1 or Windows-1252) will produce garbled output or fail to import. When exporting from a spreadsheet tool, look for a "UTF-8" or "CSV UTF-8" save option. If you are unsure of your file's encoding — or if the upload fails for no obvious reason — paste your data into a Google Sheet and download it as a CSV (`File → Download → Comma-separated values`). Google Sheets exports UTF-8 by default and also strips hidden formatting artifacts and inconsistent line endings that can cause upload failures. After downloading the cleaned file, try the import again.

**If the upload still fails after the steps above:**

Make sure your CSV file name is short. Long file names can interfere with the upload process. Rename the file to a brief descriptive name and try again.

**If the CSV import dialog shows “Table limit exceeded” or “Row limit exceeded.”:**

**Table limit exceeded** means the file would put the destination above its row limit. Import the portion that fits if Clay offers **Import First N Rows**, or choose another destination with room.

**Row limit exceeded.** means there are no rows available for the import under the table or workspace limit.

See [Table row limits](plans-and-billing.md#table-row-limits) for the defaults by plan.

To proceed: delete some rows from the destination table to free up capacity, switch the destination to **Create new table** to import into a fresh table, or upgrade your plan to increase the per-table row limit (click **Upgrade your plan** in the top right of your workspace).

**If your table shows more rows than your CSV has (for example, "1000/1000 rows" for a 10-row file):**

Clay imports every row in your CSV file, including blank rows. Spreadsheet tools often leave blank rows at the end of a file, even after you clear the data in them, and Clay imports each one as an empty row in your table. The row count in the table toolbar reads **X/Y rows**: X is the number of rows in your current view and Y is the total number of rows in the table. For example, a CSV with 10 rows of data followed by 990 blank rows shows **1000/1000 rows** after import.

Empty rows from a CSV import don't use credits:

-   Importing a CSV doesn't consume any Actions or Data Credits, regardless of how many rows the file contains.
-   Enrichment columns don't run on rows where a required input is blank. Those cells show **Missing input** and consume no credits.

To delete the empty rows from your table:

1.  Click the **No filters** button (funnel icon) in the table toolbar to open the filter panel, and add a filter on a column that's filled in for every row of your real data (for example, a name or email column), using the **is empty** operator.
2.  Select all rows in the filtered view using the checkbox in the table's header row.
3.  Click **Delete N rows** in the toolbar and confirm.
4.  Remove the filter. The row count now matches the number of rows with data.

To avoid this on future imports, open the CSV in a plain text editor before uploading and delete any blank lines at the end of the file.

**If AI column text is cut off in the exported CSV:**

Use AI and Claygent columns store their output as a structured object containing multiple fields — Response, Reasoning, Confidence, and others. Each cell in the table displays only a short text preview of the Response field, which is why longer values trail off with "..." in the table view. When you export to CSV, the exported value is that same short preview, so AI column text can be cut off mid-sentence in the downloaded file.

To export the complete response text from an AI column:

1.  Click any cell in the AI column to open the cell details panel.
2.  Hover over the **Response** field.
3.  Click **Add to column** — Clay creates a new column that extracts the full Response text for every row.
4.  Export the table; the new column contains the complete, untruncated text.

You only need to do this once per AI column — not once per row. For each additional AI column whose full output you want to export, repeat the same four steps. When you create new AI columns in the future, add the Response field to its own column before exporting so your CSV always captures the complete text.

**If your imported values appear as date strings when they were not meant to be dates:**

If a column in your imported table shows values like `9-Jan` when the original data was a label such as `1-9`, the conversion happened in your spreadsheet tool before the CSV was exported — not during Clay's import.

Spreadsheet applications such as Excel and Google Sheets automatically reformat values that match date patterns. If you enter `1-9` into a cell whose column is formatted as General or Date, the application displays it as a date string like `9-Jan`. When you export to CSV, the file contains that already-formatted value, not the original text. Clay's CSV parser stores values exactly as they appear in the file — there is no date coercion in Clay's import — so `9-Jan` is stored as the text string `9-Jan`.

**Changing the column type in Clay will not recover the original value.** Switching a column between types (for example, Text → Date → Text) preserves whatever string is already stored. Clay cannot reconstruct a value it never received.

To fix affected rows without re-importing the table or re-running enrichment:

-   **Add a formula column to remap the values.** Open the [Formula Generator](formula-generator.md) and describe what you need — for example: *"If the Segment column contains '9-Jan', return '1-9'. If the Segment column is empty, return blank. Otherwise return the value as-is."* Clay generates the expression and runs it row-by-row. A formula column used purely for text remapping does not re-trigger enrichment actions on other columns.
-   **Import a corrected file and use Lookup Single Row.** If the original source spreadsheet is available, format the affected column as **Text** in Excel or Google Sheets before re-entering or re-pasting the correct labels, then re-export as a new CSV. Import the corrected file as a separate new table in Clay (choose **Create new table** at step 3 of the import flow). Then, in your original table, add a [Lookup Single Row in Other Table](lookup-rows.md) column — match on a unique identifier such as a record ID or company name — to pull the corrected values across without duplicating rows or re-running enrichments.

To prevent this on future imports: in Excel or Google Sheets, format the column as **Text** before entering values that could be misread as dates (such as `1-9`, `3-4`, or `Jan`). In Excel, you can also force a cell to treat its value as text by prefixing the entry with an apostrophe (for example, type `'1-9` and Excel stores it as the text `1-9`).