---
title: Formulas
description: Generate formulas with AI to transform your data. Includes how to
  use today's date in a formula, pull error messages with getCellErrorMessagePreview(),
  check cell status with getCellStatus(), keep date comparisons current automatically,
  and export a combined list from a formula as JSON text.
last_synced: 2026-04-26T01:40:01.780Z
---

# Formulas

Generate formulas with AI to transform your data.

## Generate formula with AI

The formula generator opens as a **sidebar** alongside your table, so you can see your data while building formulas.

To generate a formula with AI:

1.  Add a formula column (or open an existing formula column) to open the **Formula generator** sidebar.
2.  Describe what you want to calculate or transform. Type `/` to insert a column reference.
3.  Click **Generate** to create your formula.

A preview column appears inline in the table showing the formula output. The formula column and any referenced columns are highlighted; other columns are grayed out. To jump to a referenced column in the table, click its name under **Referenced columns** in the sidebar.

## Improve formula accuracy

If the formula produces incorrect output for some rows, you can provide examples to help the AI regenerate a better formula:

1.  Click a preview cell that shows a wrong result.
2.  Enter the correct value in the **Edit expected output** popover.
3.  Click **Regenerate** to get an updated formula based on your examples.

Once the results look right, click **Save column**.

## AI formula generator examples

Here are examples of formulas you can create with the formula generator:

1.  Extract the domain from {{Email}}
2.  Use {{LinkedIn URL}} if available; otherwise use {{LinkedIn Profile}}.url
3.  Extract the text after @ in {{Social Handle}}
4.  Split {{city}} by comma, keep everything before the first comma, remove "Area" if present, then add quotes
5.  Extract the first word from {{Column\_1}}, combine with {{Column\_2}}, then remove all non-letter characters
6.  Calculate the number of days between {{Created Date}} and {{Closed Date}}

## How Clay formulas work

Clay formulas are powered by **Clayscript**, a JavaScript-based language that evaluates expressions to transform your data. When you generate a formula with AI or write one manually, you're creating JavaScript expressions that Clay runs row-by-row.

**What's available in formulas:**

