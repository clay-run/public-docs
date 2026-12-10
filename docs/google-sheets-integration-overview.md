---
title: Google Sheets integration
description: Cloud-based spreadsheet for real-time collaboration. Covers using
  Google Sheets as a Clay table source (including dedup fields and import
  history), enrichment actions, pushing rows from Google Sheets into Clay
  using Apps Script, and why rows written from a workflow land out of order.
last_synced: 2026-04-26T01:40:04.431Z
---

# Google Sheets integration

Cloud-based spreadsheet for real-time collaboration.

Google Sheets in Clay enables seamless integration between your Clay tables and Google Sheets, allowing you to easily sync and manage data across both platforms.

## Using Google Sheets as a source

You can pull rows from a Google Sheet directly into a Clay table as a source. Each time the source runs, Clay reads rows from the spreadsheet and adds or updates rows in your table.

### Setting up a Google Sheets source

1.  In a Clay table, click `Tools` → `Import` (or `Sources`, depending on your account).
2.  Search for `Google Sheets` and select the source option.
3.  Connect your Google account and select your spreadsheet.
4.  Choose the **Sheet ID** (tab) to import from.
5.  Select **Fields to deduplicate by** — one or more columns that together uniquely identify each row (see below).
6.  Optionally, set a **Lookup column** and **Lookup value** to filter which rows are imported (only rows where that column matches the lookup value will be included).

### Fields to deduplicate by

**Fields to deduplicate by** is a required setting. Clay uses the values of these column(s) to compute a unique ID for each row. This ID is what Clay uses to track which rows have already been imported and to match incoming rows against existing ones on re-runs.

**Choosing the right dedup fields is critical for predictable imports:**

-   **Use a single, truly unique field** — such as an email address, LinkedIn URL, or a custom record ID. This ensures every row gets a distinct ID, so Clay can accurately track and update individual records.
-   **Avoid using non-unique fields** — such as Company Name. If multiple rows in your sheet share the same value for the dedup field (for example, five contacts all at the same company), Clay assigns those rows the same unique ID and treats them as the same record. All five rows will collapse into a single row in the table.
-   **Avoid selecting many fields at once** — deduplicating across a large number of fields means a row is only recognized as "already imported" when *all* of those field values match exactly. Minor differences in any one field create a new unique ID, which can cause unexpected duplicate rows on re-runs.

### Why the source says "X rows found" but fewer rows appear in the table

If your source reports finding more rows than actually appear in your table, the cause is almost always the **Fields to deduplicate by** configuration:

-   Rows that share the same values for the dedup fields get the same unique ID. Clay collapses them into a single record — even if other columns differ.
-   Rows whose unique ID matches a row already in the table are updated in place rather than creating new rows.

**Example:** If **Company** is your only dedup field and five rows all list `AltiSales` as the company, Clay assigns the same unique ID to all five. The source finds all five rows in the sheet, but only one record is created in your Clay table.

### Why rows I deleted don't reappear when I re-run the source

Clay's Google Sheets source tracks every record it has imported by storing its unique ID (derived from **Fields to deduplicate by**). This import history persists even after you delete rows from the table. When you re-run the source against the same sheet data, Clay recognizes those records as already-seen and skips them — which is why deleted rows don't reappear even though the source "finds" them.

**To re-import previously deleted rows or start fresh:**

-   **Delete and re-add the source:** Click the source column title → `Sources` → the source name → `Delete source`. Then add a new Google Sheets source pointing to the same spreadsheet. A fresh source has no import history, so it will pull all rows in.
-   **Duplicate the table:** Creates a new table with a fresh source definition that has no prior import history.

**Note:** If you want to refresh data in existing rows, enable **Update existing rows** in the source's Run settings (under the source column → `Edit source` → `Run settings`). When enabled, re-running the source will update matching rows with the latest values from the sheet.

## Pushing rows from Google Sheets into Clay

To automatically send new rows from a Google Sheet to a Clay table — for example, when a form response arrives or a row is added manually — use Clay's **Webhook source** combined with a **Google Apps Script** that POSTs each new row to your webhook URL.

**Plan requirement:** The Webhook source requires an Explorer plan or above. Free-plan workspaces cannot use webhook sources.

