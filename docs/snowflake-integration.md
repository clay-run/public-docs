---
title: Snowflake integration
description: Cloud-based data platform enabling data storage, analysis, and sharing.
last_synced: 2026-11-17T20:58:09.361Z
---

# Snowflake integration

Cloud-based data platform enabling data storage, analysis, and sharing.

Snowflake is a cloud data platform that enables organizations to store, analyze, and share data securely.

With this integration, you can connect to your Snowflake data warehouse and import data directly into Clay.

**How Clay reads from Snowflake:** The transfer mechanism depends on the import type:

-   **Table source imports** (*Import from Snowflake* in a workbook): Clay queries your warehouse directly with a `SELECT` statement — no staging step involved.
-   **Audience imports**: Clay uses Snowflake's `COPY INTO` command to export data to Snowflake's internal user stage, then streams those staged files into Clay for processing. You don't need to configure an external S3 bucket or manage an UNLOAD process.

**Plan availability:** Snowflake enrichment actions and sources in Clay tables require Enterprise. Snowflake imports into Audiences are available on Growth, Enterprise, and legacy Pro, subject to your [Audiences record limit](audiences.md#how-does-the-audiences-record-limit-work-what-counts-toward-it).

## Connecting to Snowflake

When connecting your Snowflake account to Clay, you can choose between two authentication methods:

-   **Key-pair authentication** (recommended): Uses a private key for secure authentication. This is the preferred method for enterprise teams. See [Snowflake's key-pair authentication documentation](https://docs.snowflake.com/en/user-guide/key-pair-auth) for a guide to generating and configuring keys.
-   **Username and password**: Traditional authentication method. Note that Snowflake is deprecating this method in favor of key-pair authentication.

**Important:** These two authentication methods create separate, incompatible connection types in Clay. Columns and sources built with the password-based Snowflake connection cannot be switched to use the Snowflake Key-Pair connection — they must be recreated. The password-based connection is legacy in Clay: existing columns using it will continue to run, but new Snowflake columns can only be created with the Key-Pair connection. If your existing Snowflake columns start returning authentication errors after switching to Key-Pair, recreate those columns and select the Snowflake Key-Pair account.

### Setting up key-pair authentication

Key-pair authentication requires an RSA key-pair. If you haven't already generated your keys, refer to [Snowflake's key-pair authentication documentation](https://docs.snowflake.com/en/user-guide/key-pair-auth) for detailed instructions.

When setting up key-pair authentication, you'll need to provide:

-   **Connection name**: A name to identify this connection in Clay.
-   **Username**: The username tied to your private key.
-   **Private key**: Upload your Snowflake private key file (.p8), or drag and drop it into the field.
-   **Private key passphrase**: The passphrase for your private key, if applicable.
-   **Account**: The account identifier for your Snowflake instance. This can either be an account ID or a full URL (e.g., NHDCQCP-SBB20777). For detailed instructions on how to find your account identifier, refer to the [Snowflake documentation](https://docs.snowflake.com/en/user-guide/admin-account-identifier#finding-the-organization-and-account-name-for-an-account).
-   **Role** (optional): The role to assume when connecting to Snowflake.
-   **Database** (optional): The name of the database to connect to in Snowflake. If not specified, you'll be prompted to enter it when setting up a Snowflake enrichment.
-   **Schema** (optional): The schema to connect to in Snowflake. If not specified, you'll be prompted to enter it when setting up a Snowflake enrichment.
-   **Warehouse** (optional): The warehouse to use for queries in Snowflake. If not specified, you'll be prompted to enter it when setting up a Snowflake enrichment.

**Static IP routing:** Snowflake Key Pair connections always route through Clay's fixed IP addresses — no toggle or configuration is needed on the Clay side. If your Snowflake account has a network policy restricting incoming connections by IP address, you may see the error "The provided account has IP allow-listing enabled, which is preventing the connection." To resolve this, add Clay's static IP addresses to your Snowflake network policy. Contact [Clay support](https://www.clay.com/support) to get the current list of IP addresses to allowlist.

### Setting up username and password authentication

If your organization uses Okta, enter your Okta URL (e.g., [example.okta.com](http://example.okta.com)) to ensure the integration functions correctly.

### Rotating or updating your Snowflake credentials

You can update or rotate your Snowflake credentials — for example, when your security team requires key rotation — without deleting and recreating the connection. All tables, columns, and sources already using the connection will automatically use the new credentials on their next run.

1.  Navigate to `Settings` > `Connections` and select **Snowflake Key-Pair** (or **Snowflake** for username and password connections).
2.  Click the `…` menu next to your connection and select **Reconnect**.
3.  In the Reconnect modal, enter your updated credentials. For key-pair connections, upload the new `.p8` private key file, enter the new passphrase if applicable, and confirm the other fields.
4.  Click **Save**.

The connection updates in place — the same connection ID is preserved, so no columns or sources need to be reconfigured.

### Disabled Snowflake user

If Clay can't validate your Snowflake key-pair connection, ask your Snowflake administrator to check the user's [login history](https://docs.snowflake.com/en/sql-reference/functions/login_history). Snowflake error `390101` can indicate that the user is disabled, even when Clay shows a generic connection error.

If the user was disabled unintentionally, the Snowflake administrator can [re-enable the user](https://docs.snowflake.com/en/user-guide/admin-user-management#disabling-or-enabling-a-user). Ask them to check that the connection's role is still granted to the user, then retry the connection or failed run. If the key changed, [reconnect with the updated credentials](#rotating-or-updating-your-snowflake-credentials).

## Creating a table with Snowflake

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Snowflake` and select from the results.
3.  In the modal, you will be asked to `Select Snowflake account`.
    -   If you haven't already connected your Snowflake account, click `+ Add account` and select your authentication method.

### `Source` Import from Snowflake

You can use Snowflake as a source for a new or existing table.

**Inputs**

-   **Snowflake account ID**
-   **Database name**
-   **Schema**
-   **Table name**
-   **Snowflake warehouse**
-   **Role** (optional)

To edit the query or other inputs, open the source panel and click **Edit inputs**. If that button is disabled, see [Why is Edit inputs disabled for my source?](sources.md#why-is-edit-inputs-disabled-for-my-source).

### Scheduling imports

The Import from Snowflake source supports scheduled refreshes. To configure a schedule, click the source column title → **Sources** → **Run this source** → **On a schedule**, then choose your frequency. Available options depend on your plan:

-   **Hourly** (Enterprise only)
-   **Daily**, **Weekly**, or **Monthly** (all plans)

Daily is the fastest schedule available on non-Enterprise plans; Enterprise customers can run imports as often as once per hour. If you need more frequent syncs than that — for example, to trigger enrichment as soon as new Snowflake data lands — use a Clay webhook instead. Point your Snowflake pipeline (or the tool that fires when data is inserted) at the Clay table's webhook URL and it will kick off enrichment on each batch immediately, without waiting for the next scheduled run. See [Webhooks in Clay](webhook-integration-guide.md) for setup details and [Scheduled sources](scheduled-sources.md) for general scheduling options.

## Enriching data with Snowflake

1.  While in a Clay table, click `Add enrichment` and search for `Snowflake`.
2.  Under `Integrations`, select one of the Snowflake options.
3.  In the modal, you will be asked to `Select Snowflake account`.
    -   If you haven't already connected your Snowflake account, click `+ Add account` and select your authentication method.

### `Action` Insert row

Insert a row into a Snowflake database.

**Inputs**

-   **Snowflake account ID**
-   **Database name**
-   **Schema**
-   **Table name**
-   **Snowflake warehouse**
-   **Role** (optional)

To store several Clay column values as JSON text, combine them with `JSON.stringify()` in a Formula column. In **Insert row**, map that formula's result to a Snowflake `VARCHAR` column.

```javascript
JSON.stringify({ accountName: {{Account Name}}, country: {{Country}}, id: {{SFDC Account ID}} })
```

To read the stored text as JSON, use [`PARSE_JSON`](https://docs.snowflake.com/en/sql-reference/functions/parse_json) in a query in Snowflake.

### `Action` Lookup row

Check if a row exists in your Snowflake database.

**Inputs**

-   **Snowflake account ID**
-   **Database name**
-   **Schema**
-   **Snowflake warehouse** (optional)
-   **Role** (optional)
-   **Query**: The raw SELECT SQL query to run.

**Tips**

-   **Always include `LIMIT` in your query.** The Lookup row action returns all matching rows. Queries that can match many records per row — such as `ILIKE '%pattern%'` searches — can produce a response large enough to trigger the error "The action function output exceeded the size limit." Adding a `LIMIT` clause keeps each result manageable: use `LIMIT 1` if you only need the first match, or a small number like `LIMIT 5` for a few top results. This is especially important when **Run in Batches** is enabled, because Clay combines results from all sub-queries into a single response.
-   **Cell size limit:** Snowflake Lookup results are capped at 200 kB per cell. Select only the columns you need (instead of `SELECT *`) and use precise filter conditions to keep the payload small.
-   **Dynamic column references:** When inserting a Clay column value into the SQL query using the `/` field picker, use a **text** or **URL** column — not a source column. Source columns store their full data as a JSON object; referencing one directly can cause the value to resolve as empty in the SQL string, producing a broad match (e.g., `ILIKE '%%'`) that returns far more rows than intended and can exceed the 200 kB limit. To work around this, copy the source column's value to a text column using a formula and reference that column in your query instead.

**Batching**

The Lookup row action supports **Run in batches** mode. When enabled, Clay combines up to 100 queries into a single Snowflake request (using a `UNION ALL` query internally), rather than running each lookup one at a time. This can improve throughput on large tables.

When batch mode is active, if any sub-query returns many rows, the combined result across all batched lookups can exceed a backend size limit — producing the error "The action function output exceeded the size limit" — even if each lookup runs without error when executed individually. To avoid this, include a `LIMIT` clause in your query to cap how many rows each sub-query returns. You can also lower the **Number of rows per batch** setting to reduce how many queries are combined per request.

### `Action` Create or update row (upsert)

Upsert a row into a Snowflake database using a single field as a unique identifier. If the identifier exists, the row will be updated. If not, a new row will be created.

**Inputs**

-   **Snowflake account ID**
-   **Database name**
-   **Schema**
-   **Table name**
-   **Snowflake warehouse**
-   **Role** (optional)

**Batching**

The Create or update row action supports **Run in batches** mode. When enabled, Clay groups up to 1,000 rows into a single `MERGE INTO` statement — combining one `SELECT` per row via `UNION ALL` — and sends it to Snowflake in one request instead of running each upsert individually.

If a batch fails, the error message will include **"Note: Try reducing the batch size"**. This occurs when the generated SQL becomes too large for Snowflake to handle, typically when running at the default maximum of 1,000 rows with many columns. To fix it, lower the **Number of rows per batch** setting in the action's run options: 500 is a good starting point; if errors persist, try 250.

### `Action` Update row

Update existing rows in a Snowflake table. The Snowflake Update row action runs an `UPDATE` statement that changes only the rows already in your Snowflake table that match the **Where Clause** (for example, `WHERE EMAIL = '<Email column>'`). Update row never inserts new rows: if no rows in the Snowflake table match the Where Clause, nothing is written. If several rows match, the action updates all of them.

**Inputs**

-   **Snowflake account ID**
-   **Database name**
-   **Schema**
-   **Table name**
-   **Snowflake warehouse**
-   **Role** (optional)
-   **Where Clause** (required): A SQL condition that must start with `WHERE` and determines which rows to update (e.g. `WHERE id = 1`).
-   One input per Snowflake table column: map the Clay columns whose values you want to write to each Snowflake column.

**Batching**

The Update row action also supports **Run in batches** mode: up to 1,000 rows are combined into a single request. If you see a **"Note: Try reducing the batch size"** error, lower the **Number of rows per batch** setting — 500 is a good starting point.

#### Why is my Snowflake table still empty after running Update row?

The Snowflake Update row action only changes rows that already exist in the Snowflake table and match the Where Clause. If the Snowflake table is new or empty, or none of its rows match (for example, none of the emails in your Clay table are in Snowflake yet), Update row writes nothing. The cell still shows a success result rather than an error — usually **⚠️ Completed, 0 rows matched**, and in some cases **✅ Update completed**. When rows do match, the cell shows **✅ Updated 1 row** (or the number of rows updated).

When Snowflake returns a row count, use `rowsUpdated` to read it in a later column or workflow step. With a known count, `updateCompleted` is `true` when at least one row was updated and `false` when zero rows matched. If the action reports **✅ Update completed** without a count, `updateCompleted` can be `true` without `rowsUpdated`.

To add rows to Snowflake instead:

1.  Change the column's action to **Insert row** to add every Clay row as a new Snowflake row, or to **Create or update row** to update rows whose lookup field value already exists in Snowflake and insert the rest (avoids duplicates).
2.  Map your Clay columns (for example, Email, Job Function, Department, Job Level) to the matching Snowflake columns.
3.  Run the column again, then query the Snowflake table to confirm the rows were written.

#### Update row error: "All rows in batch must have the same columns"

When **Run in batches** is turned on, every row in a batch must have values in the same set of mapped columns. Mapped columns whose value is blank (empty, whitespace-only, or null) for a row are skipped for that row, so if some rows have a blank value in a mapped column (for example, Job Function) and others don't, the batch fails with "All rows in batch must have the same columns". To fix it, do one of the following:

-   Fill in the blank values, or map only columns that are populated for every row.
-   Turn off **Run in batches** — when each row runs individually, blank columns are simply left out of that row's update and no error occurs.

### Run settings

-   **Auto-update**
-   **Only run if**: The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))

To send a segment from Audiences to Snowflake, see [Send an Audience segment to Snowflake](audiences.md#send-an-audience-segment-to-snowflake).

## Importing Snowflake data into Audiences

Clay Audiences supports importing data directly from Snowflake using a SQL query, letting you bring in product usage signals, website analytics, or any other warehouse data and layer it alongside CRM records and Clay-sourced contacts — all deduplicated around a shared identifier like company domain.

### Setting up key pair authentication

Clay uses **Key Pair Authentication** for Snowflake. You'll upload a private key file (`.p8`) to Clay, and assign the matching public key to your Snowflake user.

If someone on your team has already set up the Snowflake connection and shared the `.p8` file with you, skip ahead to **Connecting in Clay**.

To generate a new key pair, run the following commands in your `Terminal` (not in Snowflake):

`openssl genrsa 2048 | openssl pkcs8 -topk8 -nocrypt -out snowflake_key.p8openssl rsa -in snowflake_key.p8 -pubout -out snowflake_key.pub   `

This creates two files: `snowflake_key.p8` (your private key) and `snowflake_key.pub` (your public key). Treat the `.p8` file like a password — do not share it openly.

Next, extract the public key as a single line (Snowflake requires it without line breaks):

`cat snowflake_key.pub | grep -v"PUBLIC KEY" | tr -d'\\n'   `

Assign the public key to your Snowflake user by running this in a Snowflake worksheet:

`ALTERUSER YOUR_USERNAMESET RSA_PUBLIC_KEY='paste_the_single_string_here';   `

Move the private key somewhere easy to find for the next step:

`cp ~/snowflake_key.p8 ~/Downloads/snowflake_key.p8   `

### Connecting in Clay

1.  In your Audiences workspace, navigate to the `Companies` or `People` tab and click `Add data`.
2.  Click `Add source` → search for `Snowflake` → select `Import from Snowflake`.
3.  Click `+ Add account` and fill in the connection fields.
4.  **Finding your Account Identifier:** In Snowflake, click your name or initials in the bottom-left corner, then click `View account details`. Copy the Account Identifier — it will look something like `ABCDEFG-XYZ12345`.
5.  Click `Test Account and Save`.

If your Snowflake account restricts connections by IP address, see the static IP allowlisting guidance under [Connecting to Snowflake](#connecting-to-snowflake).

### Writing your SQL query

After your account connects, Clay prompts you to enter a SQL query. This determines exactly which data is imported into Audiences.

`SELECT    domain,      company_name,      total_sessions,      last_session_at,      trial_status,      engagement_score   FROM your_database.your_schema.your_table_or_view   `

Any valid `SELECT` works — tables, views, joins, and aggregations are all supported. Two things to keep in mind:

-   **Use fully qualified table names** (`DATABASE.SCHEMA.TABLE`). Snowflake doesn't always default to the database and schema you expect based on your connection settings.
-   **Test your query in a Snowflake worksheet first** to confirm it returns the rows you expect before connecting it to Clay.

Click `Test` to preview results, then click `Continue`.

If a query runs too long, Clay stops it and shows `Your query took too long to complete. Simplify the query or precompute its results into a table, then import from that table.` There are two ways to fix it:

-   **Simplify the query.** Remove joins, aggregations, or columns you don't need so the query finishes faster.
-   **Precompute the results in Snowflake.** Run the expensive query in Snowflake, save its output to a table, then point your Clay query at that table with a simple `SELECT`.

### Configuring Import sync

Once your source is connected, toggle on `Import sync` to keep your Audiences data current automatically.

When enabled, `Import sync` runs:

-   **Incremental imports:** with a timestamp field, Clay imports rows whose timestamp is later than the start of the last successful sync. The default cadence is every **15 minutes** on Enterprise plans or once **daily** on Growth plans. Without a timestamp field, the default is every **12 hours** on Enterprise plans or once **daily** on Growth plans.
-   **A full sync once a week** — refreshes all data and reconciles deleted records.

There is no manual **Sync now** button for a Snowflake Audiences import. For rows that missed the timestamp cutoff, see [Why did incremental sync skip a late-arriving Snowflake row?](#why-did-incremental-sync-skip-a-late-arriving-snowflake-row). If you added a column to your field mapping, see [when a newly mapped field fills in](audiences.md#i-added-a-new-snowflake-column-to-my-mapping--when-will-the-data-sync-in).

To check sync status or update settings, click `Add data` in your Audiences workspace, find the Snowflake integration, click the `⋯` menu, and select `Settings`.

![](https://cdn.prod.website-files.com/687e604972375496b891fe58/69d69a5b28b82f127cdc128d_Snowflake%20Integration%20Image%20\(2\).webp)

#### Why did incremental sync skip a late-arriving Snowflake row?

Suppose a successful sync starts at 06:00. A row arrives at 06:05 with an upstream timestamp of 05:46. The next incremental sync skips it because that timestamp is earlier than 06:00. Clay compares the timestamp with the previous successful sync's start time. The weekly full sync reads every row returned by your query.

Use a UTC timestamp that records when a row is inserted or updated in the Snowflake table your query reads. If you correct timestamps for affected rows at the source, the next incremental sync can pick them up. Avoid using `CURRENT_TIMESTAMP()` as the timestamp field in the import's `SELECT`. It gives every returned row a fresh timestamp on each run.

### Setting a unique identifier

Select the field that uniquely identifies each record in your Snowflake data. Clay uses this to determine whether an incoming row should create a new Audiences record or update an existing one. For company data, `domain` or `work_email_domain` are common choices.

### Configuring Import record matching

Import record matching lets Clay deduplicate records across multiple sources. For example, if you're importing from both Snowflake and Salesforce, matching on `domain` ensures a single company row reflects data from both.

When `Import sync` is on, you must choose an Import record matching option before you can save the import — otherwise Clay shows "Choose how to match records before saving." Click `Set up` next to `Import record matching`, choose **Match existing records (Recommended)** or **Import without matching**, and if you're matching:

1.  Choose an alias field (e.g. `Domain`) under `When`.
2.  Map that alias to the corresponding field in each connected source under `In`.
3.  Clay will merge records where the alias values match exactly.

![](https://cdn.prod.website-files.com/687e604972375496b891fe58/69d69a4ceb012f4e97a8ad42_Snowflake%20Integration%20Image%20\(1\).webp)

Matching runs when each record is first imported: settings apply only to records imported after you save them, and records already in Audiences are not merged retroactively. See [Import record matching](audiences.md#entity-resolution-and-deduplication) in the Audiences docs for both options.

#### What if my Snowflake source doesn't have a domain column for Import record matching?

In the Import record matching dialog, each source under `In` gets one dropdown, and you can select one field per source. You don't have to map every source. If your Snowflake query doesn't return a column that matches the alias field — for example, no domain or website column when matching on `Domain` — leave the Snowflake dropdown blank and click `Done`. Import record matching still runs for the sources you did map, such as Salesforce and CSV imports.

Keep in mind:

-   **An unmapped Snowflake source isn't deduplicated against your other sources.** Import record matching can't merge Snowflake records with matching records from your other sources when the Snowflake dropdown is blank, so the same company may appear as separate records.
-   **You can map the Snowflake column later.** Once your team confirms which column holds the domain (or you add one to your SQL query), click `Edit` next to `Import record matching` and select it. The change applies only to records imported after you save.
-   **Domains are normalized before they're compared.** When the alias field is `Domain`, Clay strips the protocol (`https://`), `www.`, any path or query string, and subdomains before comparing values, so `https://www.acme.com/about` and `acme.com` match. Different top-level domains (for example, `acme.com` and `acme.io`) do not match.

### Mapping fields

After your query runs, Clay displays the columns it pulled in and lets you map them to Audiences fields.

-   Click `Auto-map` to automatically match Snowflake columns to existing Clay fields.
-   To add additional mappings, click `+ Add mapping`. If the destination Clay field doesn't exist yet, select `Create field`, choose a field type (Text, Email, URL, Number, Date, or Checkbox), and name it.

### Why does an Audiences import fail with no current schema?

If the import says `Failed to read staged file` and `This session does not have a current schema`, Snowflake could not create the temporary file format Clay uses to read the staged results. Fully qualifying tables in your `SELECT` leaves the session's current schema unchanged.

1.  Check the **Database** and **Schema** in the import setup. The import values take precedence over the values on the Snowflake Key-Pair connection. To edit the connection defaults, go to **Settings** → **Connections**, open the connection's menu, and select **Reconnect**.
2.  Ask your Snowflake administrator to confirm that the database and schema exist, the connection role can use them, and the role can [create a temporary file format](https://docs.snowflake.com/en/sql-reference/sql/create-file-format#access-control-requirements) in that schema.
3.  Save the corrected settings and check the next import run.
