---
title: Auto-delete in tables
description: Efficiently process and enrich large volumes of data using passthrough tables with compatible webhook, send table data, signal, and Audiences sources.
last_synced: 2026-04-26T01:39:41.622Z
---

# Auto-delete in tables

Efficiently process and enrich large volumes of data.

**Note:** Enterprise workspaces have the full auto-delete settings by default. Tables with an Audiences source can also offer basic auto-delete settings.

Auto-delete removes eligible rows from a Clay table to make room for incoming records. To enrich or export incoming data before deletion, configure action columns on the table. Auto-delete leaves data already written to a destination such as a CRM or data warehouse in place.

**Tip:** You can receive advance warning before your table reaches the row limit by enabling the **Row count limit** alert in [Table alerts](table-alerts.md). The default threshold is 45,000 rows, and notifications can be delivered via email or Slack. Table alerts are opt-in and configured per table — no notification is sent automatically when a table hits the 50,000-row limit.

**Note that auto-delete does not apply to CSVs, including bulk uploads at high volumes.**

## **Enable auto-delete**

Follow these steps to set up auto-delete:

1.  Open a table.
    -   Note: To fully bypass the 50,000 record source limit, the table source must be **webhooks**, **send table data**, a **signal source**, or an **Audiences source**. For all other source types, the source will still accumulate rows toward the 50,000 limit even with auto-delete enabled. A warning appears during setup if your table includes incompatible sources.
2.  Open the auto-delete settings:
    -   Click the **table title** and select **Enable auto-delete**.
    -   Click the **auto-delete icon** (archive icon) in the bottom toolbar.
    -   If the continuous data warning appears and you can edit the table, click **Set up auto-delete** in the banner.
3.  In the dialog that appears, check **This table uses a webhook, send table data, signal, or Audiences source.**, then click **Configure auto-delete**.
    -   If your table uses an incompatible source type, auto-delete will still delete rows, but the source record count continues accumulating toward the 50,000 limit.
4.  Under **Auto-delete mode**, select one of the following options:
    -   **Disabled** — Rows will not be automatically deleted.
    -   **Delete when all actions finish** — A row becomes eligible for deletion when none of its action columns are in progress. Without a Success column, even a row with failed, skipped, or never-run actions can qualify.
        -   You can select one **Success column**. That action must report success on the row. An action skipped because its run condition was unmet cannot satisfy this requirement. If your workflow intentionally skips that action on some rows, use conditional rules to define which rows can be deleted.
    -   **Delete based on conditional rules** — Deletes eligible rows that match your filters. Use this mode to check dates, column values, or action results.
        -   Click **Add filter** and add at least one rule. Use **And** to require every condition, or **Or** to match any condition. For example, to require results from two export actions, add a **has results** filter for each action and combine the filters with **And**. The rules control deletion eligibility. The table's run settings still control which actions run.
5.  Optionally, enter a value in the **Number of rows to keep** field. This sets how many of the most recent rows are retained in the table when auto-delete runs. Leave the field empty to use the default of 100 rows. **This value does not block new inserts** — the table continues accepting new rows until it reaches the 50,000-row hard ceiling, regardless of the keep-limit setting.
6.  Click `Save changes`.

**Warning:** Deleted rows are not recoverable.

## How conditional rules decide which rows auto-delete removes

In **Delete based on conditional rules** mode, auto-delete checks your filters on rows with no action still in progress.

**Number of rows to keep** in conditional rules mode applies only to rows that match your rules. Auto-delete keeps the most recent matching rows (100 by default) and deletes the older matching rows. Rows that don't match your rules are never deleted by auto-delete.

### Delete rows based on age

A date filter uses a fixed date and time. For a cutoff you update manually, add a **Created At** filter with **less than** and enter the cutoff.

For a rolling cutoff, use a checkbox formula that compares the row's date with a scheduled action column that returns the current date. A formula based only on **Created At** and today's date keeps its last value as time passes. Auto-delete checks that stored value, so a row can age past the cutoff while its checkbox is still unchecked.

