---
title: Table columns
description: Learn how to navigate columns in your Clay table, including column types, system columns (Created At and Updated At), limits, child column mapping, whether you can choose which field an enrichment cell displays, how to split a text address into separate street, city, state, country, and ZIP code columns, how to fix enrichment inputs flagged as an invalid domain or social profile URL, how to resolve circular dependency errors, and what the icons in a column header mean.
last_synced: 2026-04-26T01:40:46.052Z
---

# Table columns

Learn how to navigate columns in your Clay table.

## Column data types

There are a data types you can specify for your column. Here's a high level overview of each one:

-   **Text:** Accepts text inputs. You can use this for text fields, summaries, or descriptions
-   **URL:** Takes in links and will open the link if you click on the cell.
-   **Checkbox:** A true/false field that displays a checkbox. Ideal for conditional runs.
-   **Select:** Select from a list of predefined tags. This is useful for categorizing your contacts and companies.
    -   You can also split into views: create a view for each Select option with one click to slice your table by things like Account Tier or Segment.
-   **Multi-select:** Select multiple options from a list of predefined tags. Similar to Select, but allows choosing more than one tag per cell.
-   **Number:** Allows numerical values to be entered, ideal for ISO time measurements, lead scores, or revenue measurements.
-   **Date:** Accepts a date and time range.
-   **Currency:** Express your values in currency amounts.
-   **Assigned To:** Tag anyone in your Clay workspace.
-   **Email:** Accepts any email address input.
-   **Image from URL:** Upload image URLs for easy retrieval.

## What the icons in a column header mean

Each column header in a Clay table shows one or more small icons to the left of the column name. These column header icons tell you what kind of data the column holds and where its values come from. The Extract, data type, Formula, merge, and waterfall icons don't show a tooltip when you hover over them, so use this section to identify them.

### Extract icon: the column was extracted from another column

The Extract icon looks like three horizontal lines with an arrow pointing right (≡→). It appears on many columns in a typical table. The Extract icon means the column's values were pulled out of another column's result, rather than typed in or calculated. Clay shows the Extract icon on any column whose formula only points to a field inside another column's result.

You'll see the Extract icon on columns extracted from:

-   **The table's source.** For example, when a source such as a local business search fills in **Name**, **Google Maps URL**, and **Description**, each of those fields is extracted into its own column from the source column.
-   **An enrichment's result.** For example, a field you added as its own column from an enrichment or Use AI cell using `Add to column` (see [Create child columns from a parent column](#create-child-columns-from-a-parent-column)).
-   **A waterfall provider's result.** For example, a URL field pulled from one provider column inside an enrichment waterfall.
-   **A lookup to another table.** A field you extract from a [Lookup Rows](lookup-rows.md) column's result shows the Extract icon. The Lookup Rows column itself shows the lookup action's icon instead.

To see which column an extracted column comes from, click the column header and select `Go to parent column`.

### Data type icons next to the column name

Next to the Extract icon (or on its own), each column header shows the column's [data type](#column-data-types) icon. The following list shows the icon for each data type:

-   **Text:** T
-   **Number:** #
-   **URL:** link (chain) icon
-   **Email:** @
-   **Date:** calendar
-   **Checkbox:** checked box
-   **Select:** circle with a check mark
-   **Multi-select:** list with check marks
-   **Currency:** $
-   **Assigned To:** person
-   **Image from URL:** image

For example, a header with the Extract icon followed by a link icon is a URL column extracted from another column's result.

Enrichment, waterfall provider, and source columns show the provider's or source's logo instead of a data type icon.

### Formula, merge, waterfall, and auto-dedupe icons

Other column header icons you may see:

-   **Formula icon (ƒ):** the column is a formula that calculates a value, rather than extracting a single field from another column.
-   **Merge icon (two arrows joining into one):** the column is the merged result column of an enrichment waterfall, which holds the final value from the waterfall's providers. It appears with the column's data type icon, for example a merge icon followed by T for a text result.
-   **Waterfall icon:** appears on the tab above a group of waterfall columns. Expand the waterfall to see the provider columns and the merged result column inside it.
-   **Auto-dedupe icon (two arrows pointing toward a line):** the table automatically dedupes rows on this column. Hover over it to see "Auto-dedupe is enabled on this column." See [Dedupe columns](#dedupe-columns).

## System columns: Created At and Updated At

Every Clay table includes two automatically maintained system columns: **Created At** and **Updated At**. These columns are hidden by default — to show them, open the columns panel (click the column count button in the toolbar) and toggle them on.

-   **Created At**: Records when a row was first added to the table.
-   **Updated At**: Records the most recent time any cell in the row changed. Clay automatically stamps a new value here whenever any column in the row is modified.

Both fields are system-managed: you cannot delete them, edit their settings, or manually change their values.

### Show the Created At column on all tables

There is no workspace or account setting that shows the **Created At** (or **Updated At**) column on all tables by default. Clay hides both system columns automatically on every new table and on every new view you add to an existing table.

Column visibility is saved per view, so you need to unhide **Created At** once in each view where you want to see it:

1.  Open the table and switch to the view you want to change.
2.  Click the column count button in the toolbar (for example, **15/31 columns**) to open the columns panel.
3.  Find **Created At** in the list and toggle it on.

**Created At** now appears in that view. Other views of the same table, and other tables, keep it hidden until you unhide it there too.

If you create new tables often, set up one table with **Created At** visible and duplicate it whenever you need a new table. Duplicating a table (or a workbook) copies each view's column visibility, so **Created At** stays visible in the copy.

### Tracking who created a row

Clay's system columns record *when* rows were created and modified, but there is no built-in column that records *who* added a row to the table. If you need to track which team member or process created each record, add a **Text** column (click **Add column** → select **Text**) and manually enter the creator's name for each row as records are added.

### Integration mapping limitation

**Updated At** and **Created At** are not available in the column picker when mapping Clay columns to an external integration — this applies to all integrations, including Google Sheets, Salesforce, and others. The mapping UI removes them from the selectable field list.

This is by design. Because Clay automatically overwrites **Updated At** on every record change, using it as an outbound mapping target creates an infinite loop risk: any column change updates **Updated At**, which re-triggers the outbound sync, which modifies more columns, which changes **Updated At** again — and the cycle repeats. See [Infinite loops](infinite-loops.md) for how to recognize and stop loop patterns.

If you need to push a timestamp to an external platform that reflects when a record was processed, create a separate column to hold that value — for example, a formula column or a manually set date column — and map that column to your destination instead.

## Add columns

You can add a new column to your table in a few ways:

-   Scroll to the right of your table and select `Add column`.
-   Open the dropdown menu for an existing column and choose `Insert right` or `Insert left` to access the column creation dropdown.
-   In the column creation dropdown, you can either:
    -   Specify the **data type** for your new column (e.g., Text, Number, Date).
    -   Perform advanced actions, such as:
        -   **Use AI** for AI data processing or research
        -   Select **Message drafting**, **Enrichment waterfall**, or **Formula** for specific calculations or actions.
        -   **Merge columns** to combine data from multiple columns.

### Switching column data type

You can switch the data type of your column within your table. To do this:

1.  Click the header of the column you want to change and select **Edit column** from the dropdown.
2.  In the column settings panel, open the **Data type** dropdown and select the new data type.
3.  Click **Save**, or click **Save and don't run enrichments** to save the new data type without re-running the enrichment columns that depend on this column.

Changing a column's data type doesn't rewrite the values already stored in its cells.

### Enrichment says a company domain or social profile URL input is invalid

When you map a column to an enrichment input that expects a company domain or a person's social profile URL, Clay checks the values in that column against the format the input expects. If some values don't match, Clay shows the warning **"Some rows may not resemble a {input name}"**, and the enrichment fails on rows whose value isn't in a valid format.

The formats each input expects:

-   **Company domain:** a valid domain or URL, such as `example.com` or `https://example.com`.
-   **Social profile URL:** a person's profile URL from the professional network, including the `/in/` profile path (for example, `.../in/jane-doe`). Company page URLs and other non-profile links aren't accepted.

To fix rows flagged as an invalid domain or social profile URL, check the values in the flagged rows of your input column and correct them to match these formats. Switching the input column's data type (for example, from **Text** to **URL**) doesn't change the value Clay sends to the enrichment. A value that's in an invalid format stays invalid until you correct the value itself.

## Column input types

There are two types of input formats available for columns:

-   Text with tokens
-   Formulas

By default, columns are set to the **Text with tokens** input format.

### Switching column input types

You can switch the data type of your column within your table. To do this:

1.  Click on the header of the column you want to edit to access the dropdown menu.
2.  Select `Edit column` from the dropdown.
3.  Click on the gear icon and select your new input type.
4.  Press `Save settings` to save your changes.

## Column limits

Each Clay table enforces two independent column limits — one for the total number of columns and one specifically for enrichment columns.

-   Clay tables have a default column limit of **100** (all column types combined).
-   The default enrichment column limit is **40**. Enrichment columns count toward both the enrichment limit and the total column limit.
-   Eligible phone and email waterfall action columns automatically add one slot each to that table’s enrichment limit, up to 20 extra slots. This can bring the default limit of 40 to 60.
-   Note: Enterprise Plans may have custom column limits. Each limit (total and enrichment) is set independently — a custom total column limit does not automatically raise the enrichment column limit.
-   Columns that [Send table data](send-table-data.md) creates through **Auto-extract new columns** count toward the total column limit. The limit is checked against all the new columns one Send table data column needs to create at once: if they would put the table over its column limit, none of them are created. See [Send table data troubleshooting](send-table-data.md#best-practices--troubleshooting).

### “This table has reached its column limit”

The table has reached its total column limit. Check the total in the **Columns** toolbar button, including hidden columns. Delete unneeded columns or split the work across tables. Hiding a column keeps it in the total.

### "Cannot create new computable field due to table size limit"

If you see the error **"Table cannot create new computable field due to table size limit"** — whether you're adding a new enrichment column, connecting a new data source, or saving a workflow as a Function ("Replace columns with function") — your table has reached its enrichment column limit (40 by default). Despite the phrase "table size," this error is about column count — not row count or data volume. It can appear even on a table that has very few or no rows.

The error message includes the ID of the affected table. If that table ID does not match the table you are currently editing, the enrichment limit has been reached on a different table in your workbook — for example, a company table or reference table that your current table reads from via a Lookup Rows or Company Lookup action. Open your workbook, navigate to the table shown in the error message, and resolve the enrichment column count there (delete or consolidate columns on that table, not the one you started from). If you cannot identify the table by its ID, contact support and share the table ID from the error message.

You may also see **“You have reached the limit for enrichment columns in this table”** or **“This table has reached the [N] enrichment columns limit”**, where [N] is your table’s current limit. These messages refer to the enrichment cap. Removing a plain input column can free total capacity, while removing an eligible enrichment or source column frees room under the enrichment cap.

Enrichment (action) columns include columns that run integrations, waterfalls, AI enrichments, lookups, or other data actions. Source columns also take up slots under this limit. A custom total column limit leaves the enrichment limit unchanged.

**To resolve this:**

-   **Delete unused enrichment columns.** Click the column header dropdown → `Delete column` for any enrichment columns you no longer need. Hidden enrichment columns still count toward the limit, so open the columns panel to check for any hidden ones.
-   **Consolidate with Functions.** [Functions](https://university.clay.com/docs/functions) run multiple enrichment steps in a background mini-table and return a single column to your main table — collapsing 20–50 enrichment columns into one. This is the most effective way to stay within the limit while keeping your workflows intact.
-   **Split the work across tables.** Use [Send table data](send-table-data.md) to send the identifiers you need to a second table. Run additional enrichments there using that table’s own column limits.
-   **Request a higher limit.** Contact Clay support to ask about a custom limit for your workspace.

#### "Cannot create new computable field" when saving a people search to a table

If you see **"Table '…' cannot create new computable field due to table size limit"** after you start a people search from a company table and click **Save to table**, the table that hit the limit is usually your **company table**, not the new people table. When you create a people search from a company table, Clay adds an **Update People Search** enrichment column to the company table. This column keeps the company table linked to the new people table. If the company table is already at its enrichment column limit (40 by default), there's no room for the Update People Search column, so Clay shows this error. The table ID in the error message is the ID of your company table.

To fix the "cannot create new computable field" error on a people search:

1.  Open the company table you started the people search from.
2.  Delete enrichment columns you no longer need (or consolidate them into a Function) so the company table is below its enrichment column limit (40 by default).
3.  Run the people search from the company table again.

Clay creates the people table before it adds the Update People Search column to the company table. So before you run the search again, check your workbook for a people table left over from the failed attempt. That way you don't end up with two copies.

### "You have reached the maximum number of columns allowed"

If you try to add a waterfall (for example a Work Email, Personal Email, or Mobile Phone waterfall) and see **"You have reached the maximum number of columns allowed (N total columns, M action columns). Please delete some columns before adding new ones."**, the new waterfall would take your table over one of its column limits. N is your table's total column limit (100 by default) and M is its action (enrichment) column limit. The error appears if either limit would be exceeded, and Clay checks every column the new waterfall needs before creating any of them. That means the error can appear even when your table is still below N columns.

**Why waterfalls use up so many columns.** Each provider in a waterfall is its own column in your table. When validation is turned on, each provider also gets its own validation column. Clay also adds one merge column that holds the final result. All of these columns count toward your table's column limits.

**Example:** A Mobile Phone waterfall with 15 providers and validation turned on uses 15 provider columns + 15 validation columns + 1 merge column = **31 columns**. Removing 10 providers you don't need frees up 20 of those columns.

**Swap providers at the column limit.** Remove the old providers and add their replacements in the same edit. The replacements can use the slots freed in that edit, including validation slots. The number of new total columns and new action columns must each fit within the corresponding slots being freed. If the save shows **Failed to update waterfall** at the limit, remove more providers in the same edit or free other columns first.

**How to read the column count in the toolbar.** The columns button in the table toolbar (for example **75/75 columns**) shows how many columns are visible in the current view out of all columns in the table, including hidden ones. It doesn't show your column limit. **75/75 columns** means the table has 75 columns and none of them are hidden.

**To free up columns from a waterfall, remove the providers you don't need:**

1.  Click the waterfall's header and select **Edit column** (or click the waterfall tab and select **Edit group**).
2.  In the panel that opens on the right, click the **Full configuration** tab.
3.  In the waterfall sequence, click the trash (delete) icon next to each provider you want to remove.
4.  Click **Save**.

Clay deletes each removed provider's column and its validation column from the table. Turning off validation also frees the validation columns while keeping the providers. To decide which providers to keep, check which ones actually return results in your table. Removing providers that rarely return results frees up far more space than deleting columns one at a time. Before you delete any columns, check whether another table looks up data from this one, because a dependency like that isn't visible from this table. See [Editing an existing waterfall](building-a-data-waterfall.md#editing-an-existing-waterfall) for more about changing a waterfall's providers.

If you still need more columns after cleaning up, contact support. Clay support can raise the column limits for your workspace.

## Create child columns from a parent column

When you enrich data within Clay, your results will be presented as arrays of data, which sometimes includes nested endpoints. You can create individual child columns by mapping specific endpoints from the parent column's enrichment.

### Add a new child column

To create a new column with an endpoint from an enrichment (parent column):

1.  Click on the cell of the enrichment containing the endpoint you want to use. This will open the **Cell details** panel on the right.
2.  Hover over the endpoint you want to map out and to the right click `Add to column`.
3.  In the **Add description as new column** section, enter your column description and click `Create column` to generate a new column.

### Can I choose which field an enrichment cell displays?

No. You can't change which output field an enrichment column shows in its cells. Each enrichment sets its own cell preview. For example, a People Data Labs person enrichment shows the person's name when it finds a match, or **No Match Found** when it doesn't. No column setting lets you swap that preview for another field, such as the mobile phone number.

To see a different field, such as the mobile phone number, in the table, add that field as its own child column:

1.  Click a populated cell in the enrichment column to open the **Cell details** panel on the right.
2.  Hover over the field you want, for example the mobile phone number, and click `Add to column`.
3.  Click `Create column`.

The new column shows only that field for every row the enrichment has run on. The enrichment column itself still shows its default preview.

### Map child columns to an existing column

To map an endpoint from an enrichment to an existing column:

1.  Click on the cell of the enrichment containing the endpoint you want to use. This will open the **Cell details** panel on the right.
2.  Hover over the desired endpoint and click `Add to column` on the right.
3.  Under **Map to an existing column**, click on the column you want to map this enrichment endpoint to. What happens depends on the destination column's current state:
    -   **If the destination column has no formula** (for example, values you entered manually or imported from a CSV), Clay replaces the column with a formula referencing the new source column. Clay shows a **"Data overwrite"** warning before proceeding. If you confirm, that column will be blank for any rows where the new source column is empty — including rows from a different source in a multi-source table. **This cannot be undone.**
    -   **If the destination column already has a formula**, Clay automatically applies a waterfall pattern — the new source column is appended as a fallback, so existing data is preserved.

**To keep manually entered or CSV-imported data while also bringing in new enrichment data:** Instead of mapping to the existing column, use **Create new column** to extract the incoming field into a separate column. Then add a [Merge column](#merge-columns) that references both the original column and the new one — it returns the first non-empty value per row, preserving whichever source has data.

### Split an address into separate street, city, state, country, and ZIP code columns

You can only create child columns from a cell that holds structured data, such as an enrichment or Use AI result. If your address lives in a plain **Text** or formula column (for example, an "Address Locations" column holding a string like `Brooklyn, NY 11222, US`), clicking a cell doesn't open a **Cell details** panel with sub-fields, so there's nothing to add as a column. Formulas that split the address by comma position also break when part of the address is missing (for example, no street) or when the address uses an international format.

To get separate street address, city, state, country, and zip code columns from a text address, have a Use AI column parse the address into named output fields, then add each field as its own column:

1.  Click `Add column` and select `Use AI`.
2.  Switch to the `Configure` tab and choose the **Create or modify content** use case. Parsing an address doesn't need web access.
3.  Write a prompt that tells the model to split the address into its parts by meaning rather than by comma position, and to leave a part empty when it isn't in the address. Insert your address column into the prompt by typing `/` and selecting the column. Text that only looks like `/Address Locations` (for example, pasted from somewhere else) isn't a column reference, and the model won't receive the address.
4.  Open **Define outputs**, set **Output format** to **Fields**, and add one field for each part you want — for example, `streetAddress`, `city`, `stateOrRegion`, `country`, and `postalCode`.
5.  Save and run the column.
6.  Click any result cell in the Use AI column to open the **Cell details** panel. For each field, hover over it, click `Add to column`, and click `Create column`.

Each address part, such as city or zip code, now appears in its own column and fills in for every row the Use AI column has run on. See [Use AI](use-ai-integration-overview.md) for more on prompts, models, and output fields.

### “Cannot duplicate this column type”

Clay could not copy the selected column’s configuration as an enrichment. To reuse an enrichment, start from its original action column. To reuse a source or a plain input column’s setup, add the appropriate source or column directly. If the error is **“Source column not found”**, refresh the table and check that the column you selected still exists.

### Duplicate an enrichment with child output columns

From the enrichment column’s menu, select **Duplicate**. The copy appears immediately to the right of the original in your current view. Existing child output columns stay linked to the original. To check the link, open a child column’s menu and select **Go to parent column**, or **Show parent column** if it is hidden.

To create separate child columns for the copy, open one of its populated cells and use **Add to column** on each output you want to extract. See [Create child columns from a parent column](#create-child-columns-from-a-parent-column).

### Circular dependency error

If Clay blocks the save with a **Circular dependency error**, or you see a **"Dag is cyclical"** error (status 400) while a column is updating, it means two or more columns reference each other — directly or indirectly — creating a loop. Clay blocks the update or save to prevent an infinite dependency cycle.

A common example: you have a "Postal Code" column and a "Postal Code (AI Fallback)" column whose formula reads from "Postal Code." If you then try to update "Postal Code" to pull from "Postal Code (AI Fallback)," the cycle closes and Clay returns this error.

**How to fix it:**

-   Map the enrichment result to a **new column** instead of the existing destination.
-   Or, open the enrichment(s) that reference the destination column as an input and remove that reference, then re-map.
-   **Or, use a Merge column** if your goal is to fill blank values in a primary column using a fallback AI column. Create a new [Merge column](#merge-columns) that lists the primary column first and the fallback column second — it returns the first non-empty value per row, so rows with existing data are unchanged and blank rows fall back to the AI-generated value. Make sure neither of the two input columns references the new Merge column back, so the dependency graph stays acyclic.

To visualize the full dependency chain and identify where the loop originates, open **Graph view**: click the view selector dropdown in your table toolbar and choose **Graph view**.

When the dialog names columns, it lists inputs that already depend on the column you are editing. **I understand these changes were not saved.** dismisses the dialog. References in [run conditions](conditional-runs.md#circular-dependency-error-when-setting-a-run-condition) can also create a loop.

**Example:** A Mobile Phone waterfall reads an email from a HubSpot **Update object** column. Mapping the Mobile Phone result back into that same HubSpot column creates a loop. Change the waterfall to use the original email column, then add the Mobile Phone mapping to HubSpot.

After you change the waterfall’s input, choose **Save and don't run** to keep existing results and skip the immediate run. Future runs use the new input.

### Find the parent column of your child column

You can identify the parent column of a child column to better understand its data context. Follow these steps:

1.  Click on the child column to open the dropdown menu.
2.  Within the menu, select `Go to parent column`.

## Sort columns

You can sort your table by any column to arrange rows in ascending (A → Z / 0 → 9) or descending (Z → A / 9 → 0) order. Sorts are view-specific — each view of a table can have its own independent sort configuration.

### Sort by a single column

Click a column header to open its dropdown menu and select **Sort A → Z** or **Sort Z → A**. The table immediately reorders all rows by that column's values.

### Sort by multiple columns

When you apply more than one sort, Clay applies them **in priority order**: the first (top) sort arranges all rows, and each additional sort only reorders rows that have the **same value** for every higher-priority sort column. This is the same behavior as an `ORDER BY col1, col2, col3` clause in a database.

**Example:** If your view has three sorts active —

1.  Competitor Status (Z → A) — highest priority
2.  Hiring Sales (Z → A)
3.  Has RevOps (A → Z) — lowest priority

— then all rows are arranged by Competitor Status first. Within any group of rows that share the same Competitor Status value, those rows are further sorted by Hiring Sales. Within rows that share both the same Competitor Status and Hiring Sales value, Has RevOps then determines the order.

**This is expected behavior, not a bug.** If a column's sort appears to have no effect, it means the higher-priority sort columns have unique values for every row — there are no ties to break. If a sort looks correct for some rows but then jumps to different values for others — for example, a **Created At** date sort where dates appear in order for the first several rows, then reset to earlier dates — another sort is grouping rows by a different column first; your lower-priority sort only orders rows *within* each group, not across the whole table. To sort the entire table by a single column, open the **Sort** panel and remove all higher-priority sorts.

To manage multiple sorts:

1.  Click the **Sort** button in the table toolbar (it shows the number of active sorts when any are applied, e.g., **2 sorts**).
2.  Click **Add sort** to add another column and direction.
3.  **Drag** sort items up or down to change their priority — the topmost item always has the highest priority.
4.  Click the **×** on a sort item to remove it.

## Table views

A table view saves its own filters, sorts, and column visibility. Clay saves changes to the view as you make them. Switching views changes what you see while keeping the same underlying rows.

To make a copy of a view, right-click its tab and select **Duplicate view**. Adjust the copy's [filters](#filter-rows), [sorts](#sort-columns), or [visible columns](#hiding-columns) without changing the original. To export the visible rows and columns, see [Download as a CSV](https://university.clay.com/lessons/download-as-a-csv-clay-101).

## Filter rows

You can filter your table to show only rows that match specific criteria. Filters are view-specific — each view of a table can have its own independent filter configuration.

**Filters are display-only.** They control which rows appear in the current view; they do not delete, move, or modify any rows. Every row remains in your table regardless of the active filter — rows that don't match are hidden from the view but are still stored.

### Apply a filter

1.  Click the **Filter** button (funnel icon) in the table toolbar, above the rows.
2.  Click **Add filter** and select a column to filter by.
3.  Choose a comparison operator (e.g., **is**, **contains**, **is not empty**) and enter a value. The operators shown depend on the column's data type: Number (#) columns include numeric operators such as **is greater than** and **is less than**, while Text columns include string operators such as **contains**. If an expected numeric operator isn't visible, check that the column is set to the **Number** type. See [Comparison operators](comparison-operators.md) for a full reference.
4.  To add more conditions, click **Add filter** again. Each new condition is joined to the others with an **And** or **Or** dropdown at the start of its row. See [Combine table filters with And or Or](#combine-table-filters-with-and-or-or) below.
5.  To remove a single filter, click the **×** next to it. To remove all filters, click **Clear filters**.

### Combine table filters with And or Or

When a table filter has more than one condition, the first condition starts with **Where**. Every condition after it starts with an **And** / **Or** dropdown that controls how the conditions are combined:

-   **And:** a row appears only if it matches **all** of the conditions.
-   **Or:** a row appears if it matches **any one** of the conditions.

All conditions at the same level share one And/Or setting. Changing the dropdown on any row changes it for every condition at that level. To mix And and Or logic, click **Add filter group**. Each filter group has its own And/Or setting.

**Excluding several values with "does not contain":** to hide rows that contain any of several words, join the **does not contain** conditions with **And**. With **Or**, a row only has to pass one condition to stay visible. For example, with Job Title **does not contain** `intern` **Or** Job Title **does not contain** `consultant`, a "Biology Intern" row still appears because it doesn't contain "consultant". If your filter hides no rows (for example, the row count still shows **919 / 919 rows**), check that the dropdown between your **does not contain** conditions is set to **And**.

**"does not contain" matches partial words and ignores capitalization.** The value can appear anywhere in the cell. For example, **does not contain** `intern` hides "Biology Intern", but it also hides "Internal Audit Manager" and "International Sales Director".

### Check whether a filter is active

When a filter is active, the **Filter** button in the toolbar shows the active filter count, and the row count displays as **X / Y rows** — X is the number of rows passing the filter, Y is the total. If Y is higher than X, some rows are being hidden by the active filter.

### Filters and source row limits

A source's row limit controls how many records Clay fetches from the external system **before** any view filter is applied. If your source fetches 10 rows and all 10 happen to be filtered out by your view filter, the table shows 0 / 10 rows — Clay does not automatically fetch more rows to compensate for filtered-out ones. To see more matching rows in this situation, increase the source limit so Clay retrieves a larger pool of records.

### Source filter changes and existing rows

Changing a source's import filter (the filter configured in the source setup) does **not** retroactively remove rows already in your table — those rows remain as-is, and only future source runs apply the updated criteria. See [Sources](sources.md#will-rows-already-in-my-table-be-removed-if-they-no-longer-match-the-source-filter) for full details.

## Hiding columns

You can hide a column to help simplify your table view. This is helpful when you want to hide parent columns.

To hide a column:

1.  Click on the header of the column you want to hide to access the dropdown menu.
2.  Within the menu, select `Hide`.

**Important:** Hiding a column only removes it from the current view — it does **not** disable the column's auto-run setting. A hidden column with auto-run enabled will still run automatically and consume credits whenever rows are added or edited. To stop a column from running, open it in `Edit column` → `Run settings` and toggle auto-run off. To access a hidden column's settings, temporarily unhide it using the columns panel, or switch to a view where it is visible.

### Unhide a column

When a column is hidden, it disappears from the table entirely — there is no header to click on. To bring it back, use the columns panel:

1.  Click the **columns button** in the table toolbar (shown as "N/N columns", for example **12/38 columns**).
2.  In the panel that opens, find the column you want to restore. Hidden columns display a closed-eye icon next to their name.
3.  Click the eye icon next to the column to make it visible again.

## Merge columns

You can merge data from multiple columns into a new column. "Merge columns" uses a **waterfall** pattern — it returns the **first non-empty value** from the columns in your formula. For example, if Column A is empty, Clay falls back to Column B, then Column C, and so on. This is ideal for coalescing a single value from multiple data providers (such as finding the best available LinkedIn URL across several enrichment sources).

1.  Click `Add column` → `Merge columns`.
2.  Select a `Data type` from the dropdown.
3.  In the formula field, type `/` to open the column picker and select each column you want to include as a fallback step.
4.  Click `Save`.

**Note:** There is no "List" column data type in Clay. A Merge column always returns a **single value** (the first non-empty result across your columns), not an array of all values.

If you need to collect **all values** from multiple columns into a list — for example, to gather LinkedIn URLs from five separate columns so you can send each URL as its own row to another table — use a formula column with array syntax instead:

1.  Add a new column and choose a data type (e.g., **Text**).
2.  Switch its input type to **Formula**: click the column header → **Edit column** → gear icon → select **Formula**.
3.  Write your array formula by wrapping column references in square brackets, separated by commas. Type `/` to insert each column reference. For example: `[{{LinkedIn URL 1}}, {{LinkedIn URL 2}}, {{LinkedIn URL 3}}]`
4.  Click **Save settings**. Each cell will now contain a list of all the included values.
5.  To send each list item as a separate row to another table: click a populated cell → **Cell details** → **Take action on list** → **Write each item to new row in other table**.

**Tip:** If you plan to use a merged column for deduplication, make sure all enrichment columns feeding it have run and are not stale. A stale upstream column causes the merged column itself to become stale, which causes auto-dedupe to skip it.

### Troubleshooting merge columns

**The merge column stays empty even though upstream columns have data.** The most common cause is stale upstream columns. A Merge column returns the first non-empty value from the columns in its formula, but only reflects current data. If an upstream column shows the out-of-date indicator (the clock icon), re-run it first: click the column header and select **Run column → Run [N] empty or out-of-date rows**. Once the upstream column refreshes, the merge column will pick up the new value.

**The merge column doesn't update after new upstream data arrives.** If auto-run is disabled at the table level, downstream columns — including Merge columns — won't update automatically when upstream data changes. To re-enable: click the `⛭` icon in the top toolbar → toggle **Auto-run** on, then choose **Update cells** to immediately process rows that are out of date. See [Auto-run](auto-run.md) for details on table-level and column-level auto-run.

**The merge column is only partially populated.** If some rows have a value but others don't, check that all upstream columns have finished running. A Merge column that depends on an incomplete enrichment or waterfall column stays empty on those rows until the upstream column produces a result.

## Dedupe columns

You can dedupe your rows based on a specific column's values.

**Note:** Column deduplication removes duplicate **rows** from the table. If you want to deduplicate items within a list stored inside a single cell (for example, an array of domains), use the **Normalize and Deduplicate a List** enrichment instead — see [Clay formatters overview](https://university.clay.com/docs/clay-formatters-integration-overview) for details.

To dedupe a column:

1.  Click on the header of the column you want to dedupe to access the dropdown menu.
2.  Within the menu, select `Dedupe`.
3.  Confirm the duplicate values you want to remove and select `Delete`.

A few rules to keep in mind for column deduplication:

-   **Before running a column dedupe, export your table to CSV** (Tools → Export → Download CSV). If the dedupe removes rows you didn't expect, re-import the CSV to restore them — there is no built-in undo for a column dedupe. If you did not export first, deleted rows may be recoverable by Clay support within 30 days — see [Recover deleted rows](delete-content-within-your-workspace.md#recover-deleted-rows) for details. On passthrough tables, row deletions are permanent and cannot be recovered.
-   Duplicates are identified based on exact string matches.
    -   Deduplication is case-sensitive, meaning `Clay` and `clay` are treated as different.
    -   Extra whitespace is considered, so `Clay (with a space)` and `Clay` are not the same.
-   **Auto-dedupe skips stale cells.** If a merged column — or any enrichment column it references — is stale, the row is excluded from auto-dedupe entirely and will not be flagged as a duplicate. Re-run all stale enrichment columns and confirm the merged column has refreshed before expecting auto-dedupe to catch those rows.
-   **Manual (one-time) column dedup skips blank cells only.** If the merged column has a previously stored value, that value is compared for duplicates even if the cell is stale. Only rows where the merged column is empty are excluded from manual dedup.

## Rename columns

You can rename your columns to make them easier to identify. To rename a column:

1.  Click on the column header you want to rename.
2.  Select the `Rename` option from the dropdown menu.
3.  Enter the new column name and press Enter to save it.

## Pin column

If your table has many columns, you can pin specific columns to keep them easily viewable. To pin a column:

1.  Click on the column header you want to pin.
2.  Select the `Pin` option from the dropdown menu.

## Color column headers

You can color column headers to visually organize your table and make important columns easier to identify. Column colors are view-specific, meaning different views of the same table can have different colored columns.

To color a single column header:

1.  Click on the column header to open the dropdown menu.
2.  Select `Change color` and choose your desired color.

To color multiple column headers at once:

1.  Select multiple column headers by holding `Shift` or `Cmd` (Mac) / `Ctrl` (Windows).
2.  Right-click on any selected column.
3.  Select `Change color` and choose your desired color.

### Rename color labels

You can give custom names to the color categories used in your table. For example, you might rename "Green" to "Approved" or "Red" to "Needs review." Custom labels apply to the whole table — they appear consistently across all views of that table.

To rename color labels:

1.  Click on a column header to open the dropdown menu.
2.  Select `Change color`.
3.  Click `Rename colors` at the bottom of the color picker.
4.  Enter a custom name for each color you want to rename.
5.  Click `Save changes`.

Colors with no custom name default to their original label (Red, Orange, Yellow, etc.). The Default (grey) color cannot be renamed.

### Best practices

Use colored columns to keep your tables organized:

-   **Group related columns** by using the same color for columns that belong to the same workflow step or data category (e.g., all email-related columns in blue).
-   **Highlight important columns** with distinct colors to draw attention to key columns you reference frequently.
-   **Mark column status** by using colors to indicate states (e.g., green for complete, yellow for needs work, red for experimental).
-   **Separate workflow stages** by using different colors to visually distinguish between stages of your data pipeline (e.g., sourcing, enrichment, validation, outreach).
