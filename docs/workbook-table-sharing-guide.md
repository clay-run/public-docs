---
title: Share workbooks and tables as templates
description: Share Clay workbooks and tables as templates, keep reusable table structures, and move workbooks between workspaces.
last_synced: 2026-04-26T01:40:56.186Z
---

# Share workbooks and tables as templates

Share your Clay workbooks and tables. To copy a workbook to another workspace or account, see [Move a workbook to a different workspace](#move-a-workbook-to-a-different-workspace).

In Clay, you can share tables and workbooks via a public link or specific emails. Follow these steps to share your table or workbook.

## Share a workbook or table

1.  Click the workbook title and select **Edit workbook settings**. If you're sharing a table, click on the table's title or locate the table settings icon in the bottom right corner.
2.  Scroll to **Share as template** and turn it on.
3.  Copy the public link to share the template with anyone or share with specific emails.

Note that when sharing as a template, only the table structure and one row of sample data are shared. If you need to share your table data, you can export the table as a CSV file.

**Table limit:** By default, workbooks with more than 10 tables cannot be duplicated or shared as templates. If your workbook exceeds this limit, contact Clay support to have the limit raised for your workspace.

If a shared workbook contains a Monitor webhook source, a workbook copy that includes it gets a fresh webhook URL. In the copied workbook, open the webhook column’s **Edit source** settings and copy the new URL. Configure the sending system to use that URL for deliveries to the copy. The original workbook keeps its URL.

## Keep a reusable table structure

**Share as Template** generates a public link that anyone can use to copy your table structure into their workspace. If you want a private, reusable starting point without creating a public link, you can duplicate the table and move the copy to a dedicated workbook:

1. Right-click the table on the workspace homepage (or open the table's title menu) and select **Duplicate table**.
2. Open the duplicated table, click its title, and select **Move table** to place it in a separate workbook you use as a template library.

Duplicating copies the table structure, column definitions, and run settings but not enriched row data, so the copy starts empty and ready to use. Whenever you need a fresh working copy, duplicate from this table.

**Tip:** Add `[Template — Do Not Delete]` to the table name to make it clear which table should be duplicated rather than edited directly.

## Move a workbook to a different workspace

You can use Share as Template to copy a workbook into any workspace you have access to — including a different workspace under the same login.

### Same login, different workspaces

1. Open the workbook in the source workspace.
2. Click the workbook title, select **Edit workbook settings**, turn on **Share as template**, and copy the link.
3. Make sure your account is already a member of the destination workspace. If not, add yourself via the workspace's member settings first.
4. Open the template link in your browser. If you have access to multiple workspaces, Clay will prompt you to choose which workspace to create the workbook in. Select the destination workspace and create the workbook.

Tables, columns, formulas, and enrichment column configurations all copy over. Audiences and credits stay tied to the original workspace and are not transferred.

**Row data does not transfer.** The template link copies only the table structure and one row of sample data — your existing rows are not included. To bring your row data to the new workspace, export each table as a CSV from the source workspace, then import those CSVs into the corresponding new tables. When prompted during import, choose **Save and don't run** to avoid re-triggering enrichments on the imported rows.

**References between tables:** When you copy a whole workbook, Lookup Rows and Send Table Data columns that target tables inside that workbook are remapped to the copied tables. Set a new target for columns that pointed outside the workbook. If you copy a single table, reconfigure any Lookup Rows columns that read from other tables.

**Integration accounts:** Source workspace accounts and API keys do not move with a template, even under the same login. In the destination workspace, connect the integrations you need and select the destination account in any column that still needs one.

### Move multiple workbooks or a folder

Share each workbook as a template and use CSV export and import for each table’s row data. Clay’s template sharing works one workbook at a time. If a workbook is above the [table limit](#share-a-workbook-or-table), split it into smaller workbooks before sharing or ask Clay support about a higher limit. Reconfigure references that now point outside the copied workbook.

### Separate Clay accounts (different logins)

There is no native one-click migration between two unrelated Clay accounts. The recommended approach:

1. Share each workbook as a template to recreate the table structure in the new account.
2. Export each table's row data as a CSV from the source workspace.
3. Import those CSVs into the corresponding new tables in the destination account. When prompted, choose **Save and don't run** to import the rows without triggering enrichments — this prevents enrichment columns from re-running on every imported row and consuming credits. If you want to permanently prevent auto-run on future additions as well, turn off **Auto-run** in the table settings before importing. See [Auto-run](auto-run.md) for details.
4. Reconnect any integrations and reconfigure enrichment columns that reference connections from the source workspace.

The same rules for [references between tables and integration accounts](#same-login-different-workspaces) apply when you use a separate login.

### Billing when consolidating two workspaces

Each Clay workspace has its own plan and bills independently — there is no automatic billing merge. Consolidating two workspaces means keeping one plan and canceling the other.

Once you have moved all workbooks and data to the workspace you're keeping:

1. Verify everything you need is accessible in the destination workspace.
2. Go to **Settings → Plans & billing** in the workspace you're leaving.
3. Select **Cancel plan** to cancel its subscription.

**Credits and plan features do not transfer between workspaces.** If the workspace you're leaving has unused data credits, spend them before canceling — when a plan is canceled, the credit balance is capped at the Free plan's rollover limit (200 credits), and any credits above that are forfeited. See [Plans & billing](plans-and-billing.md) for details on how cancellation affects your credit balance.
