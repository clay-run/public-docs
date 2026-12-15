---
title: HG Insights integration
description: Uncover enterprise-grade technographic and parent company data
  while enriching foundational company data.
last_synced: 2026-11-19T06:48:34.933Z
---

# HG Insights integration

Uncover enterprise-grade technographic and parent company data while enriching foundational company data.

The HG Insights integration brings enterprise-grade technology intelligence data points, enabling teams to access proprietary data such as:

-   **Technology Intelligence:** In-depth details about a company's tech stack that typically is hard to find.
-   **Firmographic Data:** Insights into company size, revenue, and more.
-   **Corporate Hierarchy Data Points:** Accurate mapping of parent-child relationships within target companies.

## **Creating a table with HG Insights**

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `HG Insights` and select from the results.
3.  In the modal, you will be asked to `Select HG Insights account`.
    -   If you haven't already connected your HG Insights account, click `+ Add account` and go through authentication.

### `Source Companies by product usage with HG Insights`

Build lists of companies based on what technology they use, including "back of house" tools that you won't find on a website.

**Inputs**

-   **Primary filters** — Select at least one of **Products**, **Vendors**, **Product categories**, **Product attributes**, **Company IDs (include)**, or **Company IDs (include corporate relatives)**.
-   **Filter modifiers** — Use the relevant inclusion method to include any match, require all matches, or exclude matches. **Vendor product count (min)** and **Vendor product count (max)** filter by the number of distinct products from a vendor.
-   **Firmographic filters** — Refine by country, company level, industry IDs, NAICS or SIC code IDs, region, state ID, revenue, or employee count.
-   **Max companies** — Limits the number of companies returned. Defaults to **100**.
-   **Maximum credit cost per run** — Caps the credits spent on a run with the Clay-provided account. Clay stops returning results once the next result would exceed the cap.

**Credit cost**

With the Clay-provided account, the current source charges **8 Data Credits per company returned**, regardless of how many products matched. Runs using your own HG Insights API key consume zero Data Credits for this source.

Existing sources labeled **(Deprecated)** that offer **Max products per company** use a per-product rate. In that version, the setting defaults to **3** and caps the number of matched products returned per company. Any paid extra fields contribute to the per-product cost.

If you only need a company list filtered by installed technology, see the **Technographics** filters in [Find Companies](find-companies.md).

## **Enriching data with HG Insights**

1.  While in a Clay table, click `Add enrichment` and search for `HG Insights`.
2.  Under `Integrations`, select one of the HG Insights options.
3.  In the modal, you will be asked to `Select HG Insights account`.
    -   If you have your own account, click `+ Add account` and go through authentication. Otherwise, use the Clay-provided account.

### `Action` Enrich company

