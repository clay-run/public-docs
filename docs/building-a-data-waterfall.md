---
title: Waterfalls
description: Maximize your data coverage with waterfalls.
last_synced: 2026-04-27T18:09:26.920Z
---

# Waterfalls

Maximize your data coverage with waterfalls.

Waterfalls allow you to utilize multiple data providers in a predetermined sequence, so you don't duplicate tasks or spend extra credits.

## Using pre-built waterfalls

To run a pre-built waterfall:

1.  Click **Tools** in the top right corner of your table, select the **Enrich** tab, and search for the data point you want to run a waterfall for (e.g. `Phone number`). Under **Waterfalls**, select the waterfall you want to run.
2.  Configure your `Waterfall sequence`. You can reorder, add. or delete your waterfall data providers.
    -   To skip a step in the waterfall, click the toggle switch next to a specific provider.
3.  Enter the required data inputs, such as email addresses or social profile URLs, to set up the enrichment waterfall.
4.  In the **Waterfall output** dropdown, select which sub-field to display in the waterfall's merged column (for example, `people > 0 > title`). You can only pick one field at a time — but all individual provider columns are still added to your table with their full data regardless of which field you select. You can access any field from a provider column by clicking into a row or referencing it in a formula.
5.  Optionally, choose to output the name of the successful provider and hide the provider columns for a cleaner table view.
6.  Configure Run settings, including enabling auto-update or setting conditions for when the waterfall should run.

## Adding a waterfall in Clay Workflows

In Clay Workflows (the graph editor where you build with nodes), there's no **Tools** button and no **Add column**. You add a waterfall as an **Enrich** node instead. To add a waterfall to a workflow:

1.  Click the **+** below the node the waterfall should run after.
2.  Choose **Enrich**. A node named **New Enrich Node** is added to your workflow, and the enrichment panel opens.
3.  Find the waterfall in either of these ways:
    -   In the **For you** tab, click the **Waterfalls** card to see the waterfalls available in your workspace.
    -   Type the data point you need, for example `Phone number`, in the search bar (**Search providers, enrichments, owners...**).
4.  Select the waterfall you want to run. It's set up in your Enrich node.

**Can't find a "Waterfalls" tab?** In both Clay tables and Clay Workflows, **Waterfalls** is a card inside the **For you** tab, not a tab of its own. In a table, click **Tools** and stay on the **For you** tab to see the **Waterfalls** card. In a workflow, add an **Enrich** node and look on its **For you** tab for the **Waterfalls** card.

### Validation defaults for Workflows presets

When you add a pre-built waterfall in Clay Workflows, Clay selects the first eligible validator for that data point if your workspace has one. A preset starts with **Require validation success** off. Turn it on if the waterfall should accept only results the validator confirms.

Open the waterfall's **Enrich** node to change the validator. Use **Validate every result** to turn validation on or off when validation is available.

### Adding waterfalls while setting up a Find leads trigger in Clay Workflows

When a workflow starts from a **Find people** or **Find companies** search (the Find leads trigger), you can add waterfalls right in the trigger setup, so you don't have to add Enrich nodes one by one after saving the trigger. To add waterfalls from the Find leads trigger:

1.  Set up your **Find people** or **Find companies** search as the workflow's trigger.
2.  In the **Enrich to add more data?** section, check the waterfalls you want to run. The waterfalls offered are:
    -   **Find people:** **Work email**.
    -   **Find companies:** **News**, **Latest Funding**, **Job Openings**, and **Competitors**.
3.  Review the estimated credit cost shown for each waterfall, which is the cost per run.
4.  Click **Save**. Clay adds each selected waterfall to the workflow as its own node after the Find leads trigger, with the waterfall's inputs mapped from the Find leads record.

The waterfalls in **Enrich to add more data?** only include providers your workspace can use. Providers that are turned off in your workspace, or that don't have a connected account you can access, are left out. If none of a waterfall's providers are available, that waterfall isn't offered. To add a waterfall that the Find leads trigger setup doesn't offer, use an **Enrich** node as described above.