Follow [Scheduled columns](scheduled-columns.md#formula-column-date-value-didnt-update-after-a-scheduled-run) to set up a scheduled date input and keep table-level Auto-run on. In auto-delete, add a filter where your checkbox **is checked**. Verify the checkbox values on a small sample before saving the deletion rule.

### What the "is from source" and "is not from source" filters check

The **is from source** and **is not from source** filter conditions check which source originally created each row. Clay records that source when the row is created, and it never changes afterward, even if the record later changes or leaves the list in your CRM.

-   **is from source** matches rows that were created by the source you select.
-   **is not from source** matches rows that were created by a different source, or by no source (for example, rows added manually).

For example, take a table whose only source is **Import objects from HubSpot**. A rule of "is not from source **Import objects from HubSpot**" never matches any of the imported rows, so auto-delete never deletes them.

### Can auto-delete remove rows when a contact leaves my HubSpot list or segment?

Not on its own. The **Import objects from HubSpot** source doesn't remove or flag rows for contacts who have since left the HubSpot list. Each refresh only brings in the list's current members, and rows for contacts who left stay in the table. The source filter conditions can't detect this either, because a row's original source never changes.

To have auto-delete remove contacts who are no longer in your HubSpot list:

1.  Add a column that checks whether each contact is still in the list. Clay has no built-in action that checks a single contact's list membership, so use one of these options:
    -   In HubSpot, create a contact property that tracks membership in the list (for example, one kept up to date by a HubSpot workflow). Then add a HubSpot **Look up object** column in Clay to read that property for each row.
    -   Add an HTTP API column that calls HubSpot's API to get each contact's list memberships.
2.  Re-run that column regularly so it reflects current list membership. Rows are only flagged when the column is re-run.
3.  Open the auto-delete settings, select **Delete based on conditional rules**, and add a filter on the membership column (for example, where the membership value shows the contact is no longer in the list).
4.  Turn on **Archive deleted rows** if it's available in your workspace, so you can download deleted rows as a CSV for up to 30 days.
5.  Click `Save changes`.

**Tip:** Test your rule on a small batch of rows before applying it to the whole table. Deleted rows are not recoverable.

## Keeping space for incoming records

Clay checks the destination’s [table row limit](plans-and-billing.md#table-row-limits) before writing incoming records. Cleanup runs separately. A write that leaves a row with no actions in progress can queue a cleanup about a minute later. If records arrive faster than cleanup clears space, the table can reach the limit and reject new records.

**The "Number of rows to keep" setting is not an insert barrier.** Setting it to, for example, 30,000 does not stop new rows from being created once the table contains 30,000 rows. New records can enter the table until it reaches its row limit. Auto-delete then trims completed rows back down to your keep-limit each time it runs. The table will temporarily hold more rows than the keep-limit between auto-delete runs — this is expected behavior, not a sign that something is broken.

**Retry from the sender after capacity is available.** Auto-delete clears space for new requests. For webhook sources, check the sender’s delivery log and resend missing events after the table has room. See [Monitor webhook responses](webhook-integration-guide.md#what-http-responses-does-a-monitor-webhook-return) to distinguish a rejection from an accepted delivery.

**Best practice:** Set **Number of rows to keep** to a value well below 50,000. For example, setting it to 40,000 creates a 10,000-row buffer — auto-delete continually trims the table back to 40,000, leaving room for new records to arrive before the limit is reached. Keeping this value too close to 50,000 increases the risk of the table bursting past the limit during a high-volume burst.

## Continuous data warning

A standard table can show this warning at any row count when auto-delete is off, your workspace has the passthrough feature, and the table has a webhook or webhook subscription with no incompatible sources attached. You can dismiss the warning. See [Webhooks in Clay](webhook-integration-guide.md#limits) for the warning text and webhook limits.

## Source compatibility

Whether auto-delete lets imports continue past the source record limit depends on the source. The following sources can support passthrough:

-   **Webhooks**
-   **Send table data**
-   **Signal sources** (e.g., web intent, job posts, news & fundraising, and other signal-based sources)
-   **Audiences**

All other source types — such as CRM integrations (Salesforce, HubSpot), CSV and bulk uploads, Find people sources (including Sales Navigator), Snowflake, and database connections — will continue accumulating toward the 50,000 limit even when auto-delete is enabled. Auto-delete will still delete rows from the table for those sources, but the underlying source record count is not cleared.

**Configuration warning:** When enabling auto-delete on a table that includes incompatible sources, Clay displays a warning: "This feature works for webhook, send table data, signal, and Audiences sources. All other source types will stop importing after 50,000 records, even with auto-delete enabled."

**Incompatible source banner:** If auto-delete is already enabled and your table has one or more incompatible sources, a warning banner appears on the table. The banner title reads "Auto-delete is on with a source that isn't compatible." when exactly one incompatible source is present, or "Auto-delete is on with sources that aren't compatible." when multiple incompatible sources are present. The banner highlights the source closest to the limit with a description like: "[source name] has processed 12,000 of 50,000 records maximum." A details view lists all incompatible sources with their counts in the compact format `12,000 / 50,000`. Auto-delete can still remove eligible rows, but deleting rows leaves the incompatible import source's count unchanged. For example, a Snowflake source at 50,000 can stop adding records even when its table has room. See [how to resume imports after reaching the source limit](sources.md#my-salesforce-hubspot-snowflake-or-crm-import-is-returning-0-new-records).

**Processing more than 50,000 records with an incompatible source:** If your source is incompatible and you need to handle a volume larger than 50,000 records, you have these options:

-   **Add a fresh import source.** Where the import supports it, you can [add another source to the same table](sources.md#my-salesforce-hubspot-snowflake-or-crm-import-is-returning-0-new-records).

-   **Switch to a webhook-based pipeline.** Move the data collection outside of Clay and push results in via a Clay webhook source. For example, use an external automation tool (such as Make, Zapier, or n8n) to run your Sales Navigator search and POST each record to a Clay webhook. An eligible webhook intake table can accept more than 50,000 records over time while it stays below the table's row limit. See [webhook limits](webhook-integration-guide.md#limits).
-   **Split across multiple tables.** Create a new table with the same source settings. Each new table starts its source record count at 0 of 50,000, so you can continue processing until that table reaches its limit, then create another. This works well when your searches are naturally segmented (for example, by region or persona) but requires manual management.

**Continuous-streaming workflows:** Auto-delete allows a table to keep importing new records indefinitely only when the source continuously pushes incoming data — specifically, webhook, send table data, and signal sources. For scheduled CRM or database imports (such as Gong, Salesforce, HubSpot, or Snowflake queries configured to run on a recurring schedule), enabling auto-delete will delete processed rows from the table, but the source will still stop importing after 50,000 records are reached. To process records continuously — for example, enriching every new Gong call as it completes — use a **webhook source** in Clay and configure the external system to push records to Clay as they are created. For Gong specifically, you can do this with Gong's automation rules: create a webhook source in Clay, copy the webhook URL, then set up a Gong rule to send the call ID to that URL whenever a new call is processed.

### Does auto-delete work for the table that sends data or the table that receives it?

The **send table data** option in auto-delete refers to the table's **source**, not to its action columns. It applies to the **receiving (destination) table**: the table whose source was created by a Send Table Data column in another table. When you add a Send Table Data column, Clay creates a send table data source on the destination table, so auto-delete on the destination table can process and delete the incoming rows there without hitting the 50,000-record source limit.

Having a Send Table Data column does not make the **sending table** compatible with auto-delete. The sending table's compatibility depends only on its own source. For example, if the sending table's source is a CSV import or a HubSpot import, it still stops importing after 50,000 records even with auto-delete enabled. If the sending table's own source is a webhook, send table data, signal, or Audiences source, auto-delete lets the sending table keep importing past 50,000 records too.

## Archive deleted rows

**Note:** Archive deleted rows is in early access. Contact your Clay account team to have it enabled for your workspace.

When archive is enabled, the **Archive deleted rows** toggle appears in your auto-delete settings. Turning it on stores a copy of every auto-deleted row for up to 30 days after deletion. Archived rows can be downloaded as a CSV file from the History modal.

You can also select an **Indexed column** in the archive settings. Indexing a column lets you search for and retrieve specific deleted rows within the 30-day archive window.

To view deletion activity, open the **History** modal and select the **Auto-deleted rows** tab. The tab shows a daily and monthly breakdown of how many rows auto-delete has removed, so you can track throughput over time.
