---
title: Find People in Clay
description: Discover relevant contacts and professional posts using Clay's Find People and Find professional posts sources, then enrich results with work email, mobile phone, and a person's professional posts and shares. Also covers how to import contacts from a LinkedIn Sales Navigator people search using Find people from external search.
last_synced: 2026-04-26T01:39:58.803Z
---

# Find People in Clay

Discover relevant contacts matching your criteria within Clay's database.

The `Find People` source helps you search for people using criteria like job title, company, location, and experience.

This tool is ideal for building targeted sales prospect lists, identifying potential hires, and conducting market research.

To import contacts from a LinkedIn Sales Navigator people search into Clay, use the **Find people from external search** source — see [Importing from a Sales Navigator search URL](#importing-from-a-sales-navigator-search-url) below.

**Note:** You can get up to 500 results per cell by reducing the data you're requesting. Click the column name and select **Edit column → Reduce Data for More Results**.

## Where to start

Open **Find leads** in the left sidebar or on your home page and choose **People**. In a workbook, use **+ Add → Find people**. In a Workflow, add a **Find people** node.

Use **Find with filters** when available, or describe the people you want in the search assistant and review its suggested search. Clay's built-in search is separate from the deprecated **Find AI** integration. **People** and **Companies** under Audiences show records already in your workspace; filtering those records does not discover new prospects.

For advanced query syntax, open the [query editor](finding-companies-and-people-in-clay.md#find-with-filters-and-the-query-editor) if upgraded search is available in your workspace.

## **Creating a table with Find People**

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Find People`.

**Note:** The search wizard shows a preview of up to 50 results so you can check your criteria before importing. When you click **Import**, all matching results — up to the **Limit results** value you configure — are added to the table.

## Adding more profiles to an existing people table

To add more profiles from the same search to an existing people table without creating a new table:

1.  In your people table, click **+ Add** at the bottom and select **Find more people**.
2.  Choose the existing search whose results you want to expand.
3.  Enter the number of additional profiles to import in the **Number of profiles to add** field. The modal shows how many profiles have already been imported from that search and how many are still available.
4.  Click **Add people**.

**Note:** Each Find People source has a cumulative profile limit that varies by billing plan. The modal displays your plan's maximum and the number of profiles still available in the selected search. See [your source has exceeded your plan's limit](finding-companies-and-people-in-clay.md#your-source-has-exceeded-your-plans-limit-error-on-find-companies-or-find-people) for troubleshooting.

## `Source` **Find People**

**Inputs:**

-   **Company attributes:** Filter by company size, industry (include or exclude), and description keywords to narrow your search.
-   **Job title:** Filter by organizational level, function, or specific titles (e.g., CEO, VP). Results include synonyms, similar titles, and translated titles. For example, searching "Software Developer" returns results like "Frontend Engineer" and "Ingénieur logiciel."
    -   **Job title must contain exact:** Each result must contain at least one of your search terms, ignoring capitalization and special characters. Synonyms and similar titles are excluded. For example, "Founder/CEO" matches "ceo", but "Frontend Engineer" does not match "Software Developer."
    -   **Job title must match exactly:** Each result must match at least one search term exactly, including capitalization. Special characters are not allowed. For example, neither "Founder/CEO" nor "ceo" will match "CEO."
    -   **Exact phrase matching:** Wrap multi-word terms in quotes to search for exact phrases. For example, "Google Cloud" finds profiles with that specific expertise. Note: Special characters (#, +, !) and stopwords ('a', 'an', 'of', 'the') are removed.
-   **Experience:** Filter by current role duration, number of positions held, and keywords in experience descriptions. The Experience section contains three sub-filters in the standard search UI, with a fourth available in Upgraded search (see note below):
    -   **Months in current role:** Set a minimum and/or maximum number of months a person has been in their current position.
    -   **Number of experiences:** Set a minimum and/or maximum count of separate job entries listed on a person's profile. **This counts individual roles, not total years of career experience.** For example, setting Max = 2 returns people with two or fewer job entries, which is a useful proxy for early-career candidates. To approximate total career experience without a direct filter, combine this with a cap on **Months in current role**, or import results and use a **Use AI** column to analyze each person's full work history.
    -   **Experience description keywords:** Return only people whose experience descriptions include specific keywords (e.g., "construction", "machine learning").
    -   **Years of experience** *(Upgraded search — currently in beta):* Set a minimum and/or maximum number of estimated full-time years of experience based on the person's profile. This filter is available only in Upgraded search (DSL) mode — contact support to enable Upgraded search for your workspace. Once enabled, click the **gear icon** (⚙ **Search settings**) at the top of the search criteria panel and toggle **Upgraded search** on to access this filter.
-   **Location:** Include or exclude specific regions, countries, or cities. Distance-based filtering (for example, "within 35 miles of a location") is not available — location filters accept named regions, countries, and cities only.
-   **Profile:** Filter by names, connection count, or follower count ranges.
    -   **Bio keywords:** Return only people whose profile mentions at least one of your keywords (searches across headline, bio, experience descriptions, and languages). Multiple keywords use OR logic — entering `Python, CPA` returns profiles mentioning either term, not only profiles that mention both.
-   **Certifications:** Search for specific certifications (e.g., AWS, Google Cloud).
-   **Languages:** Filter by specific languages spoken.
-   **Education:** Search for specific school names.
-   **Companies:** Find people at specific companies using an existing Clay table, a Company Audience, or a custom list. By default, this matches people who **currently** work at those companies.
    -   **Locked after creation:** The filter type (Clay table vs. custom list), which table, view, and identifier column are linked, and — when using a custom list — the specific company identifiers entered cannot be changed once the source exists. This is what the "Can only be changed during source creation" tooltip means. If you need to target a different set of companies (for example, to correct a mistyped domain), create a new Find People source with the corrected identifiers. The linked Clay table's row contents are not frozen, however: adding or removing rows from the linked table is reflected each time the source runs. When re-run after new companies are added, the source searches across all companies currently in the table, not just the newly added ones.
    -   **Run settings:** The source runs **Manually** by default — adding new companies to the linked table does not automatically trigger a new run. To automatically pick up new companies on a recurring basis, click the source column header in your people table, expand **Run settings**, and switch from **Manually** to **On a schedule**. Choose a frequency (Daily is most common) and click **Save schedule**. You can also click **Run now** at any time for an immediate on-demand run.
    -   **Company identifier type:** The identifier in your linked table or custom list determines how companies are resolved. **Domains** (e.g., `acme.com`) match at the root-domain level — useful for broader coverage, but may return people from a parent company or other entities that share that domain. **Company profile URLs** from the professional network match the exact company page, limiting results to that specific entity. Company profile URLs return fewer but more precise results; domains return more but may include unintended companies.
    -   **Using a Company Audience:** When you select a Company Audience as the companies source, no **Company identifier type** selector appears — this is expected. Each company record in the Audience already contains a company profile URL and domain, so Clay automatically extracts those identifiers at search time and resolves them to internal company IDs (via entity resolution) — there is nothing for you to choose. Find People then matches people against those resolved IDs. For the most accurate matching, make sure your company records in the Audience have a company profile URL populated: a profile URL maps directly to a single company, whereas a domain alone can also resolve to subsidiaries or other entities that share that domain.
-   **Exclude people:** Exclude up to 3 different sets of people from your search using Clay tables, CSVs, or manual lists. You can exclude up to 300,000 people total (100,000 per source). Exclusions match by **professional profile URL** — each row in your exclusion table must contain the person's profile URL from the professional network. Clay extracts the profile slug from the URL, so common format variations like `www.` prefixes, trailing slashes, and query parameters are automatically normalized. Email addresses, company names, domains, company page URLs, and job titles in your exclusion table will **not** suppress those people from the results.

    **To exclude all people at a specific company**, use a post-import lookup instead: after importing your Find People results, add a **Lookup single row in other table** action that matches each person's company domain against your company blocklist. Set a run condition on downstream enrichments (for example, `{{Company Blocklist Lookup}} is not empty` → skip) to suppress anyone whose employer appears on your list. See [Excluding records during enrichment](finding-companies-and-people-in-clay.md#excluding-records-during-enrichment) for the full pattern.
-   **Past experiences:** Enable the **Include past experiences** toggle to extend your company, job title, and experience description keyword filters to also match against a person's past roles — not just their current one.
    -   **Incompatible filters:** This toggle cannot be combined with **Limit per company** or any **Company attributes** filter (company size, company industries, or company description keywords). Selecting them together returns an error.
    -   **May return fewer results when enabled:** Because exclude keywords apply to a person's entire work history when this toggle is on, the result count can decrease rather than increase. For example, if "Manager" is an excluded title, anyone who has ever held a role containing that word is filtered out — not just people whose current role matches.
-   **Limit results:** Set a maximum number of results per search (up to 50,000 records).
    -   **Free plan note:** The free plan limits each table to 200 rows. Once the table reaches capacity, subsequent Find People runs will not add more contacts — new rows are silently rejected until existing rows are deleted. Keep this in mind when configuring **Limit results**, and delete rows to free space before re-running if your search stops adding contacts.
    -   **Limit results in a Workflow search step:** In a Workflow, a **Find people** step (a search node that isn't the workflow's trigger) caps **Limit results** at the lower of your plan's search limit and 10,000 results. The step editor won't let you set a higher limit. A search step saved with a limit above your plan's search limit keeps running but returns no more than your plan's limit.
-   **Limit per company:** Set the maximum number of people to return per company (up to 100). Note: the preview count shown before running the search reflects the total match universe across all companies and does not account for this limit — the actual number of imported rows will be lower.

**Note:** If a Find People search with **Limit per company** configured imports fewer rows than you expect from a large company list, re-running the source triggers a full import. Re-open the source configuration (click the source and select **Edit**), make any minor change, and re-run — or create a new table with the same search settings. Either approach returns all matching results.

**Note:** If you delete rows that were previously imported by a Find People source and then re-run the source, those contacts will not be re-imported. The source tracks all previously returned results in an internal exclusion list; re-runs skip anyone already seen, regardless of whether their row was later deleted from the table. To retrieve the same contacts, create a new table with the same search settings — this starts with a fresh exclusion list.

**Note:** Deleting rows from a Find People table — including rows removed automatically by auto-delete — does not reset the per-company limit counter. If a company has already reached its **Limit per company** cap, the source will not import additional contacts from that company on future runs, even after those rows are deleted. The source tracks how many contacts have been processed per company independently of what rows currently exist in the table. To get additional contacts from companies that have already hit their limit, create a new table with the same search settings.

**Outputs:**

Each result includes a **Structured Location** object in the cell details with geocoded, normalized fields — so you don't need additional AI columns to parse or reformat location data. These fields work with informal location names like "Greater Chicago Area."

-   **City**
-   **State**
-   **Region**
-   **Country**
-   **Country Iso**

## Enriching your results

**Note on data freshness:** Find People results come from a periodically refreshed index — not a live LinkedIn lookup at search time. A person's job title or company in the results may not reflect their most recent LinkedIn update. To get current employment data, run **Enrich Person** after importing — this fetches the live profile and returns the most up-to-date job title and company information.

After importing Find People results, use Clay's enrichments to add contact information such as work email and mobile phone numbers.

**Work email:** In your table, click `Add enrichment` and select `Work Email`. This pre-built waterfall searches multiple email providers in sequence. For full setup details, including how credits are charged across providers, see [Work Email waterfall](work-email-waterfall.md).

**Mobile phone:** To find mobile phone numbers, click `Add enrichment`, search for `Phone number`, and select the waterfall option under **Waterfalls**. The phone number waterfall cascades through multiple providers in sequence — providers that return no result are skipped at no credit cost, so you only pay when a provider finds a number. For provider recommendations by region, see [[Data test] Mobile phone providers by region](data-test-methodology-mobile-phone-region.md).

## FAQs

### Does importing from Find People cost credits?

**No.** Importing people from Clay's database using the Find People source consumes no Data Credits. The same applies to the Find Companies and Find Jobs sources — pulling records from Clay's dataset is free.

Any enrichments you add afterward (work email, phone number, profile enrichment) consume their own Data Credits as usual. Each Find People source also has a cumulative profile limit that varies by billing plan — see [your source has exceeded your plan's limit](finding-companies-and-people-in-clay.md#your-source-has-exceeded-your-plans-limit-error-on-find-companies-or-find-people) for troubleshooting.

### Can I see the total number of people that match my search before importing?

**Yes.** The search wizard shows a result count directly in the interface — you can see how many people match your filters before clicking Import. The count also shows how many rows will be imported based on your **Limit results** setting. For very large searches, the count may display as a capped number with a "+" indicator; hover over it to load the full exact total.

### Why does my table have fewer rows than the preview count?

**The import may still be in progress.** Find People imports process asynchronously — rows are added in batches. If you check right after clicking Import, the row count will be lower than the final total. Wait a minute and refresh to see the complete count.

If the count still doesn't match after the import finishes, the **preview count** shown in the search wizard (for example, "~1,507 found") is an approximate figure — the `~` tilde prefix indicates the total is estimated, not an exact count. The actual import can return a slightly different total, and this is expected.

Also check your **Limit results** setting: the import won't exceed whatever limit you've configured.

**If you're re-running or editing an existing Find People source:** When you reopen a source that has already run, the preview reflects only *net new* records — people who match your filters and aren't already in your table. Contacts imported in previous runs are automatically excluded from the preview count, so the number shown can be much lower than the total matching universe. To see the full unfiltered count, create a new Find People search with the same filters. See [The preview count drops dramatically when editing an existing Find People source](finding-companies-and-people-in-clay.md#the-preview-count-drops-dramatically-when-editing-an-existing-find-people-source) for more detail.

### How do all and any work in upgraded Find People search?

Use **all** when every condition in the group must match (AND). Use **any** when one condition is enough (OR). For example, to find library directors, use **all** with a library-related job title and a director seniority filter. With **any**, a director from an unrelated field can qualify through seniority alone.

If the title filter still returns unrelated roles, use **contains** with a distinctive keyword such as `library`. If you know which organizations you want to search, add them under **Target companies**.

Filters inside a single experience group apply to the same role. For example, use one **current experience** group with **all** to require both the job title and the company industry on the same job. Separate experience groups can match different roles. If you need to exclude people with any current role containing a title, set an experience group to **no** current experiences and use a positive title condition such as `Job title contains "Project Manager"`.

To find people at a target company size while excluding people with past jobs at larger companies, add a separate **no past experiences** group for the larger sizes. Combine that group with the current-role group using **all**.

For more complex logic, see [the query editor](finding-companies-and-people-in-clay.md#find-with-filters-and-the-query-editor).

### Why does my Find People search return people from companies I didn't add to my list?

When you use domains (e.g., `acme.com`) as company identifiers, Clay maps each domain to internal company records at the root-domain level. This mapping can occasionally include people from a parent company, subsidiary, or other entity associated with that domain — resulting in contacts from companies you didn't explicitly target.

To limit results to a specific company only, use **company profile URLs from the professional network** instead of domains as your identifier. Profile URLs map directly to a single company page, so only people from that exact company appear in your results. See [Use profile URLs, not domains, as company identifiers](finding-companies-and-people-in-clay.md) for the full guidance and valid URL formats.

### What does the valid row count under Target companies mean?

If you see **100 valid rows (out of 469)** under a company table, Clay resolved 100 unique companies from 469 rows with a value in the selected column. Several rows can resolve to the same company. Empty cells and values Clay cannot resolve can also explain a lower count than you expected.

Expand the company table in **Target companies** to check the selected view and identifier column. Choose a column with one company domain or company profile URL per row. If the existing search is linked to the wrong column, create a new Find People search with the correct mapping. If a small business still does not resolve, you can try a provider such as Openmart’s **Find people at company (SMB)** using its domain. Review the credit estimate before running it.
### How do I exclude out-of-scope people, like famous executives, from a broad Find People search?

A broad Find People search — for example, founders and C-suite in the United States at companies with 51–1,000 employees — can return well-known executives you don't expect. This happens because Find People matches a person if **any one of their current experiences** meets your filters. A famous executive who also currently holds a founder role at a smaller company matches your search through that smaller company, even though they're best known for a role at a much larger one.

**Option 1 — Exclude people whose past experience was at much larger companies (Advanced Search, closed beta).** The experience group filters used below are part of the Advanced Search (Search DSL) mode, which is currently in closed beta. Contact support to request access to the closed beta.

1.  In your Find People search filters, find the experience group that holds your current-role criteria (for example, `≥ 1 current experience is all of: Company: Company size is 51–200 employees… and Seniority is Founder, Owner, C-suite`).
2.  Click the **⋮** menu on that experience group and select **Duplicate**. The copy is added as a second group, joined to your other filters with **and**.
3.  In the copied group, change the **≥** quantifier to **no**, and change **current** to **past**. The group header now reads `no past experiences are:`.
4.  Edit the copied group so it only checks company size: remove the other conditions (such as **Seniority**), and set **Company: Company size** to the sizes *larger* than your target range.

Your search now returns people who meet your current-role criteria **and** have no past experience at a company in the larger size ranges — which removes executives whose earlier careers were at much bigger companies.

**Option 2 — Exclude specific people by profile URL.** If only a handful of individuals are out of scope, add their professional profile URLs to the **Exclude people** setting in your search (available on Launch plan and above). See the **Exclude people** input in the Find People inputs list above for how exclusion matching works and its limits.

### Why does someone from my exclusion list still appear in my Find People results?

**Exclusion matching is based on professional profile URL only.** Clay extracts the profile slug — the identifier after `/in/` in the URL — from each row in your exclusion table. Common format variations like `www.` prefixes, trailing slashes, and query parameters are normalized automatically, so two different URL formats that resolve to the same profile slug are treated as the same person. Email addresses in your exclusion table are not used for matching.

The most common cause of slip-throughs is a **profile slug change**: if a person updated their vanity URL on the professional network (for example, from `john-doe-12345abc` to `john-doe`) after you built the exclusion list, the old URL in your exclusion table no longer matches their current profile, and Clay will not exclude them.

**To troubleshoot:** Check whether the URL in your exclusion table matches the person's current profile URL on the professional network. Update the row with their current URL and re-run the source.

### Why isn't my Find People search finding certain people I know exist?

If your Find People search doesn't return people you expected (for example, leads from your CRM who fit your target persona), the search is usually working as configured: its filters are stricter than your example list. Find People returns only people who match **every** filter in the search at the same time, so failing a single filter is enough to leave a person out.

Compare each missing person against your Find People search settings and check these causes:

1.  **They're already in your table.** Find People doesn't add the same person twice. Re-runs and edited searches skip anyone the search has already imported, so search your results table for the person first.
2.  **They're on your Exclude people list.** Anyone in a table, CSV, or list under **Exclude people** is never returned. Exclude people is available on the Launch plan and above.
3.  **The Seniority filter is set to "is exactly".** The **Seniority** filter has two modes: **is exactly** (the default) returns only people whose seniority is one of the levels you selected, and **at or above** returns the selected level and every level above it. For example, if only C-suite, VP, Director, and Head are selected with **is exactly**, people with titles like "Underwriter" or "Product Manager" aren't returned. Add the levels you need, or switch to **at or above**.
4.  **A word in their title is on your excluded job titles list.** An excluded job title keyword removes every title that contains that word. For example, excluding "Assistant" also removes everyone titled "Assistant Vice President", and excluding "Regional" removes "Regional Director". If the same word is on both your included and excluded job title lists, the exclusion wins and those people are filtered out — remove the word from one of the two lists.
5.  **Their title doesn't match any of your included job titles.** For example, a "President" or "CFO" isn't returned if no matching title is in your job title list. Add the missing titles.
6.  **Their current professional profile title is different from your CRM.** Find People matches job title filters against the person's current role on their professional profile — not the title stored in your CRM or spreadsheet, and not past roles. To also match past roles, turn on **Include past experiences**.
7.  **Another filter excludes them.** **Location**, connection count (for example, a minimum number of connections), and your **Companies** list also apply. A person outside your selected locations, below your connection minimum, or at a company that isn't in your Companies list isn't returned.

To change the filters, follow the steps in [How do I adjust or refine my search criteria on an existing Find People table?](#how-do-i-adjust-or-refine-my-search-criteria-on-an-existing-find-people-table), then re-run the source. People the search already imported won't be added again. For job title phrasing tips, see the people search FAQs in [Guide: Finding companies and people in Clay](finding-companies-and-people-in-clay.md#faqs).

### Why does Find People show "Unknown field 'country_name' in experience expression"?

In upgraded search, **Experience country** filters where the role is based. To filter on the employer’s location inside an experience group, add a **Company location** group and put **Country** inside it. Putting that company field directly in the experience group can produce this error. A person-level **Country** filter outside the group applies to the person’s profile location.

### Why does my Find People table show job titles I excluded, like HR or Intern?

If you excluded job titles in your Find People search (for example, **Job title doesn't contain** Human Resources, Intern, HR) but the **Job Title** column in your table still shows those titles, check your **Target companies** setting.

Find People checks your job title, seniority, and excluded job title filters against each person's **current** role. Separately, **Target companies** controls which employment at your target companies counts:

-   **Currently work at:** the person's current job must be at one of your target companies.
-   **Previously worked at:** a past job at one of your target companies counts.
-   **Currently or previously worked at:** either a current or a past job at one of your target companies counts.

When people are imported, the **Job Title** column shows the person's role **at the target company they matched**, not necessarily the current role that passed your title filters. With **Previously worked at** or **Currently or previously worked at**, that matched role can be an old job. For example, someone whose current role passes your filters can show up with "Human Resources Generalist" as their Job Title if that was their earlier role at one of your target companies. Your exclusions are still working: they were checked against the person's current role.

**To fix it:**

1.  Edit your search and set **Target companies** to **Currently work at**, then re-run it. The Job Title column then shows each person's current role at your target companies.
2.  Make sure every title you want to exclude is on your excluded job titles list. A title that isn't on the list, such as "Consultant", isn't filtered out.
3.  To clean up rows already in your table, add a table filter on the Job Title column using **does not contain**, and join the conditions with **And**, not **Or**. See [Combine table filters with And or Or](table-columns-overview.md#combine-table-filters-with-and-or-or).

### Why can the Experiences preview show a different job title?

In upgraded Find People search, **Experiences** shows roles that match your experience conditions. If you put a title filter in one experience group and company size in another, two different roles can satisfy those groups. In the preview, hover over the count next to the displayed role to inspect the matching roles.

To require a match from the same role, [put both filters in one experience group set to all](#how-do-all-and-any-work-in-upgraded-find-people-search).

### How do I adjust or refine my search criteria on an existing Find People table?

Your search filters are saved on the source, not on the table rows. To update them after initial setup:

1. In your Find People table, click the **database icon** in the source column header (tooltip: "Edit source") — or click the column header dropdown and select **Edit source**. A panel opens showing a read-only summary of your current inputs.
2. Click **Edit inputs** in the panel. A wizard opens where you can update your criteria — job title, seniority, location, company filters, exclusions, and so on.
3. When you apply your changes, open the dropdown on the button and choose how the updated search should change your table:
    -   **Add new results to table** — "Bring new results into table without deleting what is already in the table." Only contacts that match your updated criteria and aren't already in the table are added. Contacts that were previously imported, and their enrichment data, stay as they are and are not re-evaluated against the new criteria.
    -   **Replace existing results in table** — "Delete all results that are already in the table and import only the ones matching the latest search filters." Clay asks you to confirm in a **Replace existing rows?** dialog before deleting anything. Deleted rows can't be restored.

**Note:** If auto-run is on, choosing **Replace existing results in table** re-runs every enrichment in the table on every re-imported row and charges credits again — see [Why did changing my Find People filters use up my credits?](#why-did-changing-my-find-people-filters-use-up-my-credits) below. To keep your existing contacts and only enrich new ones, choose **Add new results to table**.

### Why did changing my Find People filters use up my credits?

If you edited the filters on an existing Find People (or Find Companies) source, re-ran it, and a large share of your credits was spent within seconds, two settings usually worked together:

1.  **The source was re-run with Replace existing results in table.** This option deletes every row the source previously added to the table and imports the results matching the latest filters as brand-new rows. Any enrichment results on the deleted rows are deleted with them.
2.  **Auto-run was on for the table's enrichment columns.** Clay treats each re-imported row as a new row, so every auto-run enrichment column (for example, a work email waterfall or an AI column) runs on all of them again. **Keep existing results** doesn't prevent this, because it only skips cells that already have a successful result, and the re-imported rows have none.

For example, if a Find People source re-imports 3,000 contacts with Replace existing results in table, and the table has an auto-run enrichment that costs 1 credit per row, the re-run spends 3,000 credits (1 credit × 3,000 rows), even if those same contacts were already enriched before.

Changing the filters on a Find People source doesn't cost credits by itself. Importing from Find People is free. To change filters on a Find People source without re-spending credits:

-   **Choose Add new results to table when you apply the change.** Contacts already in the table keep their enriched data, and only contacts that are new to the table get enriched.
-   **For an extra safety net, turn off auto-run on the enrichment column before re-running the source.** Click the column name → **Edit column** → turn off **Auto-run** under **Run settings** → **Save**. After the source finishes, filter the table to rows where that enrichment column is empty, then right-click the column header → **Run column** → **Run N rows**. The run menu shows how many rows will run before any credits are used. See [Auto-run](auto-run.md) for table-level and column-level controls.

### Why does Enrich person show "Missing input" on people I added manually to my Find People table?

If you add people to a Find People table by hand — typing or pasting their work email and professional profile URL into a new row — and then run **Enrich person** on that row, the cell can show **Missing input** even though the email and profile URL are visible in the row. The cell details message asks you to include either a professional profile URL, a professional network user ID, a Sales Navigator URL, or an email.

**Why it happens:** When Clay adds the Enrich person column to a table built from a Find People search (the auto-added enrichment column may have a different name), its **Professional URL** input is mapped to the Find People source column — the people search column your table was built from — not to your own profile URL or Work email columns. Rows you add manually didn't come from that search, so their source cell is blank. Enrich person then has no Professional URL and no Email to work with, and stops with Missing input. No credits are charged for a Missing input cell.

**To fix it, point Enrich person at your own profile URL and Work email columns:**

1.  Add a [Merge column](table-columns-overview.md#merge-columns): click **Add column** → **Merge columns**, then in the formula field type `/` and select your profile URL column first, followed by the people search (source) column's profile URL as the fallback. A Merge column returns the first non-empty value per row, so rows imported by the search and rows you added by hand both get a profile URL. Click **Save**.
2.  Open the **Enrich person** column settings and map the **Professional URL** input to the new Merge column.
3.  If some manually added rows have a work email but no profile URL, either paste the profile URL into those rows or map your **Work email** column to the **Email** input. Enrich person accepts either a Professional URL or an Email — at least one is required.
4.  Save the column, then click the column header → **Run column** → **Run [N] empty or out-of-date rows**. This option also includes cells that errored with Missing input, but skips cells that already have successful, up-to-date results — so you don't re-spend credits on rows that already worked.

For other Enrich person input errors, see [Getting "Invalid input: Invalid person identifier" from Enrich person](finding-companies-and-people-in-clay.md#getting-invalid-input-invalid-person-identifier-from-enrich-person).

### Can I pull an org chart of a company's IT department in Clay?

**Clay doesn't have a built-in org chart view, and Find People results don't include a "reports to" or manager field.** You can still pull everyone in a company's IT department with the Find People source and organize them by seniority:

1.  In a workbook, click `+ Add` at the bottom and search for `Find People`.
2.  Under **Companies**, add the company you want to map, as a custom list or from a Clay table. Company profile URLs from the professional network give the most precise match.
3.  Under **Job title**, open **Job functions** and select **Information Technology (IT) and Computer Science**.
4.  Optionally, use the **Seniority** filter to pick specific levels (for example `c-suite`, `vp`, `director`, `head`, `manager`), or set a minimum level to return that level and above.
5.  Set **Limit per company** (up to 100 people per company) or **Limit results**, check the preview, and click **Import**.

**Grouping the IT team into seniority tiers:** In Find People, **Seniority** is a search filter only. The imported rows include each person's job title but no seniority column. To organize the IT department by level, either run a separate Find People search for each seniority level, or add a **Use AI** column that classifies each person's job title into a tier (for example: Executive, Director, Manager, Individual contributor).

**Getting actual reporting lines:** To see who reports to whom, use the **Find company org chart** source from [The Org integration](theorg-integration.md). It returns every position The Org has for a company, with a Manager ID that links each person to their manager, and costs 25 credits per org chart (refunded if no org chart data is found). The Org doesn't return a department field, so to narrow the org chart to IT, add a **Use AI** column that classifies each person's title by function and filter on it. See [Surfacing the hierarchy and building an org chart](theorg-integration.md#surfacing-the-hierarchy-and-building-an-org-chart) for how to connect each person to their manager and turn the table into a visual chart.

### Can I get a contact's home address or direct mailing address in Clay?

**No. Clay does not return home, residential, or personal mailing addresses for individual contacts.** This is intentional. For privacy reasons, Clay removes street-level personal addresses from person enrichment results, even when the underlying provider has them.

Clay enrichments can return business addresses and work locations:

-   **Company address:** Company enrichments such as **Enrich company** can return a company's headquarters or office location, including city, state, postal code, and sometimes a street address.
-   **A contact's work location:** Some person enrichment providers return where a contact works, such as their city, state, country, or ZIP/postal code. A few providers also return the address of the office the contact works from. The output field names depend on the provider. Open a cell's details to see what that provider returned.

If you already use a compliant residential address data provider, you can call it from your table with the [HTTP API](http-api-integration-overview.md) enrichment.

### How do I change a workflow's Find people trigger from Manual to Scheduled?

A workflow trigger's type (**Manual**, **Scheduled**, or **On event**) is set when you create the trigger and can't be changed afterward. When you click an existing trigger in the workflow editor, the **Type** picker shows the trigger's current type and greys out the other types. This applies to draft and live workflows alike, and it isn't a plan or permission limit.

A Find people trigger set to **Manual** runs only when you start it. It won't keep adding people to your audience on its own, for example people at companies that newly enter the Companies segment your search targets. To run the same Find people search on a schedule, replace the Manual trigger with a new Scheduled trigger:

1.  Save the current search so you can reuse it. In the workflow editor, click the existing trigger, click the **⋮** menu on the Find people source card in the trigger sidebar, and select **Edit**. In the search panel, click the save icon in the **Setup** section header and select **Save**.
2.  Add a new Find people trigger to the workflow and choose **Scheduled** as its type while you create it. Pick a frequency (**Hourly**, **Daily**, **Weekly**, **Monthly**, **Quarterly**, or **Custom**) and set up the same search. Once you have saved searches, the save icon's dropdown in the **Setup** section includes **View saved searches**, where you can find the search you saved in step 1.
3.  Connect the new Scheduled trigger to the same next step as the old trigger (for example, **Write to Audiences**).
4.  Remove the old Manual trigger.
5.  Publish the workflow. A Scheduled trigger only starts running once the workflow is published and live.

Here's what happens to people the old Manual trigger already found:

-   **They stay in your audience.** Removing a Find people trigger deletes that trigger's search source and schedule. It doesn't remove any contacts already written to Audiences or to your People segment.
-   **The new trigger's first run may pull them again.** Each scheduled run of a Find people trigger adds only people that trigger hasn't already pulled. The new trigger has no record of what the old trigger found, so its first run can return people who are already in your segment. To avoid this, add your existing People segment under **Excluded people** in the new trigger's search. Clay re-checks the exclusion on every scheduled run. Audience exclusions match by professional profile URL or email only, so contacts without either can still be pulled again. See "Excluding people (or companies) from your search" under [Importing from people and companies search](audiences.md#importing-from-people-and-companies-search).

### How do I switch to Upgraded search (DSL mode)?

Find People supports two search modes:

- **Standard filters** (default) — form-based filters for job title, company, location, and experience.
- **Upgraded search** — a DSL query-based mode that unlocks additional capabilities, including a free-text query input and the **Years of experience** filter.

Upgraded search is currently in beta — contact support to enable it for your workspace.

If Upgraded search is enabled on your workspace, click the **gear icon** (⚙ **Search settings**) at the top of the search criteria panel to open the settings popover, then toggle **Upgraded search** on. To return to standard filters, click the gear icon again and toggle **Upgraded search** off. Your mode preference is saved and persists across page refreshes.

## Importing from a Sales Navigator search URL

If you have a saved Sales Navigator search and want to pull those results into Clay, use the **Find people from external search** source — not the standard Find People source described above.

Add this source from a workbook. If you’re in the **Find leads** view for Audiences, switch to a workbook to find it. The source sends the search to a data partner. It uses the URL and does not require you to connect your Sales Navigator account in Clay.

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `external search`.
3.  Select **Find people from external search**.
4.  Paste your Sales Navigator people search URL (e.g., `https://www.linkedin.com/sales/search/people/...`).
5.  Optionally set a **Max Count** (default and maximum is 2,500 — this is a Sales Navigator limit).
6.  Click **Import to new table**.

**Note:** This source requires a Sales Navigator **people search URL** (`https://www.linkedin.com/sales/search/people/...`), not a saved lead list URL (`linkedin.com/sales/lists/people`) or a saved search URL (those containing `savedSearchId`). If you have a saved Sales Navigator lead list, recreate the equivalent filters as a fresh people search on Sales Navigator and copy that URL instead. Each imported result costs 1 Clay credit.

**LinkedIn Sales Navigator company searches are not supported by this source.** Company search URLs (`https://www.linkedin.com/sales/search/company/...`) are rejected — there is no equivalent import source in Clay for Sales Navigator company lists. To bring a company list from Sales Navigator into Clay, export it from Sales Navigator as a CSV and [import the CSV into Clay](csv-import-overview.md) instead. You can then enrich the imported companies using Clay's company enrichment sources.

If the list was manually curated and cannot be recreated from search filters, export it from Sales Navigator as a CSV and [import it into Clay](csv-import-overview.md) instead.

If your Sales Navigator search matches more than 2,500 leads, the 2,500 cap is enforced by the professional network — there is no way to raise it within a single import. To bring in a larger set, split your search into smaller segments so each stays under the limit. Use any filter dimension to divide the results:

-   **By seniority level** — Run a separate import for each seniority tier (for example, Director+, Manager, Individual Contributor).
-   **By headcount** — Filter by company size to separate results from small, mid-size, and enterprise companies.
-   **By location** — Run separate searches for each country or region.

Collect the resulting Sales Navigator URLs and add them to your Clay table one at a time.

**To pick up new leads that appear in your search over time**, schedule the source to re-run periodically instead of — or in addition to — splitting:

1.  Click the **source column header** in your table → **Edit column → Run settings** → switch from **Manually** to **On a schedule** and choose **Daily** or **Weekly**.
2.  Enable **Auto-dedupe rows** in your table settings: open the table name dropdown → **Edit table settings**, turn on **Auto-dedupe rows**, and set the dedupe column to your **professional profile URL** column. This removes duplicates when the same lead is returned across multiple successive runs.

Each scheduled run fetches up to 2,500 results from the same search URL and adds any leads not already in your table. To also refresh existing leads' data on each run — for example, to keep job titles current — turn on **Update existing rows** in the source column's Run settings; this re-imports and re-enriches existing rows and uses additional credits.

## Finding LinkedIn posts by keyword or profile

To find LinkedIn posts matching your criteria, use the **Find professional posts** source — a separate source from Find People that returns posts rather than people profiles.

**To create a table with Find professional posts:**

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Find professional posts` and select it.

**Inputs:**

-   **Keyword (optional):** A single keyword or hashtag to search for in post content (e.g., `#cvpr2026` or `GTM`). Only one keyword is supported — comma-separated lists are not valid.
-   **Companies filter (optional):** Limit results to posts that mention companies, were posted by companies, or were posted by employees of specific companies.
-   **People filter (optional):** Limit results to posts that mention or were posted by specific individuals. Choose the relationship type from the dropdown:
    -   **Mentions individuals** — Returns posts that tag or mention the specified people.
    -   **Posted by individuals** — Returns posts authored by the specified people.

    When either option is selected, a **Person professional profile URLs** field appears. Enter the LinkedIn profile URLs of the people you want to filter by (e.g., `linkedin.com/in/johndoe`) as a manual list or from a Clay table column. **Only the first 5 profile URLs are used per run**, even if you provide more.
-   **Sort by:** `Most recent` (default) or `Top match`.
-   **Time frame:** `Last 24 hours` or `Last week` (default).
-   **Max number of results:** Default is 100; maximum is 1,000.

**Outputs:**

Each row includes the post URL, post text, author name, author LinkedIn URL, author title, reaction counts, comment count, and share count.

**To enrich post authors:** After importing results, add an **Enrich Person** column and map it to the author LinkedIn URL. This returns full contact data — work email, company, and more — for each post author.

**To get comments, reactions, or shares on a specific post:** Click `Add enrichment`, search for **Get comments on a professional post**, **Get reactions on a professional post**, or **Get shares on a professional post**, and map **Post URL** to the post URL column from your import.

> **Important:** These actions require the original post URL — a URL containing `-activity-` in the path (e.g., `https://www.linkedin.com/posts/clay-hq_...-activity-7212099008951975937-ezPv`). Share URLs containing `-share-` are not valid and return an error. To get the original URL for any post: open the post on LinkedIn, click **•••** (three dots) at the top right of the post, and select **Copy link to post**. If the post is a repost of someone else's content, open the original underlying post first and copy its link.

**Get reactions on a professional post returns up to 50 reactions per post:** The **Get reactions on a professional post** enrichment returns at most 50 reactions for each post. Use the optional **Max reactions** input to choose how many reactions to return — any number from 1 to 50 (default is 10). If a post has more than 50 reactions, reactions beyond the first 50 are not returned by this enrichment. To capture every reaction on a post with more than 50 reactions, use the **Get interactions with professional posts** source instead — see [Getting people who interacted with a post](#getting-people-who-interacted-with-a-post).

## Getting people who interacted with a post

To build a table of people who liked, commented on, or shared a specific post, use the **Get interactions with professional posts** source. Each interaction is included as a separate row, and you choose how duplicate interactions are handled via the required **duplicate interaction behavior** setting:

-   **One row per person globally** (`interactor`): a given person appears at most once across all results.
-   **One row per person per post** (`post-interactor`): a given person appears at most once per post, but can appear across multiple posts.
-   **Include all interactions** (`no-dedupe`): every interaction is returned as its own row, so the same person can appear in many rows.

**Get interactions with professional posts is not limited to 50 reactions:** Unlike the **Get reactions on a professional post** enrichment, which returns at most 50 reactions per post, the **Get interactions with professional posts** source pages through all interactions on each post — comments, reactions, and shares, depending on which interaction types you select. The source can return up to 50,000 rows, the Clay table row limit. Because each interaction becomes its own row rather than one row per post, getting a reaction count per post requires additional processing after import.

**To set up this source:**

1.  In a workbook, click `+ Add`.
2.  Search for `Get interactions with professional posts` and select it.
3.  Provide the post URL — either as a manual entry or by linking to a column in an existing Clay table.

**URL format requirement:** This source only accepts `activity` and `ugcPost` type post URLs. Share URLs — those containing `-share-` between the author slug and the post ID — are not valid and return an invalid-URL error. To identify the URL type: valid post URLs contain either `-activity-` or `ugcPost` in the path; share post URLs contain `-share-` and are not accepted.

To get the correct URL manually: open the post, click **•••** (three dots) at the top right of the post, and choose **Copy link to post**. If the post is a reshare, open the original underlying post first and copy its link from there.

If post URLs are flowing in from another Clay source — such as **Find professional posts** or **Get a person's professional posts and shares** — some rows may return share-type URLs for reshared content. To convert those share URLs to the required activity format automatically, add an **Enrich professional post** enrichment column and map your post URL column to it. The enrichment's **Post URL** output contains an activity-type URL that you can then pass to **Get interactions with professional posts**.

## Getting a person's posts and shares

**Get a person's professional posts and shares** is an enrichment you add to an existing table of people. It fetches that person's most recent professional activity — both original posts and reposts.

**Adding the enrichment:**

1.  In a table with a professional profile URL column, click **Add enrichment**.
2.  Search for `Get a person's professional posts and shares` and select it.
3.  Map **Professional URL** to your profile URL column.
4.  Click **Save**.

**Output structure:**

The enrichment returns a single `posts` array. Each item in that array can be an original post or a repost, distinguished by the `activity_type` field:

-   `activity_type: "post"` — an original post the person authored
-   `activity_type: "share"` — content the person shared from someone else

**Important:** There is no separate `shares` array. Both original posts and reposts are stored together in the same `posts` array.

**Getting the most recent activity date:**

Each post in the `posts` array includes a `created_at` timestamp for when it was published. To pull the date of a person's most recent post or share into a formula column:

```
{{Get a person's professional posts and shares}}?.posts?.[0]?.created_at
```

Posts are returned most-recent first, so `posts[0].created_at` gives the publication date of the person's latest post or share. Use this to quickly filter for recently active people — for example, in a conditional formula that checks whether `posts[0].created_at` falls within the last 30 days.

**Extracting post text:**

For original posts, the text is in `posts[N].text`. For reposts, `posts[N].text` is `null` when the person shared without adding their own comment — in that case, the text of the original content being shared is in `posts[N].shared_post.text`.

> **Note:** Use `shared_post` (snake_case) in formulas. The Cell details panel displays this field as "Shared Post," but formula references must use `shared_post`.

To pull text from all activity — both original posts and reposts — into a single column, add a formula column and paste:

```
{{Get a person's professional posts and shares}}?.posts?.map(p => p.text || p.shared_post?.text || "").filter(Boolean).join("\n")
```

This returns one entry per item, each on its own line, skipping items where no text is available.

**Exporting to CSV:**

CSV export does not include nested JSON from enrichment columns — only a short preview appears in the export. To get the full post text into a CSV:

1.  Add a formula column using the formula above to extract the text into a flat text field.
2.  Export via **Tools → Export → Download CSV**.

**Note:** Formula and text columns have an 8KB cell limit. If a person has many posts, the joined text may exceed this. In that case, create separate columns for individual posts by index — for example:

-   Post 1: `{{Get a person's professional posts and shares}}?.posts?.[0]?.text || {{Get a person's professional posts and shares}}?.posts?.[0]?.shared_post?.text`
-   Post 2: `{{Get a person's professional posts and shares}}?.posts?.[1]?.text || {{Get a person's professional posts and shares}}?.posts?.[1]?.shared_post?.text`

Repeat for as many posts as you need. Each column stays under the 8KB limit. See [Cell size limits](manage-cell-data.md#cell-size-limits) for more detail.

**If the enrichment returns no data or fewer posts than expected:**

This enrichment uses a third-party data provider authenticated with its own credentials — not your professional network session. As a result, the provider may not see all posts that are visible to you when browsing the platform while signed in, and some recent posts can be missed.

If a row returns empty or incomplete results, re-running the enrichment on that row may return more complete data on a subsequent attempt.

For more control over post retrieval, you can connect a tool like Phantombuster or Apify to Clay and run lookups using your own session cookie, which can improve coverage for profiles whose activity is not fully visible to unauthenticated providers.

## Checking whether a person was active in the last 30, 60, or 90 days

Clay doesn't have a single built-in "last active" field for a person's professional profile, but you can work out how recently each person in a people table was active from the dates on their posts, shares, and comments. This uses two enrichments that are available on all plans, plus two formula columns.

**Step 1: Add the activity enrichments**

1.  In a table with a professional profile URL column, click **Add enrichment**, search for `Get a person's professional posts and shares`, and select it. Map **Professional URL** to your profile URL column and click **Save**.
2.  Click **Add enrichment** again, search for `Get a person's professional post comments`, and select it. Map **Professional URL** to the same profile URL column and click **Save**.
3.  Run both columns on a few rows first to check the results and credit cost before running the whole table.

Each enrichment returns the person's most recent activity, with a `created_at` date on every item:

-   **Get a person's professional posts and shares** returns a `posts` array — original posts and reposts — with the date in `posts[N].created_at`. It returns 10 items by default and up to 25.
-   **Get a person's professional post comments** returns a `comments` array with the date in `comments[N].created_at`. It returns 10 items by default and up to 30.

**Step 2: Get the person's latest activity date**

Add a formula column named `Latest activity date` and paste the formula below. It collects every date from both enrichments and returns the most recent one:

```
({{Get a person's professional posts and shares}}?.posts || []).map(p => p.created_at).concat(({{Get a person's professional post comments}}?.comments || []).map(c => c.created_at)).filter(Boolean).sort().reverse()[0]
```

**Step 3: Flag activity within 30, 60, or 90 days**

Add a second formula column and paste the formula below. It compares the latest activity date with today's date using `moment()` and returns one label per person:

```
!{{Latest activity date}} ? "Unknown" : moment().diff(moment({{Latest activity date}}), 'days') <= 30 ? "Active in last 30 days" : moment().diff(moment({{Latest activity date}}), 'days') <= 60 ? "Active in last 60 days" : moment().diff(moment({{Latest activity date}}), 'days') <= 90 ? "Active in last 90 days" : "Not active in last 90 days"
```

For example, if today is November 6 and a person's latest comment is dated October 20, the difference is 17 days and the flag shows `Active in last 30 days`. A latest post dated August 1 is 97 days old and shows `Not active in last 90 days`.

The flag only updates when the formula column re-runs. To keep it current, re-run the activity enrichments and the formula columns periodically — see [How do I use today's date in a formula?](formula-generator.md#how-do-i-use-todays-date-in-a-formula) for how `moment()` evaluates.

**When no activity is returned:** If neither enrichment finds public activity for a person, the enrichment cell shows no data and you aren't charged credits for that row. The flag formula labels these people `Unknown`. Treat them as unknown rather than inactive — the person may still be active in ways the data provider can't see. See [If the enrichment returns no data or fewer posts than expected](#getting-a-persons-posts-and-shares).

**Reactions can't be used to date activity:** A **Get a person's professional post reactions** enrichment is also available, but it has no date for when the person reacted. Its only date, `post.created_at`, is when the reacted-to post was published, so a recent date doesn't mean the person reacted recently. Use posts, shares, and comments for 30, 60, or 90-day activity flags instead.