### Mapping each provider's output from a waterfall in Clay Workflows

In a table, every provider in a waterfall has its own sub-column, so you can reference any field a provider returned. In Clay Workflows, a waterfall's Enrich node gives you the same access through its **All waterfall steps** output. When you map from a waterfall's Enrich node in a later step, you can choose from:

-   **The waterfall's result** — named after the data point the waterfall finds, or **Custom waterfall** for a custom waterfall. Map this when you want the value the waterfall returned.
-   **All waterfall steps** — one entry per provider in the waterfall sequence, in the order you configured them. Each entry contains:
    -   **Provider name**
    -   **Provider outcome** — one of `accepted`, `rejected`, `previously_rejected`, `no_data`, `missing_inputs`, `provider_error`, or `not_run` for providers after the one whose result was accepted.
    -   **Provider output** — the full response that provider returned, including fields the waterfall's result doesn't include.
    -   **Validator output** — the validation step's full output, when the waterfall has a validator.

If the same provider appears more than once in the waterfall sequence, its entries in **All waterfall steps** are numbered, for example **Findymail (1 of 2)** and **Findymail (2 of 2)**.

A provider's **Provider output** and **Validator output** in **All waterfall steps** are empty for any record where the waterfall never reached that provider. Map the waterfall's result for the main value, and use **All waterfall steps** only for an extra field the waterfall's result doesn't return.

A waterfall in Clay Workflows picks up the **All waterfall steps** output when the waterfall is saved. If a waterfall you built earlier doesn't offer **All waterfall steps** when you map from it, open its Enrich node and save the waterfall again.

In the waterfall node's raw `result` output, `status` describes how the waterfall finished. `accepted` means the waterfall found a result it could use. `exhausted` means it reached the end without an accepted value. When a result is accepted, `outputProvider` gives the winning provider's display name. Existing mappings to the legacy `attempts` field can still resolve. Use **All waterfall steps** for new provider-level mappings.

### Troubleshooting a workflow waterfall that found no result

In **Runs**, open the waterfall result cell and check **Outputs** for each provider's outcome. The overall result can say **No result** even when individual providers ran.

| Provider outcome | What to check |
| --- | --- |
| **Invalid inputs** or **Missing required inputs** | Inspect the inputs for the affected record. Check that the upstream step returned the field you mapped and that its value is in the format the provider expects. |
| **Invalid credentials** | Check the connection selected for that provider in the **Enrich** node before rerunning. |
| **Provider credits exhausted** | Check the detail in **Outputs**. If it names your provider API credits, check the balance on the connected provider account. If it says Clay is out of provider API credits, contact Clay support. |
| **Provider error** | Read the detail in **Outputs**. If it says **The provider request timed out** or **Provider rate limit reached**, retry later. For other errors, use the detail to identify the failing provider or input. |
| **Validation rejected** or **Previously invalidated** | A provider returned a value the validator rejected, or returned the same value an earlier step rejected. Check the candidate and validator output before changing the lookup inputs or validation rules. |

**Accepted despite validation failure** can appear when **Require validation success** is off and the validator returned an error or no data. Turn on **Require validation success** if the workflow should use only confirmed results.

## Editing an existing waterfall

To add, remove, or reorder providers in a waterfall you've already saved:

1.  Click the waterfall tab — the labeled bar spanning your waterfall's provider columns — to open the waterfall menu, then select **Edit group**.
2.  In the waterfall editor, click the **Full configuration** tab if it is not already selected.
3.  In the **Waterfall sequence** section, you can:
    -   Click **Add provider** to add a new data provider.
    -   Drag providers up or down to reorder them.
    -   Click the delete icon next to a provider to remove it.
4.  Click **Save**.

### Preserving existing data when reorganizing providers

When you reorder, add, or remove providers in a waterfall, Clay marks existing rows as out-of-date. With table-level auto-run enabled (the default), those rows can be automatically re-run — which may overwrite data you want to keep.

To reorganize a waterfall without overwriting existing results:

1.  In the save dialog, choose **Save and don't run**. This saves your updated configuration without immediately re-running any rows.
2.  Add an **Only run if** condition to the waterfall column — for example, `[Output column] is empty` — so the waterfall skips rows that already have a result. This protects existing data even if rows are later re-queued.

**To apply the updated waterfall to new or empty rows only:**

1.  Filter your table view to show only the target rows — for example, by filtering where the waterfall output column is empty.
2.  Right-click the waterfall column header and choose **Run column** → **Run [N] empty or out-of-date rows**. Clay runs the waterfall only on rows visible in the filtered view.

## Creating a waterfall

Use this when you want to chain multiple enrichment providers for the same data point — for example, enriching company details from Clearbit, then Apollo, then PDL in sequence, stopping as soon as one returns a result.

1.  While in a table, click **Add column** (at the far right of the table).
2.  Select **Waterfall** and click the ✏️ icon next to the title to rename it.
3.  Set the **Data Type** to match what you want the waterfall to output — for example, **Text** for a company name or description, **URL** for a website, or **Number** for revenue or headcount.
4.  In the **Waterfall sequence** section, click **Add provider** to add enrichment providers as steps. You can add as many as you need and reorder them by dragging.
5.  Click **Save**.

### Troubleshooting a waterfall that won't save

Check the message near **Save** in the table's waterfall editor. Some messages are about a provider step's configuration, before any rows run.

