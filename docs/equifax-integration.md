---
title: Equifax integration
description: Find US businesses in the Equifax directory and enrich them with firmographics, industry codes, executives, and employee and revenue figures.
last_synced: 2026-12-08T18:09:33.118Z
---

# Equifax integration

Find US businesses in the Equifax directory and enrich them with firmographics, industry codes, executives, and employee and revenue figures.

Equifax is a business data provider whose directory covers US companies down to the individual site, with firmographics, industry codes, and marketability and risk ratings. With this integration, you can build lists of businesses in Clay by location, industry, size, and risk, then enrich each one with a marketing report covering its executives, industry codes, and employee and revenue figures.

**Note:** Equifax runs on a Clay-provided account, so there's no account to connect and you don't need your own Equifax subscription. Equifax is available based on your workspace's billing country, so it may not appear in every workspace.

## Creating a table with Equifax

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Equifax` and select `Find businesses with Equifax` from the results.
3.  Set your filters and choose how many businesses to import.

### `Source` Find businesses with Equifax

Imports the businesses that match your search into a company table, each with its Equifax ID, business name, legal and doing-business-as names, address, phone, and site type, plus `Internal legal business name`, `Parent indicator`, `Legal linkage indicator`, and `Affiliate linkage indicator`.

**Inputs**

Set at least one filter in the Business, Location, Industry, Marketability and risk, Size, or Classification and certification sections. `Country` and the corporate linkage toggles narrow a search but don't count as a filter on their own.

-   **Business**
    -   `Business names`: Returns businesses whose name contains any of the names you enter.
    -   `Legal business names`: Legal names to search for, such as Equifax Inc. Equifax also matches these against business names.
    -   `Equifax IDs`: The Equifax IDs of specific business sites, such as 15615354.
    -   `Phone number`: The main phone number of the business site, digits only.
    -   `Ticker symbol`: The business's stock ticker symbol, such as EFX.
-   **Location**
    -   `States`: The US states and territories the business is located in.
    -   `City`: The city the business is located in.
    -   `Postal codes`: Five-digit postal codes, such as 30309.
    -   `County codes`: Three-digit FIPS county codes within the selected state, such as 121 for Fulton County, Georgia.
    -   `Metro area codes`: Four-digit metropolitan statistical area codes, such as 0520 for Atlanta.
    -   `Street name`, `Street number from`, and `Street number to`: A street and a range of street numbers on it.
    -   `Country`: A three-digit numeric country code, such as 840 for the United States. Defaults to the United States.
-   **Industry**
    -   `SIC codes`: Four-digit SIC industry codes, such as 7323.
    -   `NAICS codes`: Six-digit NAICS industry codes, such as 541511.
    -   `Also match secondary industry codes`: Turn on to match your codes against each business's secondary codes as well as its primary code.
-   **Marketability and risk**
    -   `Marketability`: Equifax's marketability status for the site: `Marketable`, `Neutral`, or `Not marketable`.
    -   `Business credit risk classes`: How likely the business is to become severely delinquent within 12 months, from `1 (least risk)` to `5 (most risk)`, plus `0 (bankruptcy)`.
    -   `Business failure risk ratings`: How likely the business is to fail with a loss to creditors within 12 months, from `1 (least risk)` to `9 (most risk)`, plus `0 (bankruptcy)`.
-   **Size**
    -   `Corporate employee ranges` and `Location employee ranges`: Employee counts across the whole company or at the individual site.
    -   `Corporate sales ranges` and `Location sales ranges`: Annual sales in US dollars across the whole company or at the individual site.
    -   `Year established from` and `Year established to`: A range of years the business was established.
-   **Classification and certification**
    -   `Classification levels`: `Certified` for socio-economic designations verified by a certifying agency, or `Self-classified` for self-reported ones.
    -   `Classification abbreviations`: Socio-economic designations, such as M/WBE for minority- or woman-owned business enterprises.
    -   `Certification numbers` and `Certification sources`: The certification numbers a business holds and the agencies that issued them, such as Lee County Florida.
-   **Corporate linkage**
    -   `Only businesses with legal linkages`: Returns only sites that belong to a legal corporate family.
    -   `Only businesses with affiliate linkages`: Returns only sites that belong to an affiliate corporate family.
-   **Import limit**
    -   `Max businesses to import`: The most businesses to bring into your table.

## Enriching data with Equifax

1.  While in a Clay table, click `Add enrichment` and search for `Equifax`.
2.  Under `Integrations`, select `Get marketing report`.
3.  Map your columns to the inputs and save.

### `Action` Get marketing report

Returns firmographics for a business site, including its executives, industry codes, employee and revenue figures, credit and failure risk scores, and corporate hierarchy.

**Inputs**

Required:

-   **Equifax ID:** The Equifax ID of the business site, such as 15615354. When you provide it, the name and address inputs are ignored. (Required if `Business name` and an address are not provided)
-   **Business name:** The business name. (Required if `Equifax ID` is not provided)
-   **Street address:** The street address of the business site. (Required if `Equifax ID` is not provided)
-   **City** and **State:** The city and state of the business site, with the state as a name or two-letter code. (Required if neither `Equifax ID` nor `Postal code` is provided)
-   **Postal code:** The postal code of the business site. (Required if neither `Equifax ID` nor `City` and `State` are provided)

Optional:

-   **Extended zip:** The last four digits of a ZIP+4 code.
-   **Country:** The country of the business site, as a name, ISO code, or numeric code. Defaults to the United States.
-   **Phone number:** The main phone number of the business site.

**Outputs**

-   **Business:** `Equifax ID`, `Business name`, `Website`, `Year established`, `Business size`, and `Sole trader or company`.
-   **Match:** `Match confidence` and `Match string`, Equifax's rating of how well the business it returned matches your inputs.
-   **Location:** `Street address`, `City`, `State`, `State abbreviation`, `Postal code`, `Country`, `Latitude`, `Longitude`, `Location precision`, and `Address verification scores`.
-   **Mailing address:** `Street address`, `City`, `State`, `State abbreviation`, `FIPS state code`, `Postal code`, `ZIP+4`, `Region`, `Country`, `Latitude`, `Longitude`, and `Location precision`.
-   **Detailed geography:** `ZIP+4`, `FIPS state code`, `Region`, `County name`, `County code`, `Metro area code`, `Metro area`, `Congressional district`, `Country numeric code`, `Country ISO 2 code`, and `Country ISO 3 code`.
-   **Phone:** `Main phone`, `Country access code`, and `Fax number`.
-   **Executives:** Up to five executives, each with `Full name`, `First name`, `Last name`, `Job title`, `Job title code`, `Email`, `Phone`, and `Ownership percentage`.
-   **Officers:** `Chief executive officer`, `Chief financial officer`, and `Chief information officer`, each with `Full name`, `First name`, `Last name`, `Job title`, and `Job title code`. Each role is filled from the executive whose job title matches it.
-   **Industry:**
    -   `Primary SIC code` and `Primary SIC description`.
    -   `Secondary SIC codes`, each with its code and description.
    -   `Primary NAICS code` and `Primary NAICS description`.
    -   `Secondary NAICS codes`, each with its code and description.
-   **Employees:** `Corporate employee count` and `Corporate employee band` for the whole company, and `Location employee count` and `Location employee band` for the site.
-   **Revenue and assets:** `Corporate revenue`, `Corporate revenue year`, `Corporate revenue band (thousands of USD)`, and `Corporate revenue precision` for the most recent year Equifax reports, plus `Corporate assets` and `Location sales`. Also returns `Corporate amount type`, `Location amount type`, `Location sales band code`, `Location sales band`, and `Location sales precision`.
-   **Risk:**
    -   `Business credit risk`: `Credit risk score`, `Risk class`, `Percentile`, and `Reason codes` (each with `Code` and `Description`).
    -   `Business failure risk`: `Failure risk rating`, `Risk level`, and `Reason codes` (each with `Code` and `Description`).
    -   `Bankruptcy indicator`.
-   **Corporate hierarchy:**
    -   `Legal corporate hierarchy`: `Subsidiary parent`, `Second subsidiary parent`, `Legal entity parent`, `Domestic ultimate`, and `Global ultimate`.
    -   `Affiliate hierarchy`: `Subsidiary parent`, `Second subsidiary parent`, `Domestic ultimate`, and `Global ultimate`.
    -   Each related company has `Equifax ID`, `Business name`, `Legal business name`, `Doing business as`, `Street address`, `City`, `State`, `State abbreviation`, `Postal code`, `ZIP+4`, `Region`, and `Country`.
    -   Linkage indicators: `Has legal linkage`, `Is legal entity`, `Has legal entity parent`, `Has legal subsidiary parent`, `Has legal domestic ultimate`, `Has legal global ultimate`, `Has affiliate linkage`, `Has affiliate subsidiary parent`, `Has affiliate domestic ultimate`, `Has affiliate global ultimate`, `Is subsidiary`, and `Is franchised location`.
    -   `Franchise indicator` and `Foreign-owned company indicator`.
-   **Classification:** `Business classification flags` (`Nonprofit` and `Government entity`) and `Government entity type`.
-   **Marketability:** `Marketability attributes` (each with `Description`, `Score`, and `Score level`), `Overall marketability level`, `Phone verified indicator`, and `Vacant address indicator`.
-   **Public company:** `Public company indicator`, `Public company classification`, `Stock exchange code`, `Stock exchange`, and `Ticker symbol`.
-   **Record:** `Record extraction date`, the date Equifax extracted the record.

### Run settings

-   **Auto-update:** Useful while businesses are still being added to the table, so each new row is enriched as it arrives.
-   **Only run if:** The enrichment will only run if conditions are met. ([Learn more about conditional runs here!](https://university.clay.com/docs/conditional-runs))

## FAQs

### Why does a row show `Blocked data`?

Clay leaves out businesses and people who have asked not to be contacted. If a business's address or main phone matches an opt-out record, `Get marketing report` returns `Blocked data` for that row instead of a report, and `Find businesses with Equifax` doesn't import that business.

For an individual executive, a matching email or phone leaves just that person out of `Executives`. The rest of the report still comes back.

### Should I look a business up by Equifax ID or by name and address?

Use the Equifax ID when you have it, since it points to one exact business site. If your table came from `Find businesses with Equifax`, the ID is already in the `Equifax ID` column, so map that column into `Get marketing report`.

Name and address lookups suit lists that came from somewhere else, such as a CRM export. Adding `Phone number` and `Extended zip` gives Equifax more to match on.

### How do I keep a search from importing more businesses than I need?

`Find businesses with Equifax` charges for each business it imports, so `Max businesses to import` is your main control. Businesses left out because they match an opt-out record aren't imported or charged.

`Get marketing report` isn't charged when Equifax finds no matching business, so a lookup that comes back empty costs you nothing.