### Step 1: Create a webhook table in Clay

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Webhooks` and select **Monitor webhook**.
3.  Copy the webhook URL Clay generates — you'll paste it into the script in the next step.

### Step 2: Add the Apps Script to your Google Sheet

1.  Open your Google Sheet.
2.  Go to **Extensions → Apps Script**.
3.  Replace the default code with the following script:

```javascript
var CLAY_WEBHOOK_URL = 'YOUR_CLAY_WEBHOOK_URL'; // replace with your webhook URL

function sendNewRowsToClay() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var data = sheet.getDataRange().getValues();
  var headers = data[0];
  var props = PropertiesService.getScriptProperties();
  var lastProcessedRow = parseInt(props.getProperty('lastProcessedRow') || 1);

  for (var i = lastProcessedRow; i < data.length; i++) {
    var rowData = {};
    for (var j = 0; j < headers.length; j++) {
      rowData[headers[j]] = data[i][j];
    }
    UrlFetchApp.fetch(CLAY_WEBHOOK_URL, {
      method: 'post',
      contentType: 'application/json',
      payload: JSON.stringify(rowData)
    });
  }

  props.setProperty('lastProcessedRow', data.length);
}
```

4.  Replace `YOUR_CLAY_WEBHOOK_URL` with the URL from Step 1.
5.  Click **Save**.

The script uses script properties to track how many rows have been sent, so only new rows are pushed on each run. Each POST creates exactly one new row in your Clay table.

### Step 3: Set a time-based trigger

To run the script automatically on a schedule:

1.  In Apps Script, click **Triggers** (clock icon in the left sidebar) → **Add Trigger**.
2.  Set **Choose which function to run** to `sendNewRowsToClay`.
3.  Set **Select event source** to **Time-driven**.
4.  Choose your preferred interval (for example, every hour or every 15 minutes).
5.  Click **Save**.

For full details on webhook request format, rate limits, and troubleshooting, see [Webhooks in Clay](webhook-integration-guide.md).

## Enriching data with Google Sheets

1.  While in a Clay table, click `Tools` and search for `Google Sheets`.
2.  Under `Enrichments`, select one of the Google Sheets options.
3.  In the modal, you will be asked to `Select Google Sheets account`.
    -   If you haven't already connected your Google Sheets, click `+ Add account` and go through authentication.

### `Action` Add row

Add a row to a Google Sheet via its URL.

**Inputs**

-   **Google Spreadsheet URL**

### `Action` Lookup row

Lookup rows in a Google Sheet using a column and a value. This is a **case-insensitive** lookup that works with any Google Sheet your connected account has read access to, including public ones.

**How to set it up**

1.  In your Clay table, click **Add Enrichment** and search for **Google Sheets**.
2.  Select **Lookup row**.
3.  Connect your Google account if you haven't already.
4.  Paste your **Google Spreadsheet URL** and select the **Sheet ID** (tab) to search.
5.  Set the **Lookup Column** — the column in the sheet to compare against.
6.  Map the **Lookup value** to a column in your Clay table (for example, a domain or email field).
7.  Optionally, select **Fields to return** to pull back only specific columns from the matched row. If left empty, all columns are returned.
8.  Optionally, set a **Limit** on the number of matching rows returned. Defaults to 10, maximum 1,000.
9.  Click **Save** and run the enrichment.

**Inputs**

-   **Google Spreadsheet URL** — The URL of any Google Sheet your connected account can read (including public sheets).
-   **Sheet ID** — The specific tab within the spreadsheet to search.
-   **Lookup Column** — The column in the sheet to compare against your Lookup value.
-   **Lookup value** — The value to search for, mapped from a column in your Clay table.
-   **Fields to return** *(Optional)* — One or more columns to return from the matched row. If not selected, all fields are returned.
-   **Limit** *(Optional)* — Maximum number of matching rows to return. Defaults to 10, maximum 1,000.

**Matching behavior**

The lookup is **case-insensitive** — `Example.com` and `example.com` both match. However, the value must otherwise match exactly: extra spaces, different formatting (for example, `example.com` vs. `www.example.com`), or extra/missing characters will cause the lookup to miss a valid match. Normalize your lookup values to the same format on both sides before running.

**Example: cross-reference new leads against your existing Google Sheets database**

To avoid re-building contacts already in your Google Sheets master sheet, use **Lookup row** to check each row in Clay before running further enrichment:

1.  Make sure your Google Sheet has a column with a unique identifier (for example, a **Domain** or **Email** column).
2.  Add a **Lookup row** enrichment to your Clay table.
3.  Set **Lookup Column** to the matching column in your sheet (for example, `Domain`).
4.  Map **Lookup value** to the corresponding column in your Clay table.
5.  Under **Fields to return**, select the fields you want pulled from the matched row (for example, lead names or contact details).
6.  If a match is found, the selected fields are returned. If no match is found, the cell is empty — use this as a [run condition](conditional-runs.md) to skip enrichment for rows already in your database.

### `Action` Update rows

Update one or more rows in a Google Sheet by first looking up which rows to change, then overwriting the specified columns with new values.

**Note:** Update rows replaces the older **Lookup, Add, or Update Row** action, which is now deprecated in Clay. Existing columns using the old action will continue to work, but use **Update rows** for all new work. Unlike the old combined action, **Update rows** handles the update step only — if no matching row is found, the action completes with `updated_rows: 0` and does not insert a new row. To replicate the old add-or-update behavior, use two enrichments with [run conditions](conditional-runs.md): an **Update rows** enrichment to update matching rows, and an **Add row** enrichment set to run only when **Update rows** returns no matches (for example, when `updated_rows` equals `0`).

**Important:** Update rows always overwrites the mapped columns with the values you provide — it does not check whether the existing cell content has changed first. Every time the action runs, it writes the mapped values regardless of what is already in the sheet.

**How to set it up**

1.  In your Clay table, click **Add Enrichment** and search for **Google Sheets**.
2.  Select **Update rows**.
3.  Connect your Google account if you haven't already. The connected account must have **edit access** to the spreadsheet.
4.  Paste your **Google Spreadsheet URL** and select the **Sheet ID** (tab) to update.
5.  Set the **Lookup column** — the column Clay uses to find the row(s) to update.
6.  Map the **Lookup value** to a column in your Clay table (for example, an email or domain).
7.  Under **Update fields**, map the column values you want to write.
8.  If your lookup value might match more than one row and you want to update all of them, enable **Update multiple rows?**. If this is disabled and multiple rows match, the action returns an error instead of updating.
9.  Click **Save** and run the enrichment.

**Inputs**

-   **Google Spreadsheet URL** — Must be a spreadsheet the connected Google account has edit access to.
-   **Sheet ID** — The specific tab within the spreadsheet to update.
-   **Lookup column** — The column Clay searches to find matching rows (case-insensitive).
-   **Lookup value** — The value to match, mapped from a column in your Clay table.
-   **Update multiple rows?** *(Optional)* — When enabled, all rows matching the lookup value are updated. When disabled (default), the action returns an error if more than one row matches.
-   **[Column name fields]** — One optional field per column in your sheet. Set values only for the columns you want to overwrite; leave others blank.

**What it returns**

The action reports how many rows and cells were updated, the row indices changed, and a link to the spreadsheet. If no rows match the lookup value, the action completes successfully with `updated_rows: 0`.

### **Run settings**

-   **Auto-update**
-   **Only run if:** The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))

## Troubleshooting

### 401 error when connecting your Google account

If you see a **401 error** from Google when connecting your Google account to Clay (for example, "The server cannot process the request because it is malformed"), Google is blocking Clay's authorization request. This is most commonly caused by a Google Workspace admin restriction on your account.

-   **If you're on a personal Google account**, try disconnecting and reconnecting your Google account. In Clay, go to your workspace `Settings` → `Connections`, remove the Google account, and re-add it.

-   **If you're on a Google Workspace (company) account**, your Google Workspace admin needs to add Clay as a trusted app:

    1.  In the [Google Workspace Admin Panel](https://admin.google.com/), go to `Security` → `API Controls` → `App Access Control`.
    2.  Click `Configure new app`.
    3.  Search for `Clay` and select it from the results.
    4.  Choose which org units should have access, then click `Continue`.
    5.  Select `Trusted` under **Access to Google Data** and click `Continue`.
    6.  Review the summary and click `Finish`.

    **Note:** Changes in Google Admin can take up to 24 hours to apply. Once complete, return to Clay and reconnect your Google account.

### Sheet ID and column mapping fields are not visible

If you open a Google Sheets action or source and the **Sheet ID** or column mapping fields do not appear, the most likely cause is that the connected Google account does not have access to the spreadsheet — for example, if you connected a different Google account than the one that owns or was shared on the sheet.

**To fix:** In Clay, go to your workspace `Settings` → `Connections`, remove the Google Sheets connection, and reconnect with the Google account that has access to the spreadsheet. Once reconnected, the Sheet ID and column mapping fields will appear.

### "Only [name] can select files with this account" when selecting a spreadsheet

If you see the message `Only [name] can select files with this account. Connect your own Google account to select a spreadsheet.` under the **Select a spreadsheet** button (or under the spreadsheet you already selected), the Google account chosen in the account dropdown was connected by a teammate and only lets Clay open files picked through Clay. Google's file picker only works for the person who connected that kind of Google account, so you can't pick a spreadsheet with a teammate's account.

**To fix:**

1.  Click **Manage accounts** in the message to open your workspace's account settings for Google Sheets.
2.  Connect your own Google account.
3.  Return to the Google Sheets source or enrichment, select your own Google account in the account dropdown, then select your spreadsheet.

If Clay can't load the teammate's name, the message reads `Only the person who connected this account can select files with it.` The same message appears on Google Docs, Google Slides, and folder pickers, with "document", "presentation", or "folder" in place of "spreadsheet".

### Lookup rows are slow or return errors

If rows using a **Look up row** or **Update rows** enrichment run slowly or fail with errors, the Google Sheets API rate limit is the most likely cause. According to Google's published API documentation, the Google Sheets API enforces a default limit of 300 read requests per minute per project. When Clay's integration exceeds this limit, Google temporarily blocks further requests until the quota resets — typically after one minute.

Clay automatically retries rate-limited requests using exponential backoff, so most quota errors resolve without manual intervention. If rows remain in an error state after automatic retries are exhausted, re-running them after a brief pause will usually succeed once the quota window has reset.

### The "Lookup, Add, or Update Row" enrichment is missing — how do I add or update a row?

The **Lookup, Add, or Update Row** enrichment is deprecated and is no longer available for new columns. To add a row if it doesn't exist in your Google Sheet, or update it if it does (upsert behavior), use two enrichment columns with mutually exclusive run conditions:

1. Add an **Update rows** enrichment column. When Clay finds a matching row, it updates it and the action returns `updated_rows: 1`. When no match is found, the action completes successfully with `updated_rows: 0` — no row is inserted.
2. Add an **Add row** enrichment column. In its **Run settings**, add a conditional run so it fires only when the **Update rows** column returns `updated_rows` equal to `0`.

With this setup, each record is updated if it already exists in the sheet, or added as a new row if it doesn't — never both. If you have existing columns using the old **Lookup, Add, or Update Row** enrichment, they will continue to work. Use the two-column approach above for any new add-or-update workflows.

### Rows written to Google Sheets from a workflow are out of order or mixed together

If you write rows to a Google Sheet at the end of a Clay workflow with the Google Sheets **Add row** step, rows can appear in a different order than you sent them, or one person's rows (for example, their work and education history) can be interleaved with another person's. It can look like rows are being overwritten, but the **Add row** action never overwrites existing rows: it uses Google's append operation with the insert-rows option, which adds each new row after the last row of the table Google detects on the sheet. Clay never picks a row number.

Rows written by **Add row** end up out of order or mixed together for these reasons:

-   **Parallel writes:** In a workflow, records run up to 5 at a time in parallel, and separate workflow runs can overlap. Each row lands in the order its write finishes, not the order it was sent.
-   **Sheet layout:** Google finds "the end of the table" by scanning from cell A1 of the sheet. Blank rows or columns, headers that aren't in row 1, or other content below your data can make new rows land in unexpected places.
-   **Header changes during a run:** **Add row** matches values to columns by exact header name, and Clay caches the sheet's header row for 3 minutes. Renaming or reordering headers while a run is in progress can put values in the wrong columns.

To keep rows written by the **Add row** step together and in order:

1.  **Keep the sheet as one clean table.** Put headers in row 1, leave no blank rows or columns, keep nothing below the data, and don't rename or reorder headers while runs are active. After changing headers, wait at least 3 minutes before writing again.
2.  **Map a sort key.** Add a column such as a row number or a unique person ID (for example, email address or profile URL) to the sheet and map it in the **Add row** step, so you can sort the sheet back into input order and group each person's rows together.
3.  **Turn on batching in the workflow.** On the Google Sheets **Add row** step, turn on **Run in batches** and set **Number of runs per batch** (up to 100). Records in the same batch are written in a single append, so they land together as one block of rows. Separate batches and overlapping workflow runs can still arrive in any order, so keep the sort key from step 2 if you need strict ordering.
