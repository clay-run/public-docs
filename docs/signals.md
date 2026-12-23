---
title: Signals in Clay
description: Learn about Signals, a way to monitor changes to your contacts like
  promotions, job changes, or new hires.
last_synced: 2026-09-18T03:51:09.234Z
---

# Signals in Clay

Learn about Signals, a way to monitor your contacts and target companies for changes.

Signals use Clay credits. Billing depends on the signal: some charge per matching result and others charge for each record they check. Review the estimated spend before starting a scheduled signal.

**Signals in Clay can track these types of events:**

-   [New hires](new-hire-signal-overview.md): Track recent hires at target companies.
-   [Promotions](promotion-signal-overview.md): Track when contacts are promoted within their company.
-   [Job changes](job-change-signal-overview.md): Track when contacts move to a new company.
-   [Job postings](#why-did-my-job-posting-signal-return-fewer-results-than-expected): Track new openings at companies you monitor.
-   [News & fundraising](monitor-for-news-fundraising.md): Watch for company news, funding rounds, and other announcements.
-   [Topic intent](topic-intent.md): Monitor companies or people researching topics you care about.
-   [Web intent](website-tracking.md): Identify companies that visit your website and see which pages they viewed.

Looking to monitor a specific enrichment? [Learn how to create Custom Signals.](custom-signals.md)

## Setting up a Signal

For a table-based signal, prepare a source table with the companies or contacts you want to monitor and a column with the appropriate identifier:

-   New hires and job postings use a company domain or company profile URL.
-   News & fundraising uses a company domain.
-   Job changes and promotions use a person identifier, such as a professional profile URL.
-   Topic intent uses a company domain or a person's professional profile URL, depending on whom you monitor.

1.  Open **Signals** and choose a signal from the quick links or **New signal**. You can also choose a signal from your workbook's **Create** panel.
2.  Select the source table, the view, and the column containing the identifier. The signal checks rows visible in that view. To switch to a different table or view after saving the signal, create a new signal.
3.  Configure the signal's filters.
4.  Choose a run frequency. Scheduled signals typically offer **Quarterly**, **Monthly**, **Biweekly**, **Weekly**, and **Daily**, with **Monthly** selected by default. For topic intent, **Weekly** is the default and the shortest interval.
5.  Optionally, add enrichments and select **Add sample results** to preview what the output will look like. Use **Keep sample results in table** to control whether the sample rows stay.
6.  Click **Save**.

### Edit an existing Signal

1.  Click the signal's results column header. The column uses the icon for its signal type and is named **Event: [Signal Type]** by default.
2.  Click **Edit signal** and make your changes.
3.  For a scheduled signal, use **Save only** to keep the changes without running it, or **Save and re-run** to run it immediately. If it has never run, the second option is **Save and run**. Signals without a schedule show a single **Save** button.

After **Save and re-run** or **Save and run**, Clay confirms whether a new signal check started. You'll see `Signal saved · Check started` when the check starts. If Clay saved your changes but couldn't start a new check, you'll see the warning `Signal saved, but a new check couldn’t start. Try again in a few minutes.` Wait a few minutes, then try again. **Save only** saves your changes without a confirmation message.

## Monitoring a segment in Audiences

To monitor records in [Audiences](audiences.md), open the segment's **Signals** tab and select **Add signal**.

-   Account segments offer topic intent, web intent, new hires, news & fundraising, and job postings, depending on your workspace's access.
-   Contact segments offer topic intent, job changes, and promotions.

## FAQs

### Can I set a signal on the first of the month?

Currently, signals can only be adjusted by frequency, not set to run at specific times.

### Can I schedule a Signal to run on a specific day of the week, like every Monday morning?

No. Signals run on a frequency, not on a specific day or time. In a Signal's **Run settings**, the **Frequency** options are Daily, Weekly, Biweekly, Monthly, and Quarterly. There is no option to pick a day of the week (such as Monday) or a time of day for a Signal run.

You can still make a weekly Signal land on the day you want by resetting its schedule on that day. See [How do I move my Signal's schedule to a different day of the week?](#how-do-i-move-my-signals-schedule-to-a-different-day-of-the-week)

### Why does my weekly Signal run on Wednesday (or another day I didn't choose)?

A Signal's schedule counts forward from when its previous run finished. Each frequency adds a fixed interval to that point:

-   **Daily:** 24 hours after the last run
-   **Weekly:** 7 days after the last run
-   **Biweekly:** 14 days after the last run
-   **Monthly:** 30 days after the last run
-   **Quarterly:** 90 days after the last run

For example, a weekly Signal whose last run finished on a Wednesday runs again the following Wednesday, and every Wednesday after that. If a Signal hasn't run yet, its schedule counts from when it was created.

Because Monthly and Quarterly Signals use fixed 30-day and 90-day intervals rather than calendar months, their run dates gradually move through the month instead of staying on the same date.

### How do I move my Signal's schedule to a different day of the week?

To change which day a weekly or biweekly Signal runs on, re-run it on the day you want it to land on going forward. For example, to make a weekly Signal run on Mondays:

1.  On a Monday, open the Signal: click the signal column header → **Edit signal**, or open it from the **Signals** tab in **Data hub**.
2.  In **Run settings**, confirm **Frequency** is set to **Weekly**.
3.  Click **Save and re-run**.

The Signal runs right away. Once that run finishes, future weekly runs are scheduled 7 days apart from it, so they land on Mondays. The **Run cadence** column on the **Signals** tab in **Data hub** shows when the next run is due (for example, "Next in 7 days").

Keep in mind:

-   **Only a new run moves the schedule.** Clicking **Save** without re-running, or changing the **Frequency**, keeps the Signal counting from its previous run, so the day doesn't change.
-   **The exact time follows the run.** The schedule counts from when the re-run *finishes*, not when you click **Save and re-run**, so to have the Signal run around a particular time of day (for example, Monday morning), click **Save and re-run** around that time.

### Does my Signal run automatically when new rows are added to my table?

No. Signals run on a fixed schedule — Daily, Weekly, Biweekly, Monthly, or Quarterly — not when new rows arrive in your table. If new companies or contacts are added via a webhook or other source, the Signal will pick them up on the **next scheduled run**, not immediately.

To trigger the Signal right away after new rows arrive, open the signal column header → **Edit signal** → click **Save and run** (or **Save and re-run** if the signal has run before).

### How do I run a signal on a filtered or growing list of companies from another table?

Use [Send Table Data](send-table-data.md) with a run condition to push qualifying rows to a destination table, then set up your signal to monitor that destination table:

1.  In your source table, add a **Send Table Data** column. Include the **company domain** in the columns you send — the signal needs a company domain or company name to look up company information.
2.  Optionally add a [run condition](conditional-runs.md) so only qualifying rows (for example, companies with a score of 50 or above) are sent. Enable **Update existing rows on re-run** to avoid duplicates as your source table grows.
3.  In the destination table, click the **"rows from: …"** source cell and use **Add to column** to extract the company domain into its own standalone column.
4.  Set up your signal in the destination table, selecting the company domain column as the identifier.

The signal runs on its scheduled cadence and checks all rows in the destination table — including rows that arrived via Send Table Data — **on the next scheduled run**, not immediately when they arrive.

**Why is "Company Record" showing `ERROR_MISSING_INPUT`?** The company record is not a field you can map inside Send Table Data — it populates automatically once a valid company domain or name is present in a table column and wired as the signal's identifier. If you see this error, confirm that: (1) the company domain is included in what you are sending, and (2) you have used **Add to column** to extract it from the **"rows from: …"** source cell into a standalone column in the destination table.

### What plans are Signals available on?

Signals are available on paid plans except Flex, and during a trial. For Web intent availability, see [Web intent](website-tracking.md).

### Why is my Signal returning 0 results?

Signals require a connected data source to run against — either a source table containing the companies or contacts you want to monitor, or an audience segment. Without a linked source table or audience segment (or if the linked table is empty or has been deleted), the Signal has nothing to check and will return 0 results. Confirm that your Signal is connected to an active Clay table with valid company identifiers (domain or LinkedIn URL) or contact LinkedIn URLs, or to a populated audience segment.

### Why did my Signal stop with “Credit balance too low”?

Clay can stop a credit-checked run before it processes records when the estimated cost exceeds the credits available to the signal. Check the workspace balance first. If the signal has its own **Credit limit**, also check the difference between that limit and the amount the signal has already spent.

For a Company Topic Intent signal on an Audience, also check the remaining balance of the [Audiences budget](https://university.clay.com/docs/credit-budgets#audiences), if one is assigned. When the run requires Data Credits, the estimated cost must fit within the workspace balance, the Audiences budget balance, and the signal's remaining limit wherever those controls apply. A run blocked by this check processes no records and uses no Data Credits.

Where **Credit spend limit** is available, an admin can increase the cap or use **Reset spend**. The limit counts cumulative spend. An Audience signal can show a warning when it reaches 80% of the cap and an error when it reaches the cap.

After fixing the balance or limit, click **Retry** if the error panel offers it. After you click **Retry**, Clay shows `Signal check started` when a new signal check starts, or the warning `Couldn’t start a new check. Try again in a few minutes.` when it can't start one yet. If the retry request itself fails, you'll see `Couldn’t retry this signal. Try again.` You can also open **Edit signal** and use **Save and run** or **Save and re-run** to start the signal again. If you use **Save only** after the schedule has paused, turn on **Enabled** to resume its schedule.

### My signal results on an Audience segment appear read-only — how do I analyze or act on them?

When a signal is attached directly to a segment in Clay Audiences, its results are written as signal data on each matching record — not as new rows in a separate editable table. The view you see on the audience surface is read-only: you cannot add AI columns to it or chain Clay table write actions (such as Slack messages, Google Sheets updates, or Salesforce writes) directly off it.

To analyze, score, or act on signal results, run the signal from a Clay table instead. Create or use a Clay table that contains the same companies you are monitoring — imported from your CRM, a CSV, or the same source that populated your audience segment — then, in the workbook's **Create** panel, select **Signals** and choose the relevant signal type to set up the signal there. Each matching event lands as a new row in the table, where you can add AI scoring columns, apply filters, and chain write actions to Slack, Google Sheets, or Salesforce normally.

**Two things to keep in mind:**

-   **Earliest publish date advances each run.** The signal's date floor moves forward after each run by default, so earlier articles become unreachable. If you want to cover a specific time window, open the signal column header → **Edit signal** → **Filter results** → set **Earliest publish date** to the start of the window you need.
-   **Credit limits on AI columns.** If your source table receives new rows automatically (for example, via a recurring source or [Send Table Data](send-table-data.md)), set a credit limit on any AI columns in the results table to avoid unexpected charges as new rows auto-run.

### My New hire signal on a company audience shows only one person per company — how do I get all the individual new hires?

When a New hire signal runs on a company audience, the audience view shows only the most recent new hire per company, along with a count of how many were detected. This is a display constraint: a company record can hold one value per field, so multiple hires at the same company cannot all appear in the same column.

Under the hood, Clay creates a separate signal event for each individual new hire — no data is lost. To process every hire individually through a workflow:

1.  In Workflows, create a new workflow (or open an existing one).
2.  Set the trigger to **"On a signal"** and select your New hire signal from the company audience.
3.  The workflow now runs **once per new hire**, not once per company. Each hire's professional profile URL, job title, location, and start date are available directly in the trigger output.
4.  Map those fields into your enrichment, scoring, or CRM steps as needed.
5.  To keep your People audience clean, use **Write to Audiences** at the end only for hires who pass your filters.

The workflow fires each time your signal runs and finds matching hires — its cadence follows the frequency you set for the signal (daily, weekly, etc.).

If the signal is finding fewer hires than expected, review the [New hire filters](new-hire-signal-overview.md#why-did-my-new-hire-signal-return-fewer-people-than-expected).

### How do I update or replace my master source table without breaking my signal workflows?

Signal columns reference their source table by its internal ID, not its name. Renaming a table won't break any connected signals — but replacing it with a different table will disconnect them unless you update each signal to point to the new one.

**Option 1 (recommended) — Update the rows inside the same table:**

The safest approach is to replace the data inside your existing source table so its ID stays the same:

1.  In your existing master source table, delete the old rows.
2.  Re-import your updated account list into the same table (via CSV, CRM sync, or any source).
3.  In each signal table, re-run the signal column (click the signal column header → **Edit signal** → **Save and re-run**) to check the updated account list.

Because the table ID hasn't changed, all downstream signal workflows remain connected automatically.

**Option 2 — Switch to a different source table (requires rebuilding each signal):**

The signal's Company Table, View, and Company Identifier fields are locked after the signal is created and cannot be updated via **Edit signal**. If Option 1 is not feasible — for example, if you need to monitor a fundamentally different set of companies — you will need to rebuild each affected signal.

To reuse your enrichment and formula columns in the new results table, save them as a [function](functions.md) and add it to the new table. See the [Job Change Signal rebuild steps](job-change-signal-overview.md#how-do-i-reuse-my-results-table-setup-when-i-rebuild-a-job-change-signal).

### How do I extend my signal to cover more companies?

A signal monitors only the companies visible in the **view** you selected from your source table when setting it up. Once the signal is saved, the table and view selection are locked and cannot be changed.

To cover more companies with the existing signal:

-   **Add more rows to the source table.** New companies added to the source table will be picked up automatically on the signal's next scheduled run, as long as they appear in the selected view.
-   **Broaden the selected view's filters.** In the source company table, edit the filters on the view the signal is using so it includes more rows — the signal will check those additional rows on the next run.

To monitor a completely different set of companies (using a different view), create a new signal.

### Why is the View field empty or locked when I open Edit Signal?

When editing an existing company-based signal (New Hire, Job Posting, etc.), the **Company Table**, **View**, and **Company Identifier** fields are permanently locked — they cannot be changed after the signal is first created. If the **View** dropdown appears empty or unselectable, this typically means the source company table the signal was originally built on has since been deleted.

Because these source fields cannot be re-pointed after creation, the fix is to rebuild the signal:

1.  In the workbook, expand the **Create** panel (click `+` if collapsed), select **Signals**, then choose the signal type (e.g., **New hire**).
2.  Configure your filters and set the desired run frequency.
3.  Click **Save**.

You can then delete the old signal. Rebuilding does not reprocess previously seen results.

To keep the columns you built in the old results table, follow the [steps to reuse them in the new table](#how-do-i-update-or-replace-my-master-source-table-without-breaking-my-signal-workflows).

### Is it safe to delete a View that my Signal is using?

No — deleting a View that a Signal references will break the Signal. Each Signal stores a reference to the specific View ID selected during setup and re-evaluates that View's current membership at the start of every run. If the referenced View is deleted, the Signal's next scheduled run will fail — it will not automatically fall back to the Default View or any other View in the table.

**Before deleting any View, check whether a Signal is using it:**

1.  Open each active signal's column header → **Edit signal** and note the View shown for that Signal.
2.  If the View is not referenced by any active Signal, it is safe to delete.
3.  If the View is referenced by an active Signal, rebuild the Signal before deleting the old View:
    -   In the workbook's **Create** panel, set up a new Signal of the same type, selecting your new View as the source.
    -   Confirm the new Signal is running correctly.
    -   Delete the old Signal, then delete the old View.

**Note:** Deleting a View only removes the saved filter and display configuration — it does not delete any rows, company data, enrichments, or other table settings.

### I want to find job postings by location or title — is that a Signal?

No. Signals monitor changes at companies or contacts already in your data source (new hires joining, contacts getting promoted, contacts changing jobs, etc.). They are not a way to search for job postings from scratch.

Clay has retired the **Find Jobs** source, which was the way to search job postings from scratch when creating a new table. To find companies that are hiring for a role, use a **Find Companies** search with job filters, or use the **Find Active Job Openings** enrichment on a company table. See [Why can't I find the Find Jobs source when creating a new table?](#why-cant-i-find-the-find-jobs-source-when-creating-a-new-table) for details.

### Why can't I find the Find Jobs source when creating a new table?

Clay has retired the **Find Jobs** source. You can no longer create a new Find Jobs source, so it doesn't appear when you search for "Find jobs" while creating a new table. Nothing is wrong with your workspace or settings.

Use one of these alternatives instead of the Find Jobs source:

-   **Find companies that are hiring for a role:** start a **Find Companies** search and add job filters such as **Job title**. This returns the companies hiring for those roles, not a list of individual job postings.
-   **Pull open job postings for companies already in your table:** add the **Find Active Job Openings** enrichment to your company table. See [How do I check for job openings at each company in my table?](#how-do-i-check-for-job-openings-at-each-company-in-my-table).
-   **Track new job postings at companies you monitor:** set up a Job Posting signal. Job Posting signals are not affected by the Find Jobs retirement.

### What data does the Find Jobs source pull from?

The Find Jobs source (now retired) draws from a dataset of job postings that can normally be found on the professional network. When you search by job title, location, seniority, posting date, or other filters in the Find Jobs panel, you are searching across that dataset — results reflect jobs that were publicly listed on the professional network at the time the data was indexed. The **Find Active Job Openings** enrichment column uses the same data source, so its results draw from the same professional network dataset.

To pull job postings sourced from company career pages or other job boards, use one of these enrichment integrations in your company table instead:

-   **TheirStack** — aggregates postings from thousands of job posting sources. Available under **Add enrichment → TheirStack**.
-   **PredictLeads Find open jobs** — sources from company career pages and professional networking platforms. Available under **Add enrichment → PredictLeads**.

### How do I check for job openings at each company in my table?

If you have a table of company domains or names and want to pull active job openings for each one, use the **Find Active Job Openings** enrichment column — not a Signal.

**To set this up:**

1.  In your company table, click `Add enrichment` and search for `Find Active Job Openings`.
2.  Map your company domain to the input field. You can optionally filter by job title keywords, job description keywords, location, or days since posted.
3.  Enable **Auto-run** on the table (click the ⛭ icon → **Run Settings**) so the enrichment fires automatically whenever you add a new company row.
4.  To keep job openings refreshed over time, open Table Settings (⛭) → **Run Settings** → toggle on **Re-run columns on a schedule** → select the Find Active Job Openings column → set the frequency to Daily (or as often as you need fresh results).

This gives you both behaviors: new companies you add are enriched automatically, and existing companies are re-checked for new job openings on each scheduled cycle.

**Tip:** The same pattern works for finding people — use the **Find People at Company** enrichment with your company domain to return contacts at each account, then combine auto-run and scheduled re-runs to keep results current.

**Tip: Extracting individual job roles from the output.** Each Find Active Job Openings cell holds a **list** of job postings — a company with 5 open roles returns all 5 in one cell, not as 5 separate rows. To get a usable per-role breakdown: click into any populated cell in the column, then in the Cell details panel click **Take action on list** → **Write each item to new row in other table**, and pick a destination table. Each job posting becomes its own row in that table. See [Send table data](send-table-data.md) for full configuration details.

### Which enrichment should I use to filter job openings by a specific country or city?

Use **Find Active Job Openings**, not the PredictLeads **Find open jobs** enrichment, when you need to scope results to a particular country or city.

-   **Find Active Job Openings** has a `Locations` field that accepts comma-separated countries or cities (e.g., `Germany` or `Berlin, United States`).
-   The PredictLeads **Find open jobs** enrichment only has an `Only jobs tied to a location?` toggle, which excludes jobs with no location tag but cannot filter to a specific place.

### Why do I see the same company name appear multiple times in my Find Jobs results?

This is expected behavior. **Find Jobs returns one row per job posting**, not one row per company. If a company has three open roles matching your criteria, it will appear as three separate rows — one for each posting. Each row represents a distinct job, and you can see the specific job title and URL in the cell details.

If you want only one posting per company, apply **Auto-dedupe** to the imported table. In Table Settings (⛭ → **Edit table settings**), enable **Auto-dedupe rows**, select the company name or domain column as the deduplication key, and choose whether to keep the oldest or newest row. Clay will reduce the results to one row per unique company. See [Table management settings](table-management-settings.md) for details.

### What happens to my existing Find Jobs tables now that Find Jobs is retired?

Clay has retired the **Find Jobs** source, so you can no longer start a new Find Jobs search. Existing Find Jobs sources stop finding new results on January 5, 2027. Rows already in your tables stay there.

To keep getting results from an existing Find Jobs table, switch it to a company search with the same job filters:

1.  Open the table that uses the Find Jobs source, then open the Find Jobs source.
2.  In the **Find jobs is retiring** notice, click **Find companies with matching jobs**.
3.  Clay opens a new **Find Companies** search with your Find Jobs filters carried over. Any filters that couldn't be carried over are listed on the search page — for example, excluded jobs can't be carried over.

The Find Companies search returns companies that are hiring for matching roles, not individual job postings. If you run it on a schedule, each company is added only once, so a new job posting at a company already in your table doesn't add a row. To keep getting individual postings, add the **Find Active Job Openings** enrichment or set up a Job Posting signal. See [How do I check for job openings at each company in my table?](#how-do-i-check-for-job-openings-at-each-company-in-my-table)

Your original Find Jobs source isn't changed. After Find Jobs sources stop finding new results, the notice title reads **Find jobs has retired**.

### Why does my New Hire signal say "Job functions are retiring"?

**Job functions** filters are retiring from people search. New Hire signals, and table columns that search for people, stop returning results on January 5, 2027 if they still use job functions. Job Posting signals aren't affected.

To keep the signal or column running:

1.  Open its settings and find the **Job functions are retiring** notice, which lists the job functions in use.
2.  Click **Remove job functions**.
3.  Add job title filters that cover the same roles. Without them, your results may broaden.
4.  Save your changes.

### Why did my signal use far more credits than I expected?

The credit rate shown in a signal's settings covers only the **signal monitoring** itself — checking your tracked contacts or companies for new matches. It does not include any enrichment columns in your results table.

When a signal fires and adds new matching rows to your table, every enrichment column with **auto-update** enabled runs automatically on those new rows. For example, if you have an AI enrichment column that costs 500 credits per row and the signal adds 60 new matches, that enrichment alone consumes 30,000 credits on top of the signal monitoring fee.

To avoid unexpected charges:

-   Check the per-row cost of each enrichment column in your results table before activating a signal.
-   Turn off auto-update on columns you don't want to fire automatically: open the column → `Run settings` → toggle off `Auto-update`.
-   To see the full per-column credit breakdown after a signal fires, click `History` in the lower right corner of your results table and select `Usage history`.

### Why did my Job Posting signal return fewer results than expected?

Check the **Limit results** setting inside the **Filter results** section of your signal configuration. By default, a Job Posting signal can return up to 1,250 job postings per run. If you previously entered a lower number — for example, 20 while testing — that value is saved and applies to every subsequent run.

To check or adjust it:

1.  Click the signal column header.
2.  Click **Edit signal**.
3.  Expand the **Filter results** section and review the **Limit results** field. Remove the value or enter a higher number.
4.  Click **Save and re-run**.

There is also a **Limit per company** option in the same section that caps how many job postings are returned for each individual company in your source table. Check this setting too if some companies appear to return fewer results than you expect.

New Job Posting signals created through the guided signal setup start with **Limit per company** set to **10**, so each company returns at most 10 job postings per run unless you change it. To get more postings per company, edit the signal and enter a higher number in **Limit per company** (up to 100, or lower depending on your plan), then click **Save and re-run**.

**Important:** The credit cost for a Job Posting signal is based on the number of **companies checked** in your source table view — not the number of job postings returned. Setting a lower result limit reduces your output, but does not reduce the credits charged for that run.

### Does pausing or deleting a results table stop the signal from running?

No. Signals operate independently of the tables they populate. Pausing a results table, deleting rows from it, or deleting the table itself does not stop the signal from running on its scheduled cadence or consuming credits.

For signals billed per record checked, the charge is based on how many records the signal checks. A signal checking 5,000 contacts consumes credits for all 5,000 checks, even if no matches are found that run.

To stop a signal from consuming credits, you must pause or disable it directly from the signal's column settings — not by pausing the table it populates:

1.  Click the signal column header.
2.  Click `Edit signal`.
3.  Disable or pause the signal, then save.

You can review all active signals and their individual credit spend in the `Signals` tab of the [credit usage dashboard](/docs/credit-usage) (`Settings` → `Usage`).

### Why does my signal keep writing results to a new table instead of my existing one?

Signals always write their matching events to a **new dedicated results table** — one row per event. Whether you start signal setup from the workbook's **Create** panel (select **Signals**, then the signal type) or from the global **Signals** sidebar, the existing table you select is used as the **input source** that supplies the companies or contacts to monitor; it is not the destination for the events. Clay creates a fresh output table to capture matching events.

Signals always add **new rows** for each matching event — one row per event, not a new column on existing rows. If your goal is to see signal data (such as a recent funding round) alongside your existing contacts, see the next FAQ.

### My table has contacts (people). How do I bring company-level signal data into it?

Signals track events at the **company level** — each fundraising round, new hire, or news item becomes a new row in the signal's results table. To surface that data inside a contacts table, use **company domain** as a shared key:

1.  Let the signal run in its own results table. Make sure the results table includes the company domain for each event (this is included by default for most signals).
2.  In your contacts table, click **Add enrichment** and search for **Lookup Single Row in Other Table**.
3.  Set the matching column to **company domain** — Clay will find the corresponding row in the signal results table for each contact's company.
4.  Map the signal columns you want to surface (e.g., event type, funding amount, news headline) as output fields.

This lets you see the latest signal event for each company directly in your contacts table without mixing signal event rows into your contacts.

### How do I use a CRM record ID from my company table's Create Record action in my contact table?

When a signal workflow creates company records in your CRM from the company table (using a Create Record action), the returned CRM record ID — such as a HubSpot Company ID or Salesforce Account ID — is not automatically available as a standalone column that other tables can read. To pass that ID into a contact table's Create Record action, follow these three steps:

1. **In the company table**, open any populated Create Record cell and hover over the CRM record ID field in the output. Click **Add to column** to extract it as its own standalone column.
2. **In the contact table**, re-run the company lookup (Lookup Single Row in Other Table) so it reads the updated company table row, which now includes the new standalone CRM record ID column.
3. **In the contact table's Create Record action**, map the CRM record ID — now available through the company lookup output — to the appropriate company or account field (for example, the associated company ID or account ID in your CRM).

The CRM record ID returned by Create Record lives inside the action column's output object. Extracting it as its own column (step 1) makes it visible to other tables that look up rows from the company table, which is how the contact table can reference it.

### Why did my brand mentions signal stop working?

The social network brand mentions signal — along with related social listening actions — was discontinued in early March 2026. Clay's data partner for these actions updated their terms of use, and to remain aligned with their guidelines, Clay discontinued this feature.

If you had a brand mentions signal set up before the deprecation, it will show an error when run and cannot be re-enabled.

**Alternatives for monitoring brand mentions:**

-   **Monitor Professional Posts signal** — To find professional posts that mention your company (rather than posts that merely contain your company name as a keyword), use the **Monitor Professional Posts** signal. Set the **Companies filter** to **Mentions companies** and provide your company domain or professional profile URL as the identifier. Up to 5 domains or URLs are supported.
-   **Claygent** — Use Clay's AI web scraper to monitor brand mentions from publicly available sources on the web.
-   **Google News alerts** — Integrate through Clay to track brand mentions across news and web content.
-   **Third-party social listening tools** — Many social listening platforms can connect to Clay through API integrations, letting you route mention data into your Clay tables.

### Can I use the Monitor Professional Posts signal to discover net-new contacts not already in my CRM?

Yes. Unlike job change, new hire, promotion, and news signals — which check people or companies **already in your data source** — the **Monitor Professional Posts** signal discovers posts by content criteria, not by iterating over a known contact list. Every matching post can surface a contact or company you have never tracked before.

You configure the signal around content, not a contact list:

-   **Keywords** — posts containing a specific word or hashtag (e.g., `AI` or `#outbound`). One keyword per signal; create separate signals to track multiple topics.
-   **Company mentions** — posts that mention a specific company. Set the Companies filter to **Mentions companies** and provide the company domain or profile URL.
-   **Company employees' posts** — posts written by people who currently work at specific companies. Set the Companies filter to **Posted by companies' employees** and provide up to 5 company domains or profile URLs.
-   **Individual people** — posts written by or mentioning up to 5 specific profile URLs.

When the signal runs, it writes matching posts as new rows in your table — including the post URL, text, author name, author profile URL, and publication date.

**Finding people who engaged with those posts:** Once posts are in your table, add these enrichments on the post URL column:

-   **Get reactions on a professional post** — returns people who reacted to the post
-   **Get comments on a professional post** — returns people who commented on the post

A common net-new discovery workflow:

1.  **Monitor Professional Posts** — find posts mentioning your company, a competitor, or a relevant keyword
2.  **Get reactions / Get comments** — identify people actively engaging with that content
3.  **Enrich person** — look up each person's role, company, and contact information
4.  **Use AI** — score ICP fit and relevance of the post
5.  **Lookup in CRM** — check whether the person already exists in Salesforce or HubSpot
6.  **Route** — send qualified net-new contacts to the appropriate rep or outreach sequence

**Limitation:** The signal monitors only **public** LinkedIn activity — posts, reactions, and comments. The time frame filter covers the last 24 hours or the last week; there is no custom date range option. Profile views, private messages, and Sales Navigator notifications are not accessible.

### How do I configure the Monitor Professional Posts signal?

The **Monitor Professional Posts** signal discovers professional posts matching your criteria and adds new results to your table on a recurring schedule. It is a custom signal available in the workbook's **Create** panel under **Signals**.

**Signal inputs:**

-   **Companies filter (optional):** Choose how posts relate to the companies you provide:
    -   **Mentions companies** — Posts that mention those companies by name or tag. Use this to track when people mention a brand.
    -   **Posted by companies** — Posts published from those companies' official pages.
    -   **Posted by companies' employees** — Posts written by people who currently work at those companies. Use this option to find posts from employees of specific organizations.
-   **Company domains or profile URLs:** When a Companies filter is selected, provide the domains (e.g., `acme.com`) or professional profile URLs for the companies you want to monitor. Up to 5 identifiers are supported per run.
-   **People filter (optional):** Limit results to posts mentioning specific individuals ("Mentions individuals") or written by them ("Posted by individuals"). Up to 5 person profile URLs are supported.
-   **Keyword (optional):** Enter a **single** keyword or hashtag to filter by post content (e.g., `AI` or `#machinelearning`). Only one keyword is supported per signal — phrases like "AI security" and comma-separated lists are not valid. To track multiple topics, create a separate signal for each keyword.
-   **Time frame:** Last 24 hours or last week (default).
-   **Sort by:** Most recent (default) or Top match.

**If the Monitor Professional Posts signal is returning 0 results:**

-   **Check your keyword.** The keyword field accepts only a single word or hashtag. A multi-word phrase such as "agentic AI security" is not valid — use a single term like `AI` or `security` instead.
-   **Confirm your identifiers.** At least one Companies or People filter must be configured with valid domains or profile URLs if you have selected a filter type.
-   **Check the Companies filter option.** If you want posts *written by* employees at specific companies (not posts that merely *mention* those companies), set the Companies filter to **Posted by companies' employees**, not **Mentions companies**.

### Why does my "Get interactions with professional posts" Signal fail with "Invalid input"?

The **Get interactions with professional posts** source only accepts original post URLs from the professional network — specifically those containing `-activity-` or `ugcPost` in the URL path. Share URLs — those containing `urn:li:share:` or `-share-` in the URL — are not valid and cause the "Invalid input" error. The LinkedIn API commonly returns the `urn:li:share:` format for ad posts and feed posts.

**How to identify the URL type:**

-   **Valid (activity):** the path contains `-activity-` before the post ID, e.g. `…/posts/author-slug-activity-7212099008951975937-xxxx`
-   **Valid (ugcPost):** the path contains `ugcPost`, e.g. `…/feed/update/urn:li:ugcPost:7264751670859911168`
-   **Invalid (share):** the URL contains `urn:li:share:` or `-share-` in the path, e.g. `…/feed/update/urn:li:share:7303872322979983361/` or `…/posts/author-slug-share-7468708383462797312-LxbK`

To get a valid URL manually: open the post on the professional network, click **•••** (three dots) at the top right of the post, and select **Copy link to post**. If the post is a reshare of someone else's content, open the original underlying post first and copy its link from there.

If post URLs are flowing in from another Clay source — such as **Find professional posts** or **Get a person's professional posts and shares** — or from an external system (such as a LinkedIn Ads integration or a workflow tool that pulls post references from the LinkedIn API), some rows may contain `urn:li:share:` or other share-type URLs. To convert those automatically, add an **Enrich professional post** enrichment column and map your post URL column to it. The enrichment's **Post URL** output contains an activity-type URL that you can then pass to **Get interactions with professional posts**.

For a step-by-step guide on converting share URLs at scale — including a formula to flag only the rows that need conversion and a conditional run to limit credit spend — see [Troubleshoot share URLs in professional post integrations](professional-post-share-url-troubleshooting.md).

### Why did my job description keyword search return unexpected results?

Job description keywords use phrase matching — your search term must appear as a contiguous sequence of words in the job description. Hyphens in your search terms are treated as word separators, so "K-12" and "K 12" produce the same search (both look for the phrase "k 12" in the description). If you want to search for a compound term as a single unbroken token, enter it without separators (for example, use "k12" instead of "K-12").

For filtering that keywords alone cannot capture, run **Find Active Job Openings** first and then add a **Use AI** column to verify which results match your actual criteria.