-   **JavaScript built-ins**: Clay exposes built-ins such as `Math`, `String`, `Array`, `Date`, `RegExp`, `Number`, `Object`, `JSON`, `Set`, and `URL`. Globals such as `Map`, `Promise`, and `fetch` are unavailable. Node.js-only APIs such as `Buffer` are not available; to Base64-encode text, use `btoa()` (see the FAQ below).
-   **Lodash**: Access the full [Lodash](https://lodash.com) library using `_` for advanced data manipulation.
-   **Moment.js**: Use [Moment.js](https://momentjs.com) with `moment` for powerful date and time operations.
-   **Excel and Google Sheets functions**: Clay supports hundreds of familiar spreadsheet functions like `VLOOKUP`, `IF`, `SUM`, `CONCATENATE`, and many more through the [FormulaJS](https://formulajs.info) library.
-   **Column references**: When you reference a column like {{Email}}, Clay automatically passes the value from that column into your expression.
-   **Clay utilities**: A set of Clay-specific helper functions under the `Clay.*` namespace for reading cell metadata — for example, `Clay.getCellErrorMessagePreview()` and `Clay.getCellStatus()`.

### JavaScript syntax in formulas

Clay evaluates a single expression per row. Use a ternary (`condition ? a : b`), the spreadsheet-style `IF(condition, a, b)` function, or array methods such as `.map()` and `.filter()`. Variable declarations, loops, and `try`/`catch` statements aren't supported.

An arrow callback can have an expression body (`x => x + 1`) or a block with a single `return` (`x => { return x + 1; }`). Backtick strings can contain static text. For interpolation, join values with `+` or `.join()`. See [formula size limits](#why-do-i-see-this-formula-is-too-long-to-save) if an expression is too large to save.

### FAQs

### **Can I create or change my formula without running it?**

Yes! When editing a formula, you'll see the option to `Save and don't run enrichments`.

Clicking this prevents your formula from running on any enrichment columns that would cost credits. These columns will appear greyed out to indicate they're out of date.

### **How do I view or edit an existing formula expression directly?**

When you open an existing formula column, the Formula generator sidebar pre-loads both the original description (prompt) and the formula expression. The JavaScript expression is shown in the collapsible **Formula** section, below the prompt input.

To view or edit the expression without regenerating:

1.  Open the existing formula column to open the **Formula generator** sidebar.
2.  Expand the **Formula** section to see the JavaScript expression.
3.  Click in the formula editor to make changes directly.
4.  Click **Save column**.

**Save column** saves the current expression without regenerating it. **Generate** and **Regenerate** can replace it with AI-generated code based on the description.

**Tip:** If you inherited a formula and want to understand what it does before modifying it, copy the expression text and paste it into an AI assistant (like ChatGPT or Claude) with the prompt: *"Explain what this formula does."* The assistant can walk through the logic step by step and suggest modifications in plain language. Once you have an updated expression you're happy with, paste it back into Clay's formula editor.

### **Can I use formula columns for text matching and string operations without consuming credits?**

Yes. Formula columns run JavaScript and **do not consume data credits** — they run row-by-row at no per-row cost. This makes them the right tool for deterministic text operations that don't need AI: checking whether a field contains a keyword, matching a value against a predefined list, applying regex patterns, or normalizing text.

For example, to check whether any competitor name from a known list appears in a call transcript, describe your intent in the formula generator:

> Check if any of the words ["CompetitorA", "CompetitorB", "CompetitorC"] appear in {{Call Notes}} and return matching names as a comma-separated list

The formula generator will produce a JavaScript expression that performs the match row-by-row without any credit cost, regardless of how many rows your table has. For a full list of features that don't consume credits, see [Actions and data credits](actions-data-credits.md).

### **How do I match a number against a text range like "10,001+ employees"?**

In the Formula generator, describe both formats and use `/` to insert the **Employee Count** and **Size** columns. For example:

> Return true if Employee Count is within Size. For "51-200 employees", include both 51 and 200. For "10,001+ employees", treat 10,001 as the minimum with no upper bound. Remove commas before comparing numbers. Return false for a missing count or an unrecognized range.

Check the preview at the boundaries. For `10,001+ employees`, `10000` should return `false` and `10001` should return `true`. If an output is wrong, [enter the expected result and regenerate](#improve-formula-accuracy).

### **Can I loop or iterate over a list of items in a formula?**

Formula columns in Clay run a JavaScript expression once per row and cannot loop across rows. To process a list within a single row, use standard JavaScript array methods or Lodash utilities, both available in Clayscript.

**Iterating over an array in a formula column:** Use `.map()`, `.filter()`, `.reduce()`, or `.find()` to transform or filter elements. For example, to extract one field from every object in an array:

```javascript
{{My Array Column}}.map(item => item.name)
```

To keep only elements matching a condition:

```javascript
{{My Array Column}}.filter(item => item.active === true)
```

Lodash also provides `_.sortBy()`, `_.flatMap()`, `_.groupBy()`, and `_.uniq()` for sorting, flattening, and deduplicating arrays. Formula columns run at no credit cost and do not consume actions.

**Limitation:** Formula columns are for data transformation only — they reshape or filter arrays already in a cell. They cannot trigger Clay enrichment actions once per array element.

**In Clay Workflows:** Clay Workflows has no standalone "for loop" or "while loop" node type. To implement iteration in a workflow, use one of these approaches:

-   **Code node:** Use a [Workflow Code step](workflows.md#code) to iterate over the named inputs from upstream nodes in Python.
-   **Conditional loop:** Draw an edge from a later node back to an earlier node in the workflow. As long as the cycle includes at least one conditional node, Clay allows the loop — the conditional node controls when execution exits the loop. Conditional loops are limited to 50 uninterrupted steps; the conditional node displays a warning when this limit applies.

### **How do I use today's date in a formula?**

Use `moment()` with no arguments to get the current date and time at the moment the formula evaluates. For example, to return `"Yes"` if an event date is more than 6 months in the future from today:

```javascript
moment({{Event Date}}).isAfter(moment().add(6, 'months')) ? "Yes" : ""
```

**Displaying the current date directly**

To output the current date as the formula column's value — rather than using it inside a comparison — call `moment().format()` directly. You can pass a [Moment.js format string](https://momentjs.com/docs/#/displaying/format/) to control how the date is displayed:

```javascript
moment().format("MMMM, D YYYY")   // e.g. "March, 11 2024"
moment().format("YYYY-MM-DD")     // e.g. "2024-03-11"
moment().format()                  // ISO timestamp, e.g. "2024-03-11T14:23:00+00:00"
```

To stamp a timestamp only when a specific column has a value — for example, to record when a deal stage was filled in — use a conditional:

```javascript
!!{{COLUMN_NAME}} ? moment().format() : ""
```

This returns the current timestamp when `{{COLUMN_NAME}}` is non-empty, and an empty string otherwise.

If you only need the date a row was originally added to the table, use the built-in **Created At** system column instead. See [Table columns](table-columns-overview.md#system-columns-created-at-and-updated-at) for how to reveal it.

**Keeping the comparison current automatically**

Formula columns only re-evaluate when they are re-run (and the table's **Auto-run** is on). `moment()` will return the correct date each time the formula runs, but if your table sits idle the formula won't refresh on its own.

To keep a date comparison up to date without manually re-running the table each day, use an HTTP API column as a daily "clock":

1.  Add an **HTTP API** column (GET, no authentication needed) pointed at a free time API — for example `https://timeapi.io/api/time/current/zone?timeZone=UTC`. This column returns the current datetime whenever it runs.
2.  Reference the HTTP API column's output in your formula. Because Clay formula columns automatically re-evaluate whenever a referenced enrichment column changes (when Auto-run is on), the formula will re-run each time the HTTP API column updates. For example:

    ```javascript
    moment({{Event Date}}).isAfter(moment({{Today API.dateTime}}).add(6, 'months')) ? "Yes" : ""
    ```

3.  Schedule the HTTP API column to run daily: click the **⛭** icon in the top toolbar → **Run Settings** → **Re-run columns on a schedule** → **Only selected columns** → select your HTTP API column → **Day** → **Save changes**. Note: only enrichment/action columns are selectable here — formula columns cannot be directly scheduled, but the formula will update automatically as a downstream effect of the HTTP API column running. See [Scheduled columns](scheduled-columns.md) for full details.

Once the HTTP API column fetches a fresh date each day, any formula that references it automatically re-evaluates against the new value.

### **How do I pull an error message from an action column into another column?**

Use `Clay.getCellErrorMessagePreview()` in a formula column to capture the error text from any action (enrichment) cell that failed:

```javascript
Clay.getCellErrorMessagePreview({{Column Name}})
```

This returns up to **300 characters** of the error message — the same text shown when you hover over a failed cell. Messages longer than 300 characters are truncated at 297 characters and end with `"..."`.

A few important notes:

-   **The formula preview sidebar will show nothing** — this is expected. `Clay.*` functions are evaluated on the backend and cannot run in the preview. Save the column and the values will populate.
-   **Only works for action (enrichment) columns that have errored.** Returns empty for formula columns, non-errored cells, and cells that have never run.
-   **Only captures errors from cells run on or after April 28, 2026.** Errors from before that date return empty.
-   **Error message text is not guaranteed to be stable** across Clay releases. If you need to branch on error *type* (not message text), use `Clay.getCellStatus()` instead for more reliable conditional logic.

There is no `getCellErrorMessage()` function — the full un-truncated error message is not available in formulas. The 300-character preview is the only error message content accessible via formula.

### **What does `Clay.getCellStatus()` return?**

Use `Clay.getCellStatus()` in a formula column to read the current processing status of any enrichment (action) column:

```javascript
Clay.getCellStatus({{Column Name}})
```

Type `/` and select the action column to insert its reference. A quoted display name such as `Clay.getCellStatus("Find phone number")` returns no status and creates no dependency on that column.

This returns a string representing the cell's current state. Possible values include:

-   **Success**: `"SUCCESS"` (data returned), `"SUCCESS_NO_DATA"` (ran successfully but returned no data), `"SUCCESS_BLOCKED_DATA"`
-   **In progress**: `"RETRY"` (actively retrying — shown as "Retrying…" in the UI), `"QUEUED"`, `"RUNNING"`, `"RATE_LIMITED"`, `"AWAITING_CALLBACK"`
-   **Skipped**: `"ERROR_RUN_CONDITION_NOT_MET"` — the column's "Only run if" condition evaluated to false for this row; the enrichment was skipped and no credits were consumed
-   **Error**: `"ERROR"` and error-specific variants such as `"ERROR_TIMEOUT"`, `"ERROR_NUMBER_OF_RETRIES_EXCEEDED"`
-   `"UNKNOWN"` — the cell has never been processed at all (the table has never run for this row, so no status has been recorded yet)

A few important notes:

-   **Cell statuses are evaluated after saving.** In the preview, a formula that joins statuses with text may show just the text, such as the separator between two status values.
-   **Only works for enrichment (action) columns.** The function reads the cell's stored status; it returns `"UNKNOWN"` for formula columns or cells that have never been processed. Cells that were skipped due to a run condition return `"ERROR_RUN_CONDITION_NOT_MET"`, not `"UNKNOWN"`.
-   The function returns the cell's **stored** status at the moment the formula evaluates, and in-progress values such as `"RETRY"` or `"QUEUED"` are possible return values. However, a formula that references an action column does not recalculate while that action is in progress — see the next question.

### **Can `Clay.getCellStatus()` show a "busy" or "please wait" message while an action column is running?**

No. A formula using `Clay.getCellStatus()` cannot show a busy message while the referenced action column is in progress, and it does not replace the old result when a rerun starts.

A formula column that references an action column depends on that column. While the action cell is `"QUEUED"`, `"RUNNING"`, `"RATE_LIMITED"`, `"RETRY"`, or `"AWAITING_CALLBACK"`, Clay holds the dependent formula and does not recalculate it. The formula keeps its previous output for the whole run. It recalculates once, after the action finishes with a final success or error status. For example, this formula will **not** show "Busy, please wait" at the start of a run:

```javascript
Clay.getCellStatus({{Action Column}}) === "RUNNING" ? "Busy, please wait" : {{Action Column}}
```

When you click to run or rerun the action, the formula column keeps its old value. When the action finishes, the formula updates to the new result on its own, without an extra click or refresh. The formula never sees the `"RUNNING"` status, so the busy branch is never shown.

There is currently no setting that clears a dependent formula column's previous output when an upstream action rerun starts, and no "on start" event that writes a value to a cell before the action begins processing.

### **Why does my regex formula work in the preview but fail when the table runs?**

Clay's backend formula engine uses [RE2](https://github.com/google/re2/wiki/Syntax) for regex evaluation. RE2 is designed for fast, predictable matching but **does not support lookaheads or lookbehinds** — patterns like `(?=...)`, `(?!...)`, `(?<=...)`, and `(?<!...)`. The formula preview runs in the browser using native JavaScript regex, which *does* support these constructs.

This means a formula containing a lookahead can appear correct in the preview but produce no output (or fail silently) when the table actually runs.

**Workaround:** Rewrite the regex to avoid lookahead and lookbehind assertions. For example, to strip a subaddress tag before the `@` in an email:

-   ❌ Uses lookahead (fails at runtime): `{{Email}}?.replace(/(+.*)(?=@)/, "")`
-   ✅ Equivalent without lookahead (works): `{{Email}}?.replace(/\+.*@/, "@")`

Always verify regex formulas by saving the column and checking actual table results — not just the preview.

### **Why is my formula erroring on every row when I reference a column by name?**

The most common cause is writing `/Column Name` in the formula code instead of `{{Column Name}}`. In the formula generator prompt, typing `/` opens a column picker that *inserts* a `{{Column Name}}` token — but typing `/Column Name` literally into the JavaScript expression does not create a column reference. Clay cannot resolve it and the formula errors on every row.

To fix it: expand the **Formula** section below the prompt, find any `/Column Name` patterns in the JavaScript code, and replace them with `{{Column Name}}`. For example, replace `/SFDC Company Name` with `{{SFDC Company Name}}`.

**A related cause** is describing the formula with a column's name as plain text — for example, writing *"clean the company name field"* — instead of inserting the column via the `/` picker. When the AI generates a formula from a description that references a column only by plain text rather than a column chip, it may produce code with incorrect column references, causing every row to error.

To fix it: in the description field, delete any plain-text column mention, type `/`, select the column from the picker to insert it as a chip, then click **Regenerate**. This gives the AI the exact column reference it needs and is more reliable than editing the formula code directly.

### **Why does my Base64 formula using `Buffer` error on every row?**

Clay formulas run JavaScript in a sandbox that does not include Node.js APIs, so the Node.js `Buffer` object isn't available in formula columns. A formula like `Buffer.from({{Profile URL}} || "").toString("base64")` fails on every row, and the cells show *"This formula could not be calculated"*. This applies whether you wrote the formula yourself or the formula generator produced it.

To Base64-encode a value in a formula column, use `btoa()` instead:

1.  Open the formula column to open the **Formula generator** sidebar.
2.  Expand the **Formula** section and replace the `Buffer` expression with `btoa()`. For example:

    ```javascript
    btoa({{Profile URL}} || "")
    ```

3.  Click **Save column** and re-run the column. Each cell now shows the Base64-encoded value.

**Values with non-English characters:** `btoa()` only accepts characters in the Latin-1 range. If the value can contain characters outside Latin-1, such as emoji or non-Latin scripts, encode it as UTF-8 first:

```javascript
btoa(unescape(encodeURIComponent({{Profile URL}} || "")))
```

**Decoding isn't available:** `atob()`, the matching Base64-decode function, is not available in Clay formulas.

### **Why does my formula return 0 when combining values from other formula columns?**

If a formula that sums or combines values from other columns shows 0 in the preview even though those columns contain data, the formula may not be resolving the column references you intended.

The most reliable fix is to use the `/` column picker when writing your prompt:

1.  In the Formula Generator prompt, type `/` to open a dropdown listing all columns in your table.
2.  Select the column you want to reference. This inserts an exact column token rather than a typed name.
3.  Click **Regenerate** to update the formula with the explicit references.

Using the `/` picker guarantees the formula targets the exact column, which is especially helpful when column names are similar (for example, "Activity Score" vs. "Activity Type Score") or when combining the output of several formula columns into a final score.

### **Why does my formula return results for some rows but not others?**

The formula generator converts your prompt into a fixed JavaScript expression **once** — at the time you click **Generate**. That expression is built around the data structure Clay saw in your table when the formula was created: specific section-title patterns, label-before-colon structures, bullet styles, and so on. Clay stores that expression and evaluates it deterministically on every row; no AI is involved at row-evaluation time.

If you later edit the prompt of an upstream column (for example, an AI column that generates CRM notes), the new outputs may have a slightly different structure than the data the formula was built from. The formula still works for rows whose data matches the original format and returns empty for rows with the new format. Creating a new formula column doesn't help — it generates a new piece of fixed code with the same limitation unless you regenerate it using examples from the new data.

**Three ways to fix this:**

-   **Output the desired format directly from your AI column.** Add the formatting instructions to the prompt of the column that generates your notes — for example, *"Format your output as HTML: wrap section titles in `<b>` tags, put each bullet in `<li>` inside a `<ul>`, and separate sections with `<br>`."* This eliminates the need for a separate formatting step.
-   **Use a Use AI column for the formatting step instead of a formula column.** A Use AI column evaluates every row freshly against its prompt, so it handles structural variation in the input that a fixed formula cannot. See [Use AI](use-ai-integration-overview.md) for setup details.
-   **Regenerate the formula with examples from your updated data.** Click a preview cell showing a wrong result, enter the correct output in **Edit expected output**, and click **Regenerate** to rebuild the formula around your new data structure (see **Improve formula accuracy** above).

Also note: after changing any column, rows that have already run will not update automatically. Select those rows and click **Run column** to re-process them.

### **Can formula columns compare values across rows or reference data in other rows?**

No. Formula columns evaluate one row at a time — each row receives only its own column values as input, with no access to other rows in the table. Operations like COUNTIF across rows, ranking rows within a group, or finding the highest-scoring row per group cannot be done in a formula column alone.

To compare values across rows, use a **Lookup Multiple Rows in Other Table** column pointed at the same table (called a self-lookup). The lookup returns up to 100 rows that share a value in a column you specify, giving a downstream formula column the group context it needs. See [Lookup Rows](lookup-rows.md#using-lookups-in-the-same-table) for setup and examples of cross-row ranking and calculating the percentage of rows with a value.

### **Why does my formula return blank for some rows when I expect a value?**

When a formula's final branch evaluates to a column that has no value for a given row, Clay returns blank — there is nothing to return. The formula is correct; the source data for that row is empty.

**Common scenario**: a conditional formula like `{{A}}?.toLowerCase() === "former" ? "Disqualified" : {{Lead Status}}` returns blank for rows where `{{A}}` is not "former" AND `{{Lead Status}}` is empty. Rows that were skipped or filtered by an earlier enrichment step often have no value in downstream columns.

**Fix — use `||` to add a fallback value**. The `||` operator returns the right side when the left side is empty, null, or undefined:

```javascript
{{Lead Status}} || "Recycled"
```

Returns `"Recycled"` when Lead Status is blank, and the actual Lead Status value otherwise. You can chain multiple fallbacks — Clay evaluates left to right and returns the first non-empty value:

```javascript
{{Lead Status}} || {{Firmographic Classification}} || "Disqualified"
```

**Note**: `||` considers `0` and `false` as empty (they are "falsy" in JavaScript). If your column can legitimately hold the value `0` or `false` and you don't want those to trigger the fallback, write an explicit check instead: `{{Column}} !== null && {{Column}} !== "" ? {{Column}} : "fallback"`.

### **Why does my formula column show `[object Object]`?**

This appears when a formula references an entire enrichment or AI column — such as the full output of a Use AI, Claygent, or integration column — rather than a specific field within it. Clay formula columns run JavaScript, and when JavaScript coerces a plain object to a string (for example, in a text expression or concatenation), it produces the literal text `[object Object]` instead of the expected value.

**To fix it**, update the formula to reference a specific key within the structured output rather than the whole column:

-   **Using the `/` picker:** In the formula input, type `/` to open the column menu, select the enrichment column, then drill down to the specific sub-field you need — for example, `response` for a Use AI or Claygent column, or a named output field like `City`.
-   **Using dot notation:** Access the field directly in the expression — for example, `{{My AI Column}}.response` or `{{My Enrichment Column}}?.fieldName`.

For Use AI and Claygent columns specifically, the main text output is stored in the `.response` field. See [AI column output shows as a JSON object](use-ai-integration-overview.md#troubleshooting) for more on navigating AI column fields.

For an AI column whose `response` is a structured object, read its fields directly. For example, `{{My AI Column}}?.response?.score ?? 0` returns `0` if the response or score is missing. If the column stores JSON as text, use `JSON.parse()` only on valid JSON. Malformed text causes an error even with optional chaining.

### **Why does my formula that combines lists show a warning on every row?**

A formula that merges or dedupes lists — for example, combining the job postings returned by several job-source columns into one array — returns a JavaScript array. Formula columns don't have a **List** or **Array** data type: the options in the formula column's data type dropdown are Text, Paragraph, Number, URL, Date, Select, Multi-select, Assigned To, Email, Image from URL, Currency, and Checkbox. When an array lands in a **Text** column, Clay can't convert it, so each cell shows a yellow warning icon with the tooltip *"Whoops! This value could not be converted to this column's data type (text)"*. Cells in this state export as **blank** in a CSV export.

**To fix it**, wrap the whole formula in `JSON.stringify( ... )`, keep the column's data type as **Text**, and re-run the column:

```javascript
JSON.stringify(_.uniqBy([...({{Job Source A}}?.jobs || []), ...({{Job Source B}}?.jobs || [])], "url"))
```

Each cell then holds the combined list as JSON text, and the CSV export includes that JSON exactly as it appears in the cell. To read the list back in another formula, use `JSON.parse({{Combined Jobs}})`. Keep the result under the 8 kB cell limit described below.

**Tip — deduplicating:** `_.uniqBy(list, "title")` keeps only one posting per job title, so the same role posted in two cities appears once. Dedupe by a unique field such as the job URL if you want to keep both.

**Formula vs. AI column for list details:** A formula column runs fixed JavaScript with no AI, at no credit cost, so it can only copy or reshape fields the source columns already return (for example, job title, link, location, posted date, and salary). Details that have to be judged or written for each item — such as seniority, job function, work arrangement, a summary, or required skills — still need an AI column. To keep costs down, use a formula for the merged list and the plain fields, and add an **Only run if** condition to the AI column so it runs only on the rows where you need the extra details. See [Conditional runs](conditional-runs.md).

### **Why does my formula column show "Cell data size exceeds limit (8 kB)"?**

Formula, text, and number columns are limited to **8 kB** of data per cell. Enrichment and action columns (columns that call an external data source) can hold up to **200 kB** per cell. When you use a formula column to convert a large enrichment result to a string — for example, `JSON.stringify({{Enrich Person}})` on a full person enrichment profile — the output often exceeds the 8 kB ceiling, and Clay shows this error.

There are three approaches to work around the limit:

-   **Extract only the fields you need (no cost).** Instead of stringifying the entire enrichment object, reference the specific sub-fields your workflow requires — for example, `{{Enrich Person}}?.name`, `{{Enrich Person}}?.title`, or `{{Enrich Person}}?.summary`. Individual field values are almost always well under 8 kB. Formula columns have no credit or action cost.
-   **Split across multiple formula columns (no cost).** If you need several nested sections of the data, create one formula column per section — for example, `JSON.stringify({{Enrich Person}}?.experience)` in one column and `JSON.stringify({{Enrich Person}}?.education)` in another. Each column stores its slice independently within the 8 kB limit.
-   **Use an HTTP API column (1 action per row, no data credits).** An HTTP API column that echoes its request payload stores the full response as an action column cell — and action columns support up to 200 kB per cell. This uses 1 action per row but no data credits. Avoid this approach for sensitive or private data. For the full breakdown of what consumes actions vs. data credits, see [Actions and data credits](actions-data-credits.md).

### **Why do I see "This formula is too long to save"?**

Clay limits the size of a formula's own code when you save it. A formula can be saved only if both of these are true:

-   The formula text you write is no larger than **64 KiB** (65,536 bytes).
-   The compiled version of the formula that Clay runs is no larger than **128 KiB** (131,072 bytes).

Sizes are measured in bytes, so characters outside basic ASCII (such as accented letters or emoji) count as more than one byte. If a formula is over either limit, Clay doesn't save it and shows: **"This formula is too long to save. For logic this large, use a workflow instead."**

The formula size limit applies to every formula you save in a table, including:

-   Formula columns and waterfall step formulas
-   Formulas used as inputs to enrichment and action columns
-   **Only run if** (conditional run) formulas and delay formulas

Existing formulas aren't affected. A formula that's already saved keeps working, and re-saving a column with that formula unchanged still succeeds. The limit applies when you create a new formula or edit an existing one.

This limit is separate from the 8 kB cell limit described above: the 8 kB limit applies to the value a formula produces in each cell, while the 64 KiB / 128 KiB formula size limit applies to the formula's code. For logic too large to fit within the formula size limit, use a workflow instead, as the error message suggests.