Enrich your company records with firmographic data such as company domain, revenue, and headcount. For parent-child relationships, use [Find company corporate structure](#action-find-company-corporate-structure).

**Inputs**

-   **Company domain or HG company ID**

**Location output**

`Enrich company` provides city, state, country, and postal code fields. For a street address, use a provider with an address field, such as [Datagma](datagma-integration-overview.md), or use [Claygent](claygent-builder.md) to look up the headquarters address and its source.

### `Action` Verify technology usage

Determine whether specific companies use a particular product.

For example, you can find out if a company uses Salesforce for their CRM or Netsuite for their ERP. This helps you better targeted users based on their technology stack.

**Inputs:**

-   **Company domain or HG company ID (Required)**
-   **Products (Optional)** — Select specific products from the HG Insights catalog.
-   **Product names (substring match) (Optional)** — Enter up to **10** names to match part of a product name, ignoring case.
-   **Vendors (Optional)** — Select vendors from the HG Insights catalog.
-   **Vendor names (substring match) (Optional)** — Match part of a vendor name, ignoring case.
-   **Product categories**, **Product category names (substring match)**, and **Product attributes** (Optional)
-   **Country codes** and **Localized installs only** (Optional)
-   **Product last verified date (min)** and **Product last verified date (max)** (Optional) — Use `YYYY-MM-DD`.
-   **Limit (Optional)** — Maximum installs returned per row. Defaults to **10** and can be raised to **100**.
-   **Offset (Optional)** — Start from a later result when paging through installs.
-   **Fields (Optional, Clay-provided account)** — Select extra fields for total product locations, total product signals, or the product's first verified date. Each selected field adds to the per-result cost. Clay requests these fields automatically when you use your own HG Insights API key.

**Choosing a product or vendor filter**

-   To check for one specific product, select its exact entry under **Products**. Each entry matches its own catalog ID, even when product names look similar.
-   To check for any product from a vendor, leave **Products** empty and select that vendor under **Vendors**. Use **Vendor names (substring match)** to look for vendors by name.
-   To match a word or phrase in the product's name, use **Product names (substring match)**. Use the vendor filter if you want to include products whose names omit the vendor.

Browse [HG Data Discovery](https://discovery.hginsights.com/) to look up entries in the provider's catalog.

**Checking an existing account list for technology usage**

If you already have a list of companies — for example, accounts imported from Salesforce or a CSV — you can run this enrichment against each row in your table:

1.  In your table, click `Add enrichment`, search for `HG Insights`, and select `Verify technology usage`.
2.  For the **Company domain or HG company ID** input, select the column in your table that contains the company's website domain. The enrichment runs once per row using that column's value as the lookup.
3.  Under **Products**, use the filter to select the specific product or competitor you want to check for.
4.  Click **Save and run** to execute the check across your rows.

**Credit cost**

With the Clay-provided account, the HG Insights `Verify technology usage` action charges Data Credits **per install returned**. The price badge at the bottom of the column settings shows the rate as `/ result` — for example, `8 / result` means each returned install costs 8 Data Credits. The rate can vary by billing plan and by which extra fields you select. With your own HG Insights API key, the action consumes zero Data Credits. See [Actions and Data Credits](actions-data-credits.md) for how Clay counts Actions separately. By contrast, actions billed per row show `/ row` — for example, the BuyerCaddy `Verify technology usage` action shows `3 / row`.

Hover over the `/ result` badge to see how the per-row maximum is calculated:

-   **Cost per result:** the credits charged for each returned install (for example, 8 credits).
-   **Estimated results per row:** your **Limit** setting (10 by default).
-   **Max cost per row:** cost per result × Limit — for example, 80 credits (8 × 10).

**Are you charged when HG Insights finds no technology?**

No. With the HG Insights `Verify technology usage` action, you're only charged for technologies that are found:

-   A row where HG Insights finds no matching technologies costs **0 credits**. After the run, click the cell and the cell details show `Charged: 0 (Refunded)`.
-   A row skipped by your run condition (the cell shows `Run condition not met`) is not charged.

**Why the Save and run estimate for Verify technology usage looks so high**

The `Save and run 10 rows` and `Save and run [N] rows in this view` options show a **worst-case total**: cost per result × Limit × number of rows. The estimate assumes every row returns the maximum number of results. For example, a table of 28,063 accounts with the default Limit of 10 at 8 credits per result shows an estimate of about 2.25M credits (28,063 × 10 × 8 = 2,245,040).

Your actual spend is cost per result × the total number of installs returned across all rows. For example, if HG Insights returns 2,000 installs across those 28,063 accounts, the run costs 16,000 credits (2,000 × 8).

**To reduce the maximum cost per row:** Lower the **Limit** in the enrichment configuration. Setting Limit to 2 caps the maximum at 16 credits per row (2 × 8); setting it to 3 caps it at 24 credits per row (3 × 8). Choose a limit based on how many installs you need to inspect per row.

**To estimate actual spend before running a large table:** Run a sample first — select a few hundred rows, right-click, and choose **Run [N] rows**. Check the credits used and the results on that sample (which reflect your run condition and how often technologies are actually found) before running the rest of the table or writing results back to your CRM.

### `Action` **Find company corporate structure**

Find all corporate parents, domestic parents, and lower level entities managed by a group headquarters company.

-   **Company domain or HG company ID**

**If an expected parent or Group HQ is missing**

Look up the subsidiary's exact **HG company ID** if you have it, and set **Mode** to **Parents** to see the chain from Group HQ to the matched company. Check the matched company before using the result, especially when several entities share a domain.

If the expected parent still does not appear, use a [Claygent](claygent-builder.md) column to research the relationship. Pass in the company name and domain and ask for the parent company name, domain, and supporting source URLs. After the HG Insights run finishes, run Claygent on the rows you flagged for follow-up and check the sources before using the result.

### `Action` **Find domain from company name**

Guess the domain of a company based on their company name.

**Inputs**

-   **Company name**
-   **Location (Optional)**

### **Run settings**

-   **Auto-update**
-   **Only run if:** The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))