| Message | What to check |
| --- | --- |
| **Required inputs missing** | Open the steps under **Waterfall sequence** and map each provider's required inputs to the appropriate table columns. |
| **Missing API key** | Open the provider step that requires a key and select or connect an account for that provider. |
| **Waterfall step missing attribute path** | Open the provider step, select the field to use under **Waterfall output**, then choose **Save waterfall step**. For an HTTP action, supply the path to the value in its JSON output. |
| **Waterfall outputs can’t be pre-populated for this provider** | If the step has no selectable output, use [standalone columns with run conditions](#building-a-provider-cascade-with-run-conditions) to run the provider as a fallback. |
| **The selected validation provider is not available in this workspace** | In **Validation**, choose an available validator. Remove validation only if the waterfall can return unvalidated results for your use case. |
| **This waterfall contains actions that require accepting terms and conditions before use** | Choose **Accept terms in settings**, or ask a workspace admin to review the required terms. |

## Creating a waterfall template

Waterfall templates allow you to save and reuse your waterfall configuration, making it easier to standardize and replicate successful workflows.

1.  While creating a waterfall, select `Save as template`.
2.  Give your template a name, description, and category.
3.  Select `Save template`.

**Note:** Waterfall templates cannot be edited, only created and deleted.

## Building a provider cascade with run conditions

Use this pattern when you want to chain enrichment steps where each provider tries a **different approach** — for example, attempting a targeted contact database first, falling back to a broader enrichment tool, and falling back again to a people search — rather than multiple providers all returning the **same data point** (which is what the built-in waterfall column handles).

Common examples:
- Cognism lookup → Apollo Enrich Person → Find People at Company
- A region-specific data source for priority contacts → a general enrichment provider as fallback

**No Audiences intermediate step or manual kickoff is required.** Run conditions evaluate automatically as each enrichment completes, so the cascade runs end-to-end without intervention.

### Setting it up

1. **Add your first enrichment column** and set its **Run settings → Only run if** condition so it runs when its prerequisite exists — for example, `/Redeem ID is not empty` to run a Cognism redemption step only when a Cognism redeem ID is available.

2. **Add your fallback enrichment column** and set its run condition to check whether the previous step produced a result. For example, to run Apollo Enrich Person only when the first step produced no email:

   `/First Step Email is empty`

3. **Add your last-resort enrichment column** (for example, Find People at Company) and gate it on all earlier steps having returned nothing:

   `/First Step Email is empty AND /Second Step Email is empty`

4. **Add a formula column to combine results** from all providers into a single merged field. For example:

   `{{First Step Email}} || {{Second Step Email}}`

   Name this column something like `Combined Email`. This single field tells you whether any step in the cascade found a result, regardless of which provider succeeded.

5. **Gate any downstream steps** — CRM writes, Send Table Data, work email enrichment, and so on — on the combined field. For example, to run a subsequent enrichment only on rows where the full cascade returned nothing:

   `/Combined Email is empty`

   Or, to push to a CRM only after the cascade has completed and found a result:

   `/Combined Email is not empty`

When Auto-run is enabled (the default), each enrichment column fires as soon as its dependencies are ready and its run condition is met — so the cascade progresses automatically row by row without any manual intervention.

**Tip:** Rows where a run condition is not met show **"Run condition not met"** in that enrichment's cell — this is expected, not an error. It means that provider was correctly skipped because an earlier step already succeeded for that row, or the prerequisite for that step was not present. See [Conditional runs](conditional-runs.md) for more on how run conditions work.

## Running a waterfall on specific rows

To test one waterfall on a small sample, select the cells in its merged output column, right-click, and choose **Run [N] cells**. Selecting whole rows and choosing **Run [N] rows** can also run other enrichment columns on those rows. See [Run progress](run-progress.md#running-enrichments-on-specific-rows) for how each option treats existing results.

For more manual run options, see [Run progress](run-progress.md).

## Running a specific provider vs. re-running the full waterfall

Run the merged output column to run the waterfall for the selected rows. The waterfall evaluates its configured providers and validation in order. Later providers can be skipped when an earlier provider returns a result the waterfall accepts. **Run [N] empty or out-of-date rows** targets eligible cells in the view. **Force run all [N] rows** reruns the waterfall across the entire current view and can change existing results.

**To run only a specific provider** — for example, after adding a new provider to extend coverage on rows that didn't get a result yet:

1.  Click the **«»** arrow on the waterfall column header to expand the waterfall and reveal each provider's individual sub-column.
2.  Right-click that provider's sub-column header and choose **Run column** → **Run [N] empty or out-of-date rows**.

Running an individual sub-column triggers only that provider. Other providers and their existing results are not affected.

**Note:** Editing the waterfall configuration can mark existing rows as out of date. Rerunning those rows uses the current provider and validation settings, so you can get a different result.

## Avoiding unintended credit usage

By default, auto-run is **on** for every table — waterfall columns (such as a work email waterfall) fire automatically on every new row as it arrives. If rows are added to your table before your waterfall setup is finalized, all steps in the waterfall trigger immediately and consume credits.

**Best practice while building or testing:** Turn off table-level auto-run before adding rows. This prevents the waterfall from firing until your configuration is ready. See [Auto-run](auto-run.md) for how to enable and disable auto-run at the table level and per column.

**To prevent a waterfall from re-running on rows that already have a result**, add an **"Only run if"** condition to the waterfall column — for example, `Email is empty`. Clay skips the waterfall for any row where the output field is already populated, preventing duplicate enrichment and unnecessary credit spend.

For more ways to control credit usage, see [Ways to save Clay credits](clay-credit-conservation.md).

## How waterfall credits are charged per provider

A waterfall doesn't charge you the combined cost of every provider in it. Clay runs the providers one at a time, in the order shown in the **Waterfall sequence** section, and each provider charges its own credit cost only when it runs.

-   **Each provider has its own credit cost.** In the waterfall's **Waterfall sequence** section, each provider has a badge next to its name showing its credit cost per row (a coin icon plus a number, for example `2 / row`). Costs differ by provider and data point, so a waterfall's cost per row depends on which provider finds the result.
-   **The waterfall stops at the first valid result.** Once a provider returns a result that passes validation, the providers after it don't run for that row (their cells show **Run condition not met**) and aren't charged.
-   **Refunds for no data depend on the action.** Many providers in the pre-built Work Email and Mobile Phone waterfalls refund Data Credits when they return no data. Check [Credit refunds](credit-refunds.md) for the action you plan to run.
-   **Email waterfalls charge for a found email even if validation rejects it.** When a provider returns an email, you pay for that provider's lookup and for the validation step that checks the email. If validation rejects it, the waterfall moves on to the next provider. See [How waterfall validation works](#how-waterfall-validation-works).

To see a waterfall's total estimated cost, hover over the credit badge next to the run button at the bottom of the waterfall panel. The tooltip shows the **Average credit cost** and **Max credit cost** per row.

### Should I put the most expensive providers last in my waterfall?

Yes, if lowering credit spend is your goal. Because a waterfall stops at the first provider that returns a valid result, ordering providers from lowest to highest credit cost lowers your average cost per row: rows that an inexpensive provider can resolve never reach the expensive ones.

For example, suppose Provider A costs 1 credit per row and Provider B costs 3 credits per row, and both would find a valid email for a given contact:

-   **Provider A first:** the waterfall stops after Provider A, so the row costs 1 credit.
-   **Provider B first:** the waterfall stops after Provider B, so the row costs 3 credits.

To reorder providers, follow the steps in [Editing an existing waterfall](#editing-an-existing-waterfall) and drag providers up or down in the **Waterfall sequence** section.

Cost isn't the only factor. Provider coverage and accuracy vary by region and data type, so a higher-cost provider may be worth placing earlier if it finds more valid results for your contacts. To compare providers, see [[Data test] Work email providers](data-test-work-email-providers.md) and [[Data test] Mobile phone providers by region](data-test-methodology-mobile-phone-region.md).

## How waterfall validation works

Use **Full configuration** to choose a validator for a pre-built Work Email or Personal Email table waterfall. When a validator is configured, Clay adds a validation step after each provider.

If two providers in a waterfall both return the same email address, and the first validator already confirmed it's invalid, the second validator won't run — its column will show **Run condition not met**. This is expected behavior, not an error. Re-validating an email that was already tested would waste credits without adding new information.

The later provider still runs its lookup when the waterfall needs another result.

Validation steps skipped with **Run condition not met** do not consume credits.

To limit the number of providers the waterfall calls when the same invalid email keeps appearing across multiple steps, use the **Threshold for duplicate results** setting in the Work Email waterfall's **Additional column settings**. Setting this to `2` or higher stops the waterfall from calling additional providers once the same email has appeared that many times consecutively. See [Work Email waterfall](work-email-waterfall.md) for full configuration details.

To verify an email from a custom table waterfall created with **Add column → Waterfall**, add a verifier such as ZeroBounce or NeverBounce as a separate enrichment column. Map the merged email output and use an [Only run if condition](conditional-runs.md) to run the verifier only when that output has a value. This checks the merged email after the waterfall runs. For validation at each provider step, start with the pre-built **Work Email** or **Personal Email** waterfall.

## Viewing per-provider results

After a waterfall runs, click the **»** arrow on the waterfall column header to expand the column group and reveal each provider's individual sub-column. Each sub-column shows that provider's result for every row:

-   A sub-column that found a result displays the value it returned.
-   A sub-column that was skipped because an earlier provider already found a result shows **Run condition not met**.
-   A sub-column that returned an error shows the error message for that row — an error does not stop the waterfall. The record automatically falls through to the next provider in the sequence. The waterfall only stops when a provider returns a valid result or all providers have been tried.
-   Click into any individual provider sub-column cell to open that provider's details panel for that specific row.

To add a dedicated column per row showing the winning provider's name, enable **Output name of successful provider?** in the waterfall's output settings.

### Finding results after a partial run

When a run stops partway through, for example because your workspace runs out of Data Credits, results can appear anywhere in the table. Rows can run at the same time and finish in a different order than they appear.

Expand the waterfall and filter a provider sub-column by **has results** to find the rows where that provider returned data. A provider result can be present even when the merged output is blank, for example if validation rejected the result. Check the provider and validation cells before selecting rows to [run again](#running-a-waterfall-on-specific-rows).

## Expanding contacts from a people waterfall into a new table

When your waterfall uses contact-finding providers (such as Find Contacts at Company), each provider sub-column stores the full list of returned contacts as an array. The merged waterfall output column shows only the single field you selected during setup (for example, a contact's profile URL or name) — it does not contain the full array, so the **Take action on list** button does not appear when you click into the merged column.

To send each contact as its own row to a new table for downstream enrichment (such as Work Email or Enrich Person):

1.  Click the **»** arrow on the waterfall column header to expand the waterfall and reveal each provider's sub-columns.
2.  Click into a cell in one of the provider sub-columns (for example, a "Find Contacts at Company" sub-column).
3.  In the **Cell details** panel, click **Take action on list** → **Write each item to new row in other table**.
4.  Select the destination table.

This opens the **Send Table Data** configuration with the correct list pre-populated. See [Send table data](send-table-data.md) for full details, including the 20-item-per-row limit.

## Manually overwriting a merge column value

If a waterfall returns an incorrect value in the merge column, you can replace it manually:

1.  Double-click the cell in the merge column.
2.  Type the correct value, or delete the existing value.
3.  Press Enter to save.

A pencil icon appears in the cell to indicate the value has been manually overwritten. To prevent the waterfall from re-running and replacing your edit, add an **Only run if** condition to the waterfall column — for example, `Domain is not empty`.

## Waterfall results and data quality

Waterfall enrichments return the first result found from a provider in your sequence — there is no built-in confidence score or confidence level on the output. For enrichments like company employee count, revenue, or company description, providers return a value when they find one; there is no high/medium/low rating attached to the result.

This is different from AI columns (such as Use AI or Claygent), where you can define structured output fields — including a confidence score — as part of your column setup.

**To improve data reliability with waterfalls:**

-   **Cross-validate across providers.** Run the same enrichment from two or three providers in separate columns, then use a formula or AI column to flag rows where results are consistent across sources. Matching results across providers indicate higher data confidence.
-   **Track which provider returned the result.** When configuring your waterfall output, enable the option to output the name of the successful provider. This lets you filter or score rows based on which data source you trust most.
-   **Check that the enriched company domain matches the contact's email domain.** Enrichment providers use a best-match algorithm — they return the company they believe is the right match based on name or profile data, and do not validate that the returned company's domain matches the contact's email address. If a contact's profile is outdated (for example, a person recently changed jobs but their profile still shows their previous employer), providers may return data for the old company. See [Handling email/company domain mismatches](#handling-emailcompany-domain-mismatches) below for detection and remediation steps.

**Company revenue reflects total annual revenue, not ARR.** Revenue figures returned by enrichment providers such as PDL, Clearbit, Apollo, and Owler represent estimated total company revenue — not annual recurring revenue (ARR) or any subscription-specific metric. These figures are drawn from public filings, web data, and provider estimates.

### Handling email/company domain mismatches

When enriching a person or company, providers match on name or profile data — not on whether the returned company domain agrees with the contact's work email. A contact whose profile still shows a previous employer can come through your waterfall with the wrong company and title, and a company domain that doesn't match their email address.

**Detecting mismatches:** Add a formula or AI column that extracts the domain from the contact's work email (the portion after `@`) and compares it to the enriched company domain. A boolean "Domain Match" column makes it easy to filter and audit mismatched rows at scale.

**Preventing mismatches from reaching downstream systems:** Use the domain-match column as a run condition on downstream write steps — for example, your **Update CRM Record** or **Create CRM Record** action — so a contact is only pushed when the email domain and company domain agree. See [Conditional runs](conditional-runs.md) for how to set this up.

**Fixing contacts that are already mismatched:**

1. Filter the table to rows where the domain-match column is `false`.
2. Re-enrich the company using the email domain as the primary input instead of the company name. A validated work email domain is a more reliable signal than a profile-based best-match result.

### Why did my professional profile URL waterfall return the wrong person?

A waterfall that finds a professional profile URL can return the wrong person when one of its providers finds more than one possible match for the same contact. For example, when the LiveData **Find professional profile** step finds several matches, its cell shows **✅ Found 2 profiles** (or any number above 1), and its results hold a list of candidate people.

When **Find professional profile** returns several people, the waterfall uses the professional profile URL of the first person in that list. The waterfall does not compare the candidates against the contact's company, email, or email domain. If the provider lists a different person with the same name first, that person's professional profile URL ends up in your waterfall's output column. Because the waterfall stops at the first provider that returns a result, the providers after that step don't run for that row.

**To check whether a row was affected:** expand the waterfall (click the **»** arrow on the column header) and open the **Find professional profile** cell for that row. If the cell shows more than 1 profile, click into it and review each person's name, company, and job titles to find the right one.

**To get the right person more consistently, use one of these options:**

-   **Move or remove the Find professional profile step (quickest).** Open the waterfall's **Waterfall sequence** (see [Editing an existing waterfall](#editing-an-existing-waterfall)) and drag **Find professional profile** lower in the sequence so that other providers get the first try. You can also toggle it off or delete it.
-   **Pick the best match from all candidates (most accurate).** For rows where **Find professional profile** found more than 1 profile, add an AI column (such as Use AI or Claygent) that reads that step's full list of people and compares each candidate's name, company, and email domain against your row's inputs. Have it return the professional profile URL of the best match, and use that column's result instead of the waterfall's output for those rows.

## Trial plan and provider restrictions

Waterfall enrichments are available on all plans, including the Trial plan. However, some individual providers within a waterfall require a paid plan.

Providers that can return phone numbers — such as PDL (People Data Labs), Bytemine, and others — require the Launch plan or higher. When a waterfall template includes one or more of these providers, Trial users see the error:

> Your subscription does not allow this integration to be added.

This error can appear even when your goal is to find something other than a phone number (for example, a LinkedIn URL), because the provider is phone-number gated regardless of which output you're looking for.

**To work around this on a Trial plan:** open the waterfall's `Waterfall sequence` configuration and remove any providers that return phone numbers. The remaining providers will work normally. To use all providers without restriction, upgrade to a paid plan.

## Company Domain waterfall

The **Company Domain** waterfall finds a company's website domain from its name by cascading across three providers in sequence — stopping as soon as one returns a result.

Provider order: **Clearbit → Google → HG Insights**

### Setting up the Company Domain waterfall

1.  In your table, click **Tools** in the top right corner, then select the **Enrich** tab.
2.  Search for `Find company domain` and select the **Company Domain** waterfall.
3.  Map the column containing company names as the input.
4.  Click `Save`.

**Input required:** Company name  
**Output:** Company domain (e.g., `clay.com`)

### Credit usage

Each provider step that runs costs 1 credit. The waterfall stops at the first provider that returns a domain, so you pay only for the steps that run before a result is found. Best case (Clearbit finds a match): 1 credit. Worst case (no provider finds a domain): 3 credits.

**Tip:** To avoid running the waterfall on rows that already have a domain, add an **Only run if** condition — for example, `Domain is empty` — in the waterfall's run settings.

### Google step: accuracy and workarounds

The Google step finds a domain by running a web search for the company name. Because it relies on search engine rankings rather than a curated database, it can return an incorrect domain when the company name appears prominently on another site — for example, a business-listing directory, a credit-check platform, or any other site that has indexed the company's profile.

This is the most common cause of unexpected results from the Company Domain waterfall: Clearbit didn't find a match, so Google fell back to a web result that ranked highly for the company name — returning that site's domain instead of the company's own website.

**To reduce incorrect results:**

-   **Use the Excluded Domains field on the Google step** — In the Google provider's settings within the waterfall, expand the **Excluded Domains** optional field and enter specific domains you want to block from results (for example, `proff.no`, `tracxn.com`).
-   **Skip the Google step** — In the waterfall's **Waterfall sequence** configuration, toggle off the Google provider. The waterfall then only queries Clearbit and HG Insights, which draw from structured company databases rather than live web search. You'll get fewer overall matches but higher accuracy on the ones you do find.
-   **Use Claygent instead** — For the most reliable domain finding, set up a Claygent column that searches for the company name and verifies the found URL belongs to the right company before returning a domain. Claygent uses AI credits rather than standard waterfall credits.

## Tech Stack waterfall

The **Tech Stack** waterfall finds which technologies a company has installed by cascading across four providers — stopping as soon as one returns a result.

Provider order: **SimilarWeb → Predict Leads → BuiltWith → Apollo**

### Setting up the Tech Stack waterfall

1.  In your table, click **Tools** in the top right corner, then select the **Enrich** tab.
2.  Search for `Tech stack` and select the **Tech Stack** waterfall.
3.  Map the column containing company domains as the input.
4.  Click `Save`.

**Input required:** Company domain  
**Output:** Technologies detected at the company

### Provider strengths

Each provider detects technology using different methods:

-   **SimilarWeb** — Identifies technologies installed on a domain, including installation and uninstallation dates and technology categorization. Draws from web analytics and crawl data.
-   **Predict Leads** — Sources technology data from historical job descriptions, website script tags, and DNS records. Surfaces tools that appear in hiring descriptions, including software not visible in website source code.
-   **BuiltWith** — Scans a company's public website source code to find client-side technologies: marketing pixels, JavaScript libraries, and front-end software embedded in the site.
-   **Apollo** — Returns technology data as part of its company profile enrichment. Note: the Apollo step requires your own Apollo account connected to Clay via Apollo's OAuth flow (**Settings → Connections** → connect Apollo and authorize access). If no Apollo account is connected, the waterfall cannot be saved — you'll need to either connect an Apollo account or manually toggle the Apollo step off (skipped) in the waterfall sequence before saving.

### Verifying whether a company uses a specific product

For verifying whether a company uses a particular enterprise product — including back-end platforms, CRMs, ERP systems, and service software that doesn't appear in website code — use the separate **Verify Product Usage** waterfall. This waterfall uses HG Insights, which analyzes business documents such as contracts, RFPs, and job postings to surface internally-deployed tools that front-end scanners can't detect.

To set up Verify Product Usage:

1.  In your table, click **Tools** in the top right corner, then select the **Enrich** tab.
2.  Search for `Verify Product Usage` and select the waterfall.
3.  Map your company domain column as the input and specify the product you want to verify.
4.  Click `Save`.

See [HG Insights integration](hg-insights-integration-overview.md) for more details on HG Insights' detection methodology and what types of technologies it covers best.

### Other providers for tech stack enrichment

**Sumble** is available as a standalone enrichment action (not part of a pre-built waterfall). It validates whether a company uses specific technologies you select, charging 6 credits per technology found. Use it when you need targeted confirmation of named tools rather than a broad technology scan. See [Sumble integration](sumble-integration.md).

**Claygent** supplements database-backed tech stack enrichment by searching the web for signals of technology adoption. It is most useful for open-source or infrastructure frameworks — such as LangChain or AWS Bedrock — that leave no footprint in website source code and may not appear in database provider catalogs. Add a Claygent column to your table, use the company domain as an input variable, and write a mission prompt such as: *"Does {{company_domain}} use [technology name]? Search the company's website, blog posts, GitHub repositories, case studies, and press mentions, and return yes or no with the evidence found."* See [Claygent](claygent-builder.md) for setup details.

**Note:** 6sense is not available as a waterfall provider in Clay. Store Leads enriches e-commerce site traffic data and is not part of any technographic waterfall.

## Personal Email waterfall

The **Personal Email** waterfall tries a sequence of providers to find a person's personal email address. In your table, click **Add enrichment**, search for **Personal Email**, and select the waterfall. Map your inputs and click **Save**.

Several providers can search with a professional profile URL alone. Other input combinations vary by provider. Check the inputs for the providers you plan to use in **Full configuration**, where you can also choose a validator.

The recommended order prioritizes email quality and coverage. To test a different order, [edit the waterfall](#editing-an-existing-waterfall), compare the prices in **Waterfall sequence**, and run a small sample. The average credit cost shown in the editor is an estimate. See [How waterfall credits are charged per provider](#how-waterfall-credits-are-charged-per-provider).

If some rows already have a personal email in another column, use an **Only run if** condition to run the waterfall when that column is empty.
