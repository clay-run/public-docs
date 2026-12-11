---
title: Openmart integration
description: Automate data gathering, verification, and updates across multiple channels.
last_synced: 2026-04-26T01:40:26.706Z
---

# Openmart integration

Automate data gathering, verification, and updates across multiple channels.

The Openmart Integration helps users improve SMB outreach and lead management by analyzing and enriching contact information, technology stacks, and decision-maker details.

This integration automates data gathering, verification, and updates across multiple channels, delivering accurate insights for targeted marketing campaigns.

## **Finding local businesses with Openmart**

Use the **Find local businesses using Openmart** source to populate a Clay table with small and medium business (SMB) data. This is a **source** — it adds new rows to your table rather than enriching existing ones. To use it, click **Add source** in a Clay table (or select it when creating a new table), then search for `Openmart` and select **Find local businesses using Openmart**.

When the source runs, Clay automatically creates columns in your table for each business field returned, including structured location columns for City, State, and Postal Code. You do not need to add these columns manually — a "City" or "Zip" column added by hand is a blank text column that the Openmart source will not fill.

**Inputs**

-   **Business types (Required):** The type of businesses to search for (e.g., `pizza restaurant`, `auto repair`). You can provide up to 100 business types.
-   **Locations (Required):** Postal codes, cities, states, or countries to search in (e.g., `10011`, `Oakland`, `New York State`). At least one location is required; up to 100 locations are supported.
-   **Limit (Optional):** Under **Search limits**, set the maximum number of businesses to return per run across all business types and locations. Defaults to 100. See [Why more business types don't return more results](#why-more-business-types-dont-return-more-results).
-   **Additional filters (Optional):**
    -   Minimum/maximum number of parent company locations
    -   Website presence and validity
    -   Overall rating range
    -   Review count range
    -   Contact info presence
    -   **Business name must include:** A hard filter — only returns businesses whose name contains **all** of the listed phrases (AND logic, up to 5 phrases). For example, entering both "roof" and "supply" returns only businesses with both words in their name. If you want businesses whose name contains **any** of several terms — such as "roof", "roofer", or "roofing" — use **Boost scores for matches with these keywords** instead.
    -   **Boost scores for matches with these keywords:** Boosts the match score for businesses that include **any** of these keywords in their name, description, specialty, business type, tags, or keywords list (up to 64 keywords). Unlike **Business name must include**, this is not a hard filter — businesses without any of these keywords can still appear, but will rank lower.
    -   **Exclude matches with these keywords:** Excludes any business whose name, description, specialty, business type, tags, or keywords list contains any of these keywords (up to 64 keywords).
    -   Exclude specific root domains

**Output**

Each business row includes:

-   **Company Name** — Business name
-   **Company Domain** — Root domain of the business website
-   **Company URL** — Full website URL
-   **Google Maps URL / Yelp URL** — Links to the business's profiles on Google Maps and Yelp
-   **Address** — Structured location data, including:
    -   City
    -   State
    -   Postal Code
    -   Street Address
    -   Formatted Address (full address string)
    -   Country
    -   Latitude and Longitude
-   **Business Info** — Business type, categories, description, specialty, price tier, open date, ownership type, parent company name, and number of parent company locations
-   **Ratings and Reviews** — Google and Yelp ratings and review counts
-   **Business Social Media Links** — Social media URLs (e.g., Facebook)
-   **Business Contact Info** — Emails and phone numbers for this location and the parent company
-   **Parent Company Decision Makers** — Names, roles, and source URLs for key contacts

**City, State, or Postal Code not appearing?** These fields are part of the **Address** output and are added as columns automatically when the source runs. If the location columns are empty for a business, that business's record did not include that data. Do not add a City or Zip column manually — manually-added columns are not connected to the Openmart source output.

### Why more business types don't return more results

Openmart searches **Business types** in the order you list them. For each type, it searches across all your **Locations**. Every result counts toward the same **Limit**, and the run stops when it reaches that total.

For example, with a limit of 100, if the first type is `restaurant` and Openmart finds 100 matches across your ZIP codes, the run ends before it searches the next type. Adding more business types in this case leaves the result count at 100.

-   **Raise the Limit.** In the source settings, increase **Limit** under **Search limits** to allow more results. The maximum is your table's row limit.
-   **Set a separate limit for each business type.** Add one Openmart source per type. Each source has its own **Limit**.

### Re-running the source and managing exclusions

The **Run settings** panel for the Openmart source has two controls:

-   **Run this source:** Choose **Manually** to run only when you click **Run now**, or **On a schedule** to import new businesses automatically on a recurring cadence. See [Scheduled sources](scheduled-sources.md).
-   **Update existing rows:** When enabled, re-running the source refreshes field values (business name, address, ratings, contact info, etc.) for businesses already in your table with the latest data from Openmart. **This toggle does not remove rows.** Businesses that would now be excluded by your updated filters stay in the table — the toggle only updates data within existing rows, not which rows are present.

**Exclusion filters are going-forward only.** The **Exclude matches with these keywords** filter (and other filter changes) applies only to businesses added on future runs. Businesses already in your table that would now be excluded are not removed automatically when you re-run the source.

The Openmart source does not have a "Replace existing results in table" option. Clay's native Find Companies and Find People sources offer this mode — which deletes rows no longer matching the current filters and reimports only current matches. The Openmart source does not have an equivalent.

**To remove existing rows that no longer match your exclusions, use one of these approaches:**

1.  **Filter and bulk delete (recommended):** Add a formula column that flags rows where the business type, category, or tags contain unwanted terms, apply a table filter on that flag, select those rows, and bulk-delete them. This preserves all other rows and does not spend additional Openmart credits. Refine the formula as you identify more unwanted terms and repeat the cleanup.
2.  **Delete all and re-run:** Delete the Openmart-sourced rows from your table, finalize your exclusion list, then run the source again. Unlike Clay's Find People and Google Maps sources, Openmart does not permanently track previously-imported businesses after they are deleted — re-running the source after a full delete re-imports all businesses matching your current filters (including updated exclusions). This option uses credits, so the formula-and-delete approach is more efficient while you are still refining your filters.

## **Enriching data with Openmart**

1.  While in a Clay table, click `Add enrichment` and search for `Openmart`.
2.  Under `Integrations`, select one of the Openmart options.

### `Action` Find tech stack

Use this action to identify the technology stack and ordering systems used by small and medium businesses through analysis of their digital presence.

**Inputs**

-   **Company domain (Required):** The domain of the company to find a tech stack for. Only the top-level domain will be used (e.g., `example.com` for `subdomain.example.com`).
-   **Company name (Optional):** The name of the company to find a tech stack for.
-   **Location (Optional):** The city, state, or country of the company. Note: If you provide a postal code, the search will be performed for the entire city where that postal code is located.
-   **Types of technologies to find (Required):** The types of technologies to look for in the company's tech stack (e.g., website builder, payment gateway, hosting provider).
-   **Specific technologies to look for (Optional):** Specific technologies to look for in the company's tech stack.
-   **Instructions for finding the technology (Optional):** Optional instructions to help Openmart's AI find the technology, e.g., "Look at the contact us page."

**Output**

-   **Tech Stack:** A structured list of technologies grouped by type
-   **All Technologies:** A flat list of all detected technologies
-   **Unformatted Technologies:** A text summary of the findings
-   **Source:** The URL where the technology information was found

### `Action` Find businesses

Find local small and medium businesses. Openmart will first try to find businesses in the provided location with a matching domain.

**Inputs**

-   **Parent company identifier (Required):** At least one parent company identifier (domain, professional social media URL, Facebook URL, or Instagram URL) must be provided.
-   **Location (Optional)**
-   **Limit (Optional):** Maximum number of local businesses to return.

**Output**

-   **Email information (if requested):**
    -   Email address
    -   Verification status
-   **Phone numbers (if requested):**
    -   Phone number
    -   Line type
    -   Validation status
    -   Confidence grade
-   **Personal information:**
    -   Full name
    -   First name
    -   Last name
    -   LinkedIn URL

### `Action` Find people at company

Find people in a specific role at a small and medium business (SMB), or at the SMB's parent company.

**Inputs**

-   **Company domain (Required):** The domain of the company to find decision makers for (only the top-level domain will be used)
-   **Company name (Optional):** The name of the company to find decision makers for
-   **Location (Optional):** The city, state, or country of the company
-   **Job title (Optional):** The job title of the decision maker to find (defaults to "owner/decision maker")
-   **Include emails (Optional):** Whether to include email addresses for the decision makers found
-   **Include phone numbers (Optional):** Whether to include phone numbers for the decision makers found
-   **Max people to find (Optional):** Maximum number of decision makers to find per company

**Output**

For each decision maker found, the action returns:

-   **Full Name**
-   **First Name**
-   **Last Name**
-   **Job Title**
-   **LinkedIn URL**
-   **Email (if requested):**
    -   Email address
    -   Verification status
-   **Phone Numbers (if requested):**
    -   Phone number
    -   Line type
    -   Validity status
    -   Confidence grade

### `Action` Enrich and verify email

Use this action to find, verify, and update contact information for professionals at small and medium-sized businesses.

**Inputs**

-   **Company domain (Required):** The domain of the company where the person works (e.g., `example.com`). Only the top-level domain will be used.
-   **Full name (Required):** The person's complete name (must include both first and last name).
-   **Company name (Optional):** The name of the company where the person works.
-   **Location (Optional):** The city, state, or country where the person works. Note: Postal code inputs will search the entire associated city.
-   **Professional URL (Optional):** The person's LinkedIn profile URL (format: `https://www.linkedin.com/in/username`).

**Output**

-   Email address
-   Email verification status
-   Full name
-   First name
-   Last name
-   LinkedIn URL (if found)

### `Action` Enrich and verify phone

Use this action to identify and verify phone numbers for SMB contacts, with confidence grading to ensure reliable outreach.

**Inputs**

-   **Company domain (Required):** The domain of the company where the person works (e.g., `example.com` for `subdomain.example.com`). Only the top-level domain will be used.
-   **Full name (Required):** The full name of the person. Must contain both first and last name.
-   **Company name (Optional):** The name of the company where the person works
-   **Location (Optional):** The city, state, or country where the person works
-   **Professional URL (Optional):** The professional profile URL of the person (e.g., `https://www.linkedin.com/in/colinparsonscom`)

**Output**

-   **Phone:**
    -   Phone Number: The discovered phone number (e.g., `+18167038759`)
    -   Line Type: Type of phone line (e.g., `MOBILE`)
    -   Valid: Boolean indicating if the phone number is valid
    -   Confidence Grade: Confidence rating of the data (e.g., `A`)
-   **Full Name:** The person's complete name
-   **First Name:** The person's first name
-   **Last Name:** The person's last name
-   **LinkedIn URL:** The person's professional profile URL

### **Run settings**

-   **Auto-update**
-   **Only run if:** The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))