## How HG Insights detects technologies

HG Insights uses a broader set of signals than tools that rely solely on website scanning. Instead of crawling public-facing frontend code, HG Insights mines signals from job postings, resumes, white papers, cloud data, SDK fingerprints, server events, and historical install data. This means HG Insights can surface backend and internally-deployed technologies that aren't visible in a company's public website source.

By contrast, tools like [BuiltWith](https://university.clay.com/docs/builtwith-integration-overview) detect technology by scanning a website's public source code, which works well for client-side tools (e.g., marketing pixels, JavaScript libraries) but may miss technologies deployed behind the login wall or on the server side.

To verify a technology detected by HG Insights, you can search the company's website (e.g., privacy policy or terms of service pages) for the technology name, or use a targeted query like `site:[DOMAIN] "[TECHNOLOGY_NAME]"`.

## Troubleshooting

### Fewer companies returned than expected

The `Source Companies by product usage` action returns up to **100 companies by default**. If your target accounts aren't all appearing, increase the **Max companies** input to capture more results. With the Clay-provided account, a higher limit can increase the total credit cost if more companies are returned.

### "Required inputs missing" error in the Verify Product Usage waterfall

Open the failing cell to check which input is missing. If the HG Insights step asks for a product selection, pick a catalog entry available in that step. For a broader lookup, add the current standalone **Verify technology usage** action, which accepts a company identifier with **Products** left empty. To edit which providers run in a waterfall, see [Using pre-built waterfalls](building-a-data-waterfall.md#using-pre-built-waterfalls).

### Technology not found in HG Insights

HG Insights has strong coverage for widely-adopted enterprise technologies, but niche, newer, or less-tracked tools may not appear in its database. If a technology you're looking for returns no results, two fallback approaches work well in Clay:

**1. Try BuiltWith**

BuiltWith detects technologies by scanning a company's public website, so it often has coverage for front-end tools — JavaScript libraries, marketing pixels, and other client-side software — that HG Insights may not track. Before running the enrichment, go to [builtwith.com](https://builtwith.com/) and search the technology name directly. If it appears as a "Technology result" (not just a company overview), BuiltWith has coverage for it. You can then use the [BuiltWith Find Technology Stack](https://university.clay.com/docs/builtwith-integration-overview) action in Clay with the technology name as a keyword filter, or download the list of companies using it from BuiltWith's site and import them into Clay.

**2. Use Claygent**

For technologies not tracked by any database provider, a [Claygent](https://university.clay.com/docs/claygent-builder) column can scan the web for evidence. Add a Claygent column to your table, use the company domain as an input variable, and prompt it to search the company's website and public sources for signs of the technology — for example: *"Does {{company_domain}} use [technology name]? Search the company's website, case studies, and press mentions, and return yes or no with the evidence you found."* Claygent returns structured output, so you can add a boolean field for the yes/no result and a text field for the supporting evidence.