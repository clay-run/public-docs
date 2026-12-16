---
title: Monitor for job changes
description: Track job change trends and leverage timely insights for proactive
  decision-making.
last_synced: 2026-04-26T01:40:12.599Z
---

# Monitor for job changes

Track job change trends and leverage timely insights for proactive decision-making.

Job Change Signals notify you when monitored contacts switch roles, helping you transform existing relationships into new opportunities.

-   **Sales**: Monitor champions who may bring your solution to new companies.
-   **Customer Success**: Stay ahead of account changes and engage new decision makers.
-   **Operations**: Keep contact data fresh with automatic CRM updates.

**_Cost:_** _Each check consumes 1 action plus 0.2 data credits._

## Monitoring job changes

To set up Job Change Signals in your workbook:

1.  Click `+ Add` in the bottom navigation bar of your workbook, then under **Signals** select **Job change**. This opens the "Track people for job changes" setup wizard.
2.  In **Step 1 (Select a source)**, choose how to provide the contacts you want to monitor:
    -   **Use existing Clay table** (most common): select the Clay table and view containing your contacts, then choose the column that holds each contact's professional profile URL.
    -   **Import from CRM**: import contacts directly from your connected CRM.
    -   **Import CSV**: upload a CSV file containing professional profile URLs.

    The source must include a professional profile URL for each contact you want to monitor.
    -   **Professional profile URL stored in Salesforce?** If the professional profile URL exists in Salesforce but isn't yet a column in your Clay table, add a [Salesforce Lookup Record](salesforce-integration-overview.md) column first — it returns all fields on the Contact record, including any profile URL fields.
3.  Optionally, enable `Initial check`.
    1.  The Job Change Signal monitors for new changes **going forward** from when you set it up — it will not automatically surface contacts who had already changed jobs before monitoring started. Enable Initial check to also scan for recent past job changes. It checks each contact's **work history** for role changes within your chosen lookback window: **3 months**, **6 months**, or **1 year**.
4.  Set how often the Signal should run.
5.  Optionally, add enrichments to gather additional data.
6.  Optionally, `Add sample results`.
    -   This lets you preview how the data will appear after any changes actually happen.
7.  Click `Save and run X rows` to finish.

**Need regular data updates instead of specific change monitoring through Signals?** Check out [scheduled columns](https://www.clay.com/university/guide/scheduled-columns) and [scheduled sources](https://www.clay.com/university/guide/scheduled-sources).

## FAQs

### Does Clay have a built-in persistent contact ID that follows someone across job changes?

No. Clay does not have a native persistent person identifier equivalent to a third-party data provider's contact ID (such as a ZoomInfo Contact ID). Instead, **the contact's professional profile URL** is the practical stable anchor — because a person's professional profile follows them across employers, it lets Clay continue tracking that contact after a job change.

For this reason, the Job Change Signal requires each contact's professional profile URL as input. When Clay detects that the person's current employer no longer matches your records, it fires an event so you can re-enrich or update your CRM.

### Can I change which contacts my Job Change Signal monitors?

No — the contacts table a Job Change Signal monitors is selected when the signal is first created and cannot be changed afterward via **Edit Signal**. Attempting to edit the signal will show the contacts table field as locked.

To monitor a different contacts table, create a new Job Change Signal and select the new table. Clay creates a new results table for the signal.

### Why does my saved profile column show “Please select a valid value”?

The profile column is locked after you create a Job Change Signal. Check whether the original column still exists in the source table. If it was removed or you need to monitor a different column, create a new Job Change Signal and select the correct profile column during setup. After checking the new signal, disable the old signal in **Edit signal**.

### How do I reuse my results table setup when I rebuild a Job Change Signal?

Each Job Change Signal creates its own results table. Duplicating the old table or opening its template does not connect that table to the new signal.

1.  Create the new signal before disabling the old one.
2.  In the old results table, select the enrichment and formula columns you want to reuse, then click **Save as function**.
3.  Name the function and check its inputs and outputs.
4.  In the new results table, add the function and map its inputs to columns in that table. For details, see [Functions](functions.md).

### Will correcting a profile URL give an existing row a fresh check?

The signal keeps its comparison snapshot by source row. If a row already has a snapshot, editing its profile URL or choosing **Save and re-run** does not reset that snapshot. A new row in the monitored view can get a fresh first check once it has a valid profile URL. If you need to use a different identifier column, rebuild the signal and select that column during setup.

### How do I track contacts who change jobs ("movers") and refresh their details?

Use the **Job Change Signal** (see setup steps above). It monitors each contact's professional profile URL on a schedule you set. When a job change is detected, you can attach enrichment columns — such as Enrich Person, Find Work Email, or Find Phone — to pull the contact's updated company, title, and contact information automatically.

If you also want a stable custom contact ID that survives job changes, build a **formula column** using fields that don't change with employment:

-   **Personal email** — the most durable option; doesn't depend on employer
-   **Professional profile URL** — follows the person across jobs (note: the URL's custom username portion can occasionally be edited by the user, so it is not fully immutable)

Avoid basing a custom ID on work email, company name, or a CRM contact ID, since all of these can change when someone switches employers.
