---
title: Find Companies in Clay
description: Find companies that match your specific criteria within Clay's
  proprietary dataset.
last_synced: 2026-04-26T01:39:58.486Z
---

# Find Companies in Clay

Find companies that match your specific criteria within Clay's proprietary dataset.

The `Find Companies` source lets you build targeted lists of companies using filters like industry, size, location, and description keywords.

It's perfect for creating sales prospect lists, identifying competitors, and conducting market research.

**Looking for similarity-based discovery?** You can switch to **Find lookalikes** mode using the mode dropdown in the filter panel header. See [Clay Lookalikes](clay-lookalikes.md) for documentation on the lookalike source and enrichments.

## Where to start

Open **Find leads** in the left sidebar or on your home page and choose **Companies**. In a workbook, use **+ Add → Find companies**. In a Workflow, add a **Find companies** node.

Set your criteria in **Filters**. If you see **I’m looking for…**, you can describe what you want there. Select **Build with filters instead** if the filters are hidden and that option is shown. If the search screen has a **Chat** button in the top bar, it opens Sculptor, where you can also ask Clay to build filters from a description. Clay's built-in search is separate from the deprecated **Find AI** integration. **People** and **Companies** under Audiences show records already in your workspace; filtering those records does not discover new prospects.

For advanced query syntax, open the [query editor](finding-companies-and-people-in-clay.md#find-with-filters-and-the-query-editor).

## **Creating a table with Find Companies**

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Find Companies`.

## `Source` **Find Companies**

1.  Configure the source to your preferences:
    -   **Industries** to include and exclude — choose from a fixed list of 457 industry values; see [the FAQ below](#what-are-all-the-industries-in-the-industries-filter) for the full list
    -   **NAICS codes** — If this filter appears in your workspace, select codes from the [2022 NAICS taxonomy](https://www.census.gov/naics/) published by the U.S. Census Bureau.
    -   **Company size** — The self-reported size band on the company's profile (e.g., 11–50, 51–200). Select one or more bands from the dropdown.
    -   **Annual revenue ranges** — Filter by revenue brackets from $0–$500K up to $100B+.
    -   **Funding raised** — Filter by total funding raised across all known rounds, in pre-set ranges (for example, $1M–$5M, $5M–$10M). This reflects cumulative funding across all rounds, not the most recent round alone. To target companies that raised recently, use a signal (such as **Monitor for news & fundraising**) or enrich for the latest funding round with an integration like Crunchbase.
    -   **Company types** — Privately Held, Public Company, Partnership, Self Employed, Non Profit, Educational, Self Owned, or Government Agency. These values reflect how companies self-classify on their profiles.
    -   **Description keywords to include** and **Description keywords to exclude** — Filter companies by keywords that appear in their description.
        -   **Exact phrase matching:** Wrap multi-word terms in double quotes to match that exact phrase. For example, `"Google Cloud"` finds companies with that phrase in their description — not just companies that mention Google and cloud separately. Note: Special characters (#, +, !) and stopwords ('a', 'an', 'of', 'the') are stripped out even with quoted phrases.
    -   **Semantic company description** — Enter a free-text description to help rank results based on how closely they match your ideal company profile (e.g., "B2B fintech company selling to mid-market banks").
    -   **Location** — Use the dropdown in the Location group to choose which offices count. New groups default to **HQ**. Choose **Office** to match any office or **Non-HQ** to match a branch or satellite office. Narrow the location by **Country**, **City**, **State or province**, **Region** (EMEA, NAM, APAC, or LATAM), or **Postal code**.
    -   **Estimated employee count** — Filter by a numeric count of estimated employees (enter a minimum and/or maximum). This is a separate field from **Company size** — see the [FAQ below](#why-do-company-sizes-and-estimated-employee-count-return-different-results-for-the-same-range) for why the same numeric range can surface different companies.
    -   **AI filters** — Clay-generated attributes applied to company profiles:
        -   **Industries** and **Subindustries** (include or exclude) — see [the FAQ below](#what-are-the-available-ai-subindustry-filter-values) for the full list of AI Subindustry values
        -   **Revenue streams** — e.g., Subscriptions/Recurring, Professional Services, Transaction Fees, Advertising, Licensing/IP
        -   **Business types** — B2B, B2C, or Nonprofit
    -   **Technographics** — Filter by installed technology, powered by [BuyerCaddy](https://university.clay.com/docs/buyercaddy-integration). Costs **3 credits per matching company row** — cheaper in most cases than pulling a broad list and running a technographic enrichment afterward, since you pay only for companies that already match your tech criteria. Technographics data is also included when sending company rows to Audiences; the same 3-credit cost per matching row applies. The Audiences **Technographics** field is filled in only when the Find Companies search used at least one Technographics filter, and it holds the technologies that matched your filter — not the company's full tech stack. Companies sent to Audiences from a search without a Technographics filter have an empty Technographics field. See [Why does my Technographics filter return no results in my Companies audience?](#why-does-my-technographics-filter-return-no-results-in-my-companies-audience).
        -   **Vendors** — Matches companies using at least one product from the selected vendor. For example, searching for Salesforce here can match a company that uses a different Salesforce product from the one you want.
        -   **Products** — Matches the specific product you select, such as Salesforce Sales Cloud.
        -   **Categories** and **Subcategories** (labeled **Product categories** and **Product subcategories** in some search setups)
        There is no vendor-domain filter.
        Product and vendor names in the filter come from BuyerCaddy's catalog and may not match a company's public brand name exactly. To identify what a product name refers to, run the search and check the **Vendor** field in the cell details for any returned row — it shows the company behind the product.
    -   **Domain filters:**
        -   **Has domain** — Whether a company has a resolved domain.
        -   **Domain is live** — Whether the company's domain is currently active.
        -   **Domain redirects to another domain** — Whether the domain redirects elsewhere.
    -   **Exclude companies:** Exclude up to 3 different sets of companies from your search using Clay tables, CSVs, or manual lists. You can exclude up to 300,000 companies total (100,000 per source). Exclusions require a company domain or professional network company URL. Available on Launch plan and above.
    -   **Result limits** (also labeled **Limit results**) — Set how many companies to import. For a table import, check the limit shown in the search panel or see [search source limits](finding-companies-and-people-in-clay.md#your-source-has-exceeded-your-plans-limit-error-on-find-companies-or-find-people). If your workspace offers Audiences as a destination, check the separate limit shown for that destination.
2.  Review the preview as you adjust your filters. In the workbook source wizard, the preview shows up to 50 companies.
3.  Click **Continue** and choose **Save to new table**.

If the wizard offers enrichment options, review the Data Credit estimate before importing. Optional enrichments such as **Company Headcount Growth** can also be added after import. On a trial, **Enrich Company** may be preselected and required.

**Outputs:**

Each result includes one or more **Structured Location** entries in the cell details with geocoded, normalized fields — so you don't need additional AI columns to parse or reformat location data. These fields work with informal location names like "Greater Chicago Area." Use **Is Headquarters** to identify the company's primary location when multiple entries are returned.

-   **City**
-   **State**
-   **Region**
-   **Country Iso**
-   **Postal Code**
-   **Is Headquarters**

## FAQs

### When should I use Find Companies vs a custom table?

**Find Companies** is a Clay-native sourcing flow that discovers companies from Clay's proprietary dataset based on filters you set — industry, size, location, revenue, and more. When you import results, Clay creates a **Company table** (shown with a building icon in your workbook navigation). Use it when you want to prospect for net-new companies and don't have a list yet.

A **custom table** (shown with the table icon in your workbook) is a blank canvas for data you already have — for example, a list of companies from your CRM, a CSV export, or a manually curated set of records. Create one by clicking `+ Create new` and selecting `Blank table`, or by [importing a CSV](csv-import-overview.md).

**In short:** Choose **Find Companies** when you need to discover new companies from scratch; choose a **custom table** (or CSV import) when you're starting from a list you already own.

**Already have a company list and want to find contacts at those companies?** Once your companies are in a custom table — whether imported from a CSV, CRM export, or any other source — you can run a people search directly from it: click **Tools** → **Import** → **Find People at These Companies**, set your title, seniority, and location filters, and send results to an Audiences draft. See [Guide: Finding companies and people in Clay](finding-companies-and-people-in-clay.md#choose-your-starting-point) for the full workflow.

**Keeping related tables in the same workbook**

In Clay, a workbook is a container for related tables. It's common to keep linked tables together in one workbook — for example, a Find Companies table and the Find People table created from it — so the workflow is easy to navigate and share as a template. Create a new workbook when you're working on a distinct project or campaign (for example, separate workbooks for different clients or different outbound plays).

### Why do I see many company records when I search for a specific well-known company like Amazon or Google?

The description keyword filter searches company profile descriptions, not company names directly. Searching for "Amazon" as a keyword returns every company whose profile description mentions that name — partners, resellers, marketplace sellers, and other organizations that reference "Amazon" in their descriptions — not just Amazon itself. For large enterprise companies whose names appear widely across corporate profiles, keyword results can include many unrelated entries. This is expected behavior.

**To target one specific known company precisely:** Skip the search and import the company's professional network company URL directly. Create a blank table, add a row with the company's professional network URL, and run an **Enrich Company** column. Professional network company URLs resolve to a single company profile and bypass description-keyword matching entirely.

**To narrow a Find Companies search:** Layer these filters alongside your keywords to cut through the noise:

-   **Company type** — select `Public Company` for large publicly traded companies; this removes most storefronts and low-quality records.
-   **Estimated employee count** — set a minimum matching the target company's scale (for example, 10,000+).
-   **Headquarters location** — filter by the city or country where the company's primary office is located.
-   **Industries to exclude** — remove categories generating noise (for example, exclude `Retail` for an enterprise tech company).

Find Companies results include each company's professional network URL — once you spot the right record in the preview, copy that URL to use in the import approach above or for downstream enrichments.

### Can I filter by job title or role in company search?

No — `Find Companies` only filters by company-level attributes (industry, size, location, revenue, etc.). There is no job title filter in company search. Job title is a person-level attribute available only in People search.

**To find people with specific roles (e.g., CEO, Founder, Owner) at companies in your list, you have two options:**

-   **From your company table** — Click **Tools** → **Find People at These Companies**. Under **Job title keywords**, enter your target titles comma-separated (e.g., `CEO, Founder, Owner, Co-founder`). This returns only those roles at the companies already in your table.
-   **Start a fresh People search** — Click `+ Add` at the bottom of your workbook, search for `Find People`, and use the **Job title** filter alongside company attributes (industry, size, location).

For more detail on both workflows, see [Guide: Finding companies and people in Clay](finding-companies-and-people-in-clay.md).

### Can I filter companies by the year they were founded?

Founded year is not available as a filter when building a `Find Companies` search — you can't narrow results by founding date before importing.

However, `Find Companies` automatically includes a **Founded** column in your table showing the founding year for each company. Once you've imported your results, you can filter or sort that column to focus on companies founded within a specific range — for example, filtering to companies founded after 2020 to target early-stage startups.

### Which location field gives the most accurate headquarters address?

Clay returns location data at two levels of detail — choose based on what you need:

**For city/state/country-level headquarters identification (most reliable):**
Use **Structured Locations** in the cell details. A company can have several entries, one for each known office. Look for **Is Headquarters** set to `true` to identify the headquarters. These fields give you a normalized city, state, and country. If you searched with **Office**, a company can match through a branch while its primary location is in a different country.

The imported **Country** column is based on the company’s primary location. To narrow an existing table by primary location, filter **Country** to the countries you want.

**For a raw street-level address:**
Each company record also includes a **Locations** section in the cell details with a raw **Address** string per office (for example, "Brooklyn, NY 11222, US") and an **Is Primary** flag. When **Is Primary** is `true`, that entry is the designated primary office — the closest native field to a full street address. Two caveats:
-   **Is Primary does not always equal HQ** — in some records, the primary flag doesn't perfectly map to the headquarters location.
-   The address is an unparsed string; if you need city, zip, or country as separate values, you'll need a formula or AI column to extract them.

**For confirmed street-level HQ address (highest accuracy):**
None of Clay's native location fields return a verified street-level headquarters address on their own. For that level of precision, run a Claygent or AI research column that looks up the company's HQ from public sources. To reduce research cost, use **Structured Location where Is Headquarters = true** as a seed — it narrows the research to the right city and country without requiring a full web search from scratch.

### What if the industry I'm looking for isn't in the dropdown?

The **Industries** filter only accepts values from a fixed list of 457 industries (see [What are all the industries in the Industries filter?](#what-are-all-the-industries-in-the-industries-filter)), so niche subcategories may not have their own entry. If you can't find your specific industry, select the closest available broader category and use the **Description keywords to include** field to narrow results to companies that operate in your specific niche.

For example, if you're targeting a specialized type of event company that doesn't have its own industry entry, select **Events Services** as the industry and enter keywords describing your target company type in **Description keywords to include**. The combination returns companies that fall under the broader industry AND mention those terms in their profile description.

For more guidance on balancing industry and keyword filters, see [Guide: Finding companies and people in Clay](finding-companies-and-people-in-clay.md).

### Does importing from Find Companies cost credits?

**No, unless you use technographics filters or select enrichments during import.** Importing companies using standard filters — industry, size, location, revenue, company type, AI filters — consumes no Actions and no Data Credits.

If you enable **technographics filters**, each company row that matches your criteria costs **3 Data Credits**.

Any enrichments you select during the import wizard, or add to the table afterward (e.g., finding emails, enriching headcount), consume their own Actions and Data Credits as usual — only pulling company records from Clay's dataset is free.

### Why does my Technographics filter return no results in my Companies audience?

In a Companies audience, **Technographics** is a text field (T icon) stored on each company record. The Technographics segment filter in Audiences uses the standard text operators — such as **`contains`** or **`contains any of`** — and matches against whatever value is saved in that field. It does not search Clay's technographics catalog, and it has no vendor, product, category, or vendor-domain mode.

A "Technographics contains Trimble" audience filter returns no results when the companies in your audience have an empty Technographics field. The Technographics field is filled in only when companies are sent to Audiences from a Find Companies search that used at least one Technographics filter (**Vendors**, **Products**, **Categories**, or **Subcategories**). In that case, the field holds the technologies that matched your search filter, not the company's full tech stack. Companies sent to Audiences from a Find Companies search that used only other filters — for example industry, size, and location — have no technographics data in Audiences.

To find companies that use a specific technology, use one of these options:

-   **Run a new Find Companies search with a Technographics filter.** Reuse your industry, location, and size filters, add the **Vendors** or **Products** filter (for example, search for Trimble in **Vendors** or **Products**), and send the results to Audiences. The Technographics filter costs 3 credits per matching company row.
-   **Fill in the Technographics field on companies already in your audience.** Bring the companies into a Clay table, run a technographics enrichment, and use `Upsert Audiences Record` to write the result to the **Technographics** field on the matching Audience records. Enrichments use credits, so test on a small batch first. See [Audiences](audiences.md#sending-data-from-clay-table).

You can't use a Companies audience segment to limit which companies a Find Companies search returns. In Find Companies, audience segments can be used only to exclude companies from the results.

### How do I target specific companies by domain or company page URL?

If your search shows **Company identifiers**, choose one identifier type and add the domains or company page URLs. If you already know the exact company, use its company page URL. A description keyword such as `Amazon` can also match a company that mentions it in its profile. If the preview shows an estimated total, see [why the total can differ from the import](#why-does-my-table-show-fewer-rows-than-the-preview-count).

### Why does my table show fewer rows than the preview count?

**The import may still be in progress.** After you choose **Save to new table**, rows are added in batches. Check the row count again after the import finishes.

If the count still doesn't match after the import finishes, the **preview count** (e.g., "Showing 50 of ~39,869 results") is an approximate figure — the `~` tilde prefix in the UI indicates the total is estimated using a fast approximate count, not an exact query. The actual import can return a slightly different total, and this is normal.

Also check **Result limits**. The import stops at the number you entered or the limit for your destination, whichever is lower.

### My search preview shows more results than I can import — how do I import all of them?

If your matches exceed your table import limit, split the search into smaller segments. You can also check the separate limit for Audiences if that destination is available.

To capture the full universe, split your search into smaller segments so each import stays under the cap. Use any filter dimension to divide the space:

-   **By location** — Run separate searches for each region, country, or group of states.
-   **By industry** — Run one search per industry category or group of categories.
-   **By company size** — Split across size bands (for example, 1–50 employees, 51–200 employees, and so on).

Each segmented search imports into its own table.

### What does the Estimated employee count filter measure?

The **Estimated employee count** filter reflects the number of professional profiles associated with a company. Because this can include profiles from people who are no longer current employees — as well as anyone who has listed the company in their profile — the count may run higher than the company's actual active headcount.

Use it as a directional signal for company size rather than a precise figure. For a second data point, compare with **Company size** (the self-reported size band the company has set on its own profile), which measures something different — see [Why do Company sizes and Estimated employee count return different results for the same range?](#why-do-company-sizes-and-estimated-employee-count-return-different-results-for-the-same-range).

### Why do Company sizes and Estimated employee count return different results for the same range?

These two filters measure different things:

-   **Company sizes** is a dropdown that selects categorical size bands — 11–50, 51–200, 201–500, etc. — reflecting the size range a company has reported on its profile.
-   **Estimated employee count** is a numeric min/max filter based on a separately computed count of estimated employees derived from profile data.

Because the two values are sourced independently, a company whose reported size band is "51–200" may have a computed employee count of 250 — or vice versa. Filtering on one versus the other can return a different set of companies even when the numbers appear to overlap.

To add the numeric count to your table, run **Enrich Company** with the company’s profile URL or domain and map the **Employee Count** output to its own column. Use **Company size** if you need the self-reported size band.

### Why does enriched employee count differ from ZoomInfo or other sources?

Large discrepancies between Clay's enriched employee count and another provider's figure typically have two causes.

**The domain may have resolved to a subsidiary or child entity, not the global parent.** When you enrich a company by domain, Clay resolves the domain to whichever entity data providers associate with it — typically the company whose professional network profile lists that domain as its website. Country-specific sites, careers domains, and unit-level domains are often associated with a regional subsidiary or child entity rather than the global group. For example, `bankofchina.com` is associated with Bank of China (UK) Limited (the London subsidiary), not the global parent — which lists `boc.cn` as its domain. The same pattern applies to individual hotel or franchise sites, shared careers domains, and any domain primarily used by a subsidiary. Clay returns a real, correct company; it may just not be the entity you intended.

To match the intended entity, enrich from the company's professional network company URL or its confirmed primary corporate domain instead of a regional or careers domain. For guidance on using company profile URLs as identifiers, see [Guide: Finding companies and people in Clay](finding-companies-and-people-in-clay.md#use-linkedin-urls-not-domains-as-company-identifiers).

**Clay's employee count methodology differs from compiled-headcount providers.** Clay's count reflects the number of professional network profiles discoverable for the matched company — the same measurement described in [What does the Estimated employee count filter measure?](#what-does-the-estimated-employee-count-filter-measure) above. Providers like ZoomInfo publish compiled or self-reported figures that may draw from regulatory filings, surveys, or other sources. For organizations with low professional-network presence — government agencies, military branches, educational institutions, and many non-Western companies — Clay's count will run substantially below a compiled headcount figure, and this is expected.

For size-based segmentation (for example, filtering to companies with more than 1,000 employees), use the self-reported **Company size** band rather than an exact enriched count, or cross-validate against a second source — exact counts near a threshold are too sensitive to methodology differences to use as a reliable cut-off on their own.

### What does the Funding raised filter measure?

**Funding raised** reflects a company's total cumulative funding across all known rounds — not just the most recent or latest round alone. Selecting a range (for example, $1M–$5M) returns companies whose total funding falls in that range.

The filter is not a recency filter — it does not narrow results by when a company raised. To target companies that raised recently, use one of these approaches instead:

-   **Monitor for news & fundraising** signal — fires when a company in your table appears in fundraising-related news, including new round announcements.
-   **Enrich a company's latest funding round** (Crunchbase integration) — returns the date, type, and amount of a company's most recent round.

### Why do companies sourced with a revenue filter have different enriched revenue values?

The **Annual revenue ranges** filter in Find Companies uses estimated revenue from third-party sources stored in Clay's company database — the figure on file at search time.

The filter offers these estimated brackets: $0–$500K, $500K–$1M, $1M–$5M, $5M–$10M, $10M–$25M, $25M–$75M, $75M–$200M, $200M–$500M, $500M–$1B, $1B–$10B, $10B–$100B, and $100B+.

When you enrich revenue afterward — using Clay's built-in enrichments, Clearbit, Owler, or other providers — those values come from each provider's own methodology and data pipeline, which is completely independent from Clay's search index. Because revenue for private companies is not publicly disclosed and must be estimated, different providers can reach materially different figures for the same company.

As a result, filtering for revenue above a threshold (for example, above $500M) and then enriching can surface a significant share of companies where the enriched value falls below that threshold — this is expected behavior, not a data error. Treat **Annual revenue ranges** as a broad directional signal for initial scoping and use your post-enrichment provider's figures as the source of truth for final qualification.

### Re-running Find Companies shows far fewer results than my original run

This is expected behavior. The Find Companies source deduplicates new results against rows already in your table — re-running returns only the net-new companies not yet present in the table.

**Example:** If your table already has 29,000 companies from a previous import, re-running with the same filters returns only the companies genuinely new since the last run — for example, 32 new companies. The existing 29,000 remain in your table; they are not replaced or removed.

Deduplication is based on each company's unique profile ID, not your filter configuration. A company already in the table is skipped on re-run regardless of whether your filters changed.

**To re-import the full result set** (for example, when testing): delete the existing rows from your table first, then re-run the source. Once the rows are cleared, the search re-imports all matching companies from scratch.

### Where does the Industry value come from in company data?

The **`Industry`** field in Clay's company data — returned by the Companies, People, Jobs enrichment and present in Find Companies results — reflects the industry category a company has set on its professional network profile. Clay's underlying data provider scrapes professional network company profiles; the industry values conform to the professional network's industry taxonomy naming system (for example: *Software Development*, *Financial Services*, *Technology, Information and Internet*).

Because companies self-select their industry on the professional network, the `Industry` field holds text names rather than a coded ID. The **Industries** filter in Find Companies uses a fixed list of 457 of these industry values — see [What are all the industries in the Industries filter?](#what-are-all-the-industries-in-the-industries-filter) for the full list. If a company has not set an industry on its professional network profile, the field returns empty.

### Can Enrich Company classify government accounts as federal, state & local, or global government?

No. The **Enrich Company** enrichment returns **Type** and **Industry** as single text values, and neither one splits government accounts into sub-categories such as Global Government, U.S. Federal, or U.S. State & Local. A government account shows a **Type** of **Government Agency**, and that is the most granular government value Enrich Company returns.

The full set of **Type** values Enrich Company can return is: Educational, Government Agency, Non Profit, Partnership, Privately Held, Public Company, Self Employed, and Self Owned. These are the same values as the **Company types** filter in Find Companies.

**To classify government accounts into your own categories (for example, Global Government, U.S. Federal, and U.S. State & Local):**

1.  Run **Enrich Company** on your company domains.
2.  Add a **Use AI** or Claygent column that takes the company domain (and optionally the company name and **Type**) as input.
3.  In the prompt, list your categories and ask it to return exactly one category per company, plus a short reasoning note so you can spot-check the results. Domain endings such as `.gov` and `.mil` are useful signals for U.S. federal accounts.
4.  To avoid spending credits on non-government companies, open **Run settings → Only run if** on the AI column and add a run condition — for example, only run when the domain ends in `.gov` or when the **Type** from Enrich Company is **Government Agency**. See [Conditional runs](conditional-runs.md) for how to write run conditions.

### What country values does Enrich Company return?

The **Country** field returned by the **Enrich Company** enrichment uses two-letter ISO 3166-1 alpha-2 country codes — for example, `US` (United States), `GB` (United Kingdom), `CA` (Canada), and `DE` (Germany). Enrich Company does not return full country names in the **Country** field.

To match Enrich Company's **Country** values to the country values in your CRM (for example, a country picklist), map each two-letter code using the standard ISO 3166-1 alpha-2 list. The **Country** field can be empty when Clay's company data has no country on file for that company — handle blank values in your mapping.

### What's the difference between Org Id, Company Id, and Clay Company Id in Enrich Company?

The **Enrich Company** enrichment returns three different numeric IDs for each company. Each ID comes from a different system:

-   **Org Id** — The company's ID on the professional network. It's the number that appears in the company's professional network profile URL when the URL uses a numeric ID (for example, `.../company/12345`).
-   **Company Id** — The internal record ID used by Clay's underlying company data provider. It is not the professional network ID (that's **Org Id**) and not Clay's own ID (that's **Clay Company Id**). **Company Id** can be empty.
-   **Clay Company Id** — Clay's own ID for the company. It's the recommended key for matching Enrich Company results to company records in your CRM.

**Clay Company Id** doesn't depend on the company's domain or name, so a rebrand or domain change alone doesn't change it. In rare cases, a Clay Company Id can change when two company profiles in Clay's company data are merged — Enrich Company always returns the company's current Clay Company Id. See [Clay Company ID from Find Companies doesn't match the ID from Enrich Company](finding-companies-and-people-in-clay.md#clay-company-id-from-find-companies-doesnt-match-the-id-from-enrich-company) for how to handle older IDs.

### What are all the industries in the Industries filter?

The **Industries** filter in Find Companies (**Industries to include** and **Industries to exclude**) uses a fixed list of **457 industry values**. These are the only values the Industries filter accepts — you can't type a custom industry. The same 457-value list is used by the company industry filters (**Industries to include** and **Industries to exclude** under company attributes) in Find People. The values follow the professional network's industry taxonomy, which is the category each company selects on its own profile.

The Industries filter is separate from the **Industries** and **Subindustries** filters under **AI filters**, which use Clay's own AI classification — see [What are the available AI Subindustry filter values?](#what-are-the-available-ai-subindustry-filter-values).

To build a spreadsheet of the Industries filter values, copy the list below. The full set of 457 Industries filter values, grouped by first letter (values are separated by semicolons because some industry names contain commas):

-   **A:** Abrasives and Nonmetallic Minerals Manufacturing; Accessible Architecture and Design; Accommodation Services; Accounting; Administration of Justice; Administrative and Support Services; Advertising Services; Agricultural Chemical Manufacturing; Agriculture, Construction, Mining Machinery Manufacturing; Air, Water, and Waste Program Management; Airlines and Aviation; Alternative Dispute Resolution; Alternative Medicine; Ambulance Services; Amusement Parks and Arcades; Animal Feed Manufacturing; Animation; Animation and Post-production; Apparel Manufacturing; Apparel and Fashion; Appliances, Electrical, and Electronics Manufacturing; Architectural and Structural Metal Manufacturing; Architecture and Planning; Armed Forces; Artists and Writers; Arts and Crafts; Audio and Video Equipment Manufacturing; Automation Machinery Manufacturing; Automotive; Aviation & Aerospace; Aviation and Aerospace Component Manufacturing

-   **B:** Baked Goods Manufacturing; Banking; Bars, Taverns, and Nightclubs; Bed-and-Breakfasts, Hostels, Homestays; Beverage Manufacturing; Biomass Electric Power Generation; Biotechnology; Biotechnology Research; Blockchain Services; Blogs; Boilers, Tanks, and Shipping Container Manufacturing; Book Publishing; Book and Periodical Publishing; Breweries; Broadcast Media Production and Distribution; Building Construction; Building Equipment Contractors; Building Finishing Contractors; Building Materials; Building Structure and Exterior Contractors; Business Consulting and Services; Business Content; Business Intelligence Platforms; Business Supplies and Equipment

-   **C:** Capital Markets; Caterers; Chemical Manufacturing; Chemical Raw Materials Manufacturing; Child Day Care Services; Chiropractors; Civic and Social Organizations; Civil Engineering; Claims Adjusting, Actuarial Services; Clay and Refractory Products Manufacturing; Climate Data and Analytics; Climate Technology Product Manufacturing; Coal Mining; Collection Agencies; Commercial Real Estate; Commercial and Industrial Equipment Rental; Commercial and Industrial Machinery Maintenance; Commercial and Service Industry Machinery Manufacturing; Communications Equipment Manufacturing; Community Development and Urban Planning; Community Services; Computer Games; Computer Hardware; Computer Hardware Manufacturing; Computer Networking; Computer Networking Products; Computer and Network Security; Computers and Electronics Manufacturing; Conservation Programs; Construction; Construction Hardware Manufacturing; Consumer Electronics; Consumer Goods; Consumer Goods Rental; Consumer Services; Cosmetics; Cosmetology and Barber Schools; Courts of Law; Credit Intermediation

-   **D:** Dairy; Dairy Product Manufacturing; Dance Companies; Data Infrastructure and Analytics; Data Security Software Products; Defense & Space; Defense and Space Manufacturing; Dentists; Design; Design Services; Desktop Computing Software Products; Digital Accessibility Services; Distilleries

-   **E:** E-Learning; E-Learning Providers; Economic Programs; Education; Education Administration Programs; Education Management; Electric Lighting Equipment Manufacturing; Electric Power Generation; Electric Power Transmission, Control, and Distribution; Electrical Equipment Manufacturing; Electronic and Precision Equipment Maintenance; Embedded Software Products; Emergency and Relief Services; Engineering Services; Engines and Power Transmission Equipment Manufacturing; Entertainment; Entertainment Providers; Environmental Quality Programs; Environmental Services; Equipment Rental Services; Events Services; Executive Offices; Executive Search Services

-   **F:** Fabricated Metal Products; Facilities Services; Farming, Ranching, Forestry; Farming; Fashion Accessories Manufacturing; Financial Services; Fine Art; Fine Arts Schools; Fire Protection; Fisheries; Flight Training; Food & Beverages; Food and Beverage Manufacturing; Food and Beverage Retail; Food and Beverage Services; Food Production; Footwear Manufacturing; Forestry and Logging; Freight and Package Transportation; Fruit and Vegetable Preserves Manufacturing; Fundraising; Funds and Trusts; Furniture; Furniture and Home Furnishings Manufacturing

-   **G:** Gambling Facilities and Casinos; Geothermal Electric Power Generation; Glass Product Manufacturing; Glass, Ceramics and Concrete Manufacturing; Golf Courses and Country Clubs; Government Administration; Government Relations; Government Relations Services; Graphic Design; Ground Passenger Transportation

-   **H:** HVAC and Refrigeration Equipment Manufacturing; Health and Human Services; Health, Wellness and Fitness; Higher Education; Highway, Street, and Bridge Construction; Historical Sites; Holding Companies; Home Health Care Services; Horticulture; Hospitality; Hospitals; Hospitals and Health Care; Hotels and Motels; Household Appliance Manufacturing; Household Services; Household and Institutional Furniture Manufacturing; Housing Programs; Housing and Community Development; Human Resources; Human Resources Services; Hydroelectric Power Generation

-   **I:** IT Services and IT Consulting; IT System Custom Software Development; IT System Data Services; IT System Design Services; IT System Installation and Disposal; IT System Operations and Maintenance; IT System Testing and Evaluation; IT System Training and Support; Import and Export; Individual and Family Services; Industrial Automation; Industrial Machinery Manufacturing; Industry Associations; Information Services; Information Technology and Services; Insurance; Insurance Agencies and Brokerages; Insurance Carriers; Insurance and Employee Benefit Funds; Interior Design; International Affairs; International Trade and Development; Internet Marketplace Platforms; Internet News; Internet Publishing; Investment Advice; Investment Banking; Investment Management

-   **J:** Janitorial Services

-   **L:** Landscaping Services; Language Schools; Laundry and Drycleaning Services; Law Enforcement; Law Practice; Leasing Non-residential Real Estate; Leasing Residential Real Estate; Leather Product Manufacturing; Legal Services; Legislative Offices; Leisure, Travel & Tourism; Libraries; Loan Brokers; Luxury Goods and Jewelry

-   **M:** Machinery Manufacturing; Manufacturing; Maritime; Maritime Transportation; Market Research; Marketing Services; Mattress and Blinds Manufacturing; Measuring and Control Instrument Manufacturing; Meat Products Manufacturing; Mechanical or Industrial Engineering; Media & Telecommunications; Media Production; Medical Devices; Medical Equipment Manufacturing; Medical Practices; Medical and Diagnostic Laboratories; Mental Health Care; Metal Ore Mining; Metal Treatments; Metal Valve, Ball, and Roller Manufacturing; Metalworking Machinery Manufacturing; Military and International Affairs; Mining; Mobile Computing Software Products; Mobile Food Services; Mobile Gaming Apps; Motor Vehicle Manufacturing; Motor Vehicle Parts Manufacturing; Movies and Sound Recording; Movies, Videos and Sound; Museums; Museums, Historical Sites, and Zoos; Music; Musicians

-   **N:** Nanotechnology Research; Natural Gas Distribution; Newspaper Publishing; Non-profit Organization Management; Non-profit Organizations; Nonmetallic Mineral Mining; Nonresidential Building Construction; Nuclear Electric Power Generation; Nursing Homes and Residential Care Facilities

-   **O:** Office Administration; Office Furniture and Fixtures Manufacturing; Oil and Gas; Oil, Gas, and Mining; Online Audio and Video Media; Online Media; Online and Mail Order Retail; Operations Consulting; Optometrists; Outpatient Care Centers; Outsourcing and Offshoring Consulting; Outsourcing/Offshoring

-   **P:** Packaging and Containers; Packaging and Containers Manufacturing; Paint, Coating, and Adhesive Manufacturing; Paper and Forest Product Manufacturing; Paper and Forest Products; Performing Arts; Performing Arts and Spectator Sports; Periodical Publishing; Personal Care Product Manufacturing; Personal Care Services; Personal and Laundry Services; Pet Services; Pharmaceutical Manufacturing; Philanthropic Fundraising Services; Philanthropy; Photography; Physical, Occupational and Speech Therapists; Physicians; Plastics Manufacturing; Plastics and Rubber Product Manufacturing; Political Organizations; Primary Metal Manufacturing; Primary and Secondary Education; Printing Services; Professional Organizations; Professional Services; Professional Training and Coaching; Program Development; Public Assistance Programs; Public Health; Public Policy; Public Policy Offices; Public Relations and Communications Services; Public Safety

-   **R:** Radio and Television Broadcasting; Rail Transportation; Railroad Equipment Manufacturing; Ranching; Real Estate; Real Estate Agents and Brokers; Real Estate and Equipment Rental Services; Recreational Facilities; Religious Institutions; Renewable Energy Equipment Manufacturing; Renewable Energy Power Generation; Renewable Energy Semiconductor Manufacturing; Renewables & Environment; Repair and Maintenance; Research; Research Services; Residential Building Construction; Restaurants; Retail; Retail Apparel and Fashion; Retail Appliances, Electrical, and Electronic Equipment; Retail Art Dealers; Retail Art Supplies; Retail Books and Printed News; Retail Building Materials and Garden Equipment; Retail Florists; Retail Furniture and Home Furnishings; Retail Gasoline; Retail Groceries; Retail Health and Personal Care Products; Retail Luxury Goods and Jewelry; Retail Motor Vehicles; Retail Musical Instruments; Retail Office Equipment; Retail Office Supplies and Gifts; Retail Pharmacies; Retail Recyclable Materials & Used Merchandise; Reupholstery and Furniture Repair; Robotics Engineering; Rubber Products Manufacturing

-   **S:** Satellite Telecommunications; School and Employee Bus Services; Seafood Product Manufacturing; Securities and Commodity Exchanges; Security Guards and Patrol Services; Security Systems Services; Security and Investigations; Semiconductor Manufacturing; Semiconductors; Services for Renewable Energy; Services for the Elderly and Disabled; Sheet Music Publishing; Shipbuilding; Shuttles and Special Needs Transportation Services; Sightseeing Transportation; Soap and Cleaning Product Manufacturing; Social Networking Platforms; Software Development; Solar Electric Power Generation; Sound Recording; Space Research and Technology; Specialty Trade Contractors; Spectator Sports; Sporting Goods; Sporting Goods Manufacturing; Sports Teams and Clubs; Sports and Recreation Instruction; Spring and Wire Product Manufacturing; Staffing and Recruiting; Steam and Air-Conditioning Supply; Strategic Management Services; Subdivision of Land; Sugar and Confectionery Product Manufacturing; Surveying and Mapping Services

-   **T:** Taxi and Limousine Services; Technical and Vocational Training; Technology, Information and Internet; Technology, Information and Media; Telecommunications; Telecommunications Carriers; Telephone Call Centers; Temporary Help Services; Textile Manufacturing; Theater Companies; Think Tanks; Tobacco; Tobacco Manufacturing; Translation and Localization; Transportation Equipment Manufacturing; Transportation Programs; Transportation, Logistics, Supply Chain and Storage; Transportation/Trucking/Railroad; Travel Arrangements; Truck Transportation; Trusts and Estates; Turned Products and Fastener Manufacturing

-   **U:** Urban Transit Services; Utilities; Utilities Administration; Utility System Construction

-   **V:** Vehicle Repair and Maintenance; Venture Capital and Private Equity Principals; Veterinary; Veterinary Services; Vocational Rehabilitation Services

-   **W:** Warehousing; Warehousing and Storage; Waste Collection; Waste Treatment and Disposal; Water Supply and Irrigation Systems; Water, Waste, Steam, and Air Conditioning Services; Wellness and Fitness Services; Wholesale; Wholesale Alcoholic Beverages; Wholesale Apparel and Sewing Supplies; Wholesale Appliances, Electrical, and Electronics; Wholesale Building Materials; Wholesale Chemical and Allied Products; Wholesale Computer Equipment; Wholesale Drugs and Sundries; Wholesale Food and Beverage; Wholesale Footwear; Wholesale Furniture and Home Furnishings; Wholesale Hardware, Plumbing, Heating Equipment; Wholesale Import and Export; Wholesale Luxury Goods and Jewelry; Wholesale Machinery; Wholesale Metals and Minerals; Wholesale Motor Vehicles and Parts; Wholesale Paper Products; Wholesale Petroleum and Petroleum Products; Wholesale Raw Farm Products; Wholesale Recyclable Materials; Wind Electric Power Generation; Wine and Spirits; Wineries; Wireless Services; Wood Product Manufacturing; Writing and Editing

-   **Z:** Zoos and Botanical Gardens

If your target niche doesn't have its own entry in the Industries filter, see [What if the industry I'm looking for isn't in the dropdown?](#what-if-the-industry-im-looking-for-isnt-in-the-dropdown).

### What are the available AI Subindustry filter values?

The **Industries** filter (the standard one at the top of the filter panel) and the **`Industry` output column** use a standardized industry taxonomy drawn from company profile data. The **Industries** filter accepts a fixed list of 457 values (examples: *Software Development, Financial Services, Insurance, Information Technology and Services, Non-profit Organization Management*) — see [What are all the industries in the Industries filter?](#what-are-all-the-industries-in-the-industries-filter) for the full list.

The **AI Subindustries filter** (under **AI filters**) is different. Clay generates a subindustry classification for each company using its own AI model, and this uses a fixed taxonomy of **110 categories**. These are the only values the filter accepts.

The full set, grouped by parent category:

-   **Software and IT:** AI and ML Platforms, Agriculture and Forestry Software, Blockchain and Web3, Carriers and ISPs, Cloud and Infrastructure Software, Consumer Software, Data and Analytics Software, Developer Tools and Platforms, Enterprise Software Solutions, Financial Services Software, Government and Public Sector Software, Hardware and Networking, Healthcare Software, IoT and Embedded Systems Software, IT Services and Cybersecurity, Manufacturing Software, Metaverse, AR/VR and Other Emerging Platforms, Quantum Computing Software, Real Estate and PropTech Software, Retail and Ecommerce Software, Security and Identity Software

-   **Healthcare and Life Sciences:** Biotechnology and Pharmaceuticals, Digital Health and Telemedicine, Hospitals, Clinics and Outpatient Care, Medical Devices and Diagnostic Equipment, Medical Testing and Clinical Laboratories, Mental Health and Rehabilitation Services, Pharma Distribution and CRO Services

-   **Finance and Insurance:** Banking and Lending, Capital Markets and Cryptocurrency, Cryptocurrency and Blockchain Services, Financial Services Platforms, Insurance and InsurTech, Investment Management and WealthTech, Venture Capital and Private Equity

-   **Energy, Utilities and Environmental Services:** Electric Power and Grid Management, Nuclear and Advanced Generation, Oil and Gas Exploration, Production and Services, Renewable Energy and Clean Tech, Sustainability Tech and Environmental Consulting, Water, Waste and Environmental Management

-   **Industrial Manufacturing and Materials:** 3D Printing and Advanced Manufacturing, Building Materials and Chemicals, Consumer Goods and Appliances, Electronics and Computer Equipment, Food, Beverage and Tobacco Production, Industrial Machinery and Equipment, Mining, Metals and Natural Resources

-   **Real Estate and Construction:** Architecture, Urban Planning and Green Building, Commercial Real Estate Development and Leasing, Construction and Civil Engineering Services, Property and Facility Management, Residential Real Estate Development and Brokerage, Specialty Construction Products

-   **Retail and Consumer Channels:** Automotive Service and Collision Repair, Brick-and-Mortar Retail, Media and Entertainment Retail, Online Commerce and Marketplaces, Retail Technology, Specialty Auctions and Collectibles, Wholesale and Distribution

-   **Transportation and Logistics:** Autonomous Vehicles and Drone Delivery, Car and Truck Rental, Freight and Cargo, Logistics Technology, Passenger Transit and Mobility, Warehousing, Fulfillment and 3PL Services

-   **Professional, Business and Legal Services:** Accounting, Audit and Financial Advisory, Advertising, Marketing and Multimedia Design, Defense and Government Services, Facilities Management and Commercial Cleaning, Human Resources, Staffing and Recruitment, Legal Services and Regulatory Compliance, Management Consulting and Strategy Consulting, Translation, Document and Information Management

-   **Education and Training:** Corporate Training and Learning and Development, E-Learning Platforms and EdTech, K-12 and Higher Education Institutions, Test Prep, Tutoring and After-School Services, Vocational Training and Certification Programs

-   **Media, Entertainment and Culture:** Digital Publishing and Streaming Platforms, Film, Television and Broadcasting, Gaming, Esports and Interactive Entertainment, Live Events, Experiences and Ticketed Attractions, Museums, Art Galleries and Cultural Preservation, Music, Audio and Podcast Services, Sports and Recreation

-   **Hospitality, Food and Travel Services:** Food and Beverage Services, Hospitality and Lodging, Travel Agencies and Leisure Services

-   **Personal and Home Services:** Funeral Homes and Related Services, Home Services, Personal Care and Wellness, Veterinary Care and Pet Services

-   **Agriculture, Forestry and Fisheries:** AgriTech and Precision Farming, Aquaculture and Fisheries, Crop Farming and Livestock Production, Farming Equipment and Supplies, Forestry, Logging and Wood Products, Mining and Extraction

-   **Automotive, Aerospace and Defense Manufacturing:** Aviation and Aerospace Component Manufacturing, Automotive and Rental Retail, Commercial Space Innovation, Defense Systems and Marine Manufacturing, Motor Vehicle and Parts Manufacturing

-   **Non-Profit, Public Sector and Education (Non-Commercial):** Government Administration and Municipal Services, NGOs, Charities and Community Organizations, Public Healthcare and Social Services, Public/Private Research Institutions and Educational Foundations, Student Organizations and Campus Services

The standard **Industries** list and Clay’s **AI Subindustries** classify companies separately. If you map the standard Industry field to a CRM picklist, use the [standard filter values](#what-are-all-the-industries-in-the-industries-filter) and define your own mapping for any AI categories you use.

**Note:** AI Subindustries is a filter input, not an output column. It controls which companies are returned in Find Companies, but does not add a dedicated Subindustry column to your table.
