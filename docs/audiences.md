---
title: Audiences
description: "Clay Audiences is available on Growth and Enterprise plans. Launch workspaces can import via CSV, people/company search, and Clay table sends; connecting a CRM or data warehouse requires Growth or above. Trial workspaces do not have access to Audiences."
last_synced: 2026-12-08T16:54:55.962Z
---

# Audiences

**Plan availability:** Clay Audiences is available on **Growth** and **Enterprise** plans (including legacy Enterprise). Launch workspaces have access to core Audiences features — importing via CSV, people/company search, and Clay table sends — but connecting a CRM or data warehouse as a data source requires **Growth or above**. **Flex** workspaces can import people and companies via CSV and Clay's people/company search, but can't connect a CRM or data warehouse as a data source. Flex workspaces can hold up to **1,000,000** people and company records in Audiences, counting records from every source (archived records don't count); imports that would exceed this limit are blocked with a prompt to delete records or upgrade. Free, Trial, and legacy non-Enterprise plan workspaces do not have access to Audiences. Growth plans can sync up to 250,000 CRM/DWH records; Enterprise plans support up to 25,000,000 records. Only imported Account, Contact, and Lead records count toward this limit — Activities (Salesforce Tasks and Events) and Opportunities associated with those accounts do not count toward the record limit. Records imported via CSV upload, Clay People/Company search, or Clay table sends are not counted against the CRM/DWH record limit (250,000 for Growth; 25,000,000 for Enterprise).

Clay Audiences is the unified data layer for your workspace.  It combines your CRM, data warehouse, and third-party enrichments into one persistent profile per contact and account, updated in real time.

Use it to build dynamic segments across millions of records, run automated enrichment and signal workflows at scale, and sync results back to Salesforce without managing dozens of separate tables.

Setting up Audiences is four major steps:

1.  **Import your data** — connect Salesforce, HubSpot, Snowflake, or Google BigQuery and bring your records into Audiences.
2.  **Create audiences** — build dynamic segments using filters to target the right contacts and accounts.
3.  **Enrich and monitor** — run enrichment workflows and signals that write data permanently back to each record.
4.  **Write back to your CRM** — sync enriched data and segment membership back to Salesforce.

## Roles and permissions

Admins, Editors, and Viewers can view and filter Audience data. Admins and Editors can create segments and enrichment workflows; managing data sources and Salesforce exports requires Admin access.

| Action | Admin | Editor | Viewer |
|---|---|---|---|
| View, browse, and filter audience data | ✓ | ✓ | ✓ |
| Create and edit audience segments | ✓ | ✓ | — |
| Create enrichment workflows | ✓ | ✓ | — |
| Add or configure data sources | ✓ | — | — |
| Export individual records to Salesforce | ✓ | — | — |

To change someone's role, go to **Settings** → **Team** and use the dropdown next to their name. Changes apply immediately. Ask a workspace Admin to manage data sources or exports if your role doesn't permit those actions.

## Importing your data

To view your full audience, click `People` or `Companies` in the left sidebar.

The `All People` and `All Companies` pages in the left sidebar each have three tabs: `Records`, `Sources`, and `Exports`. You add and manage imports on `Sources`, and exports on `Exports`.

To add a data source, open `All People` or `All Companies`, go to the `Sources` tab, and click `Add source`. This opens `Browse sources`, which lists everything you can import from. Most sources open a guided wizard that takes the import one step at a time — `CSV file`, `Clay table`, `Snowflake`, `Google BigQuery`, and `Databricks` all work this way. Salesforce and HubSpot open their own source settings panel instead.

If Audiences has no data yet, the **All People** or **All Companies** page opens on **Get started with Audiences** instead. Pick a source there or click **Browse all sources**.

The location of these controls varies by interface. Adding or configuring a source still requires Admin access. Most sources open a guided wizard that takes the import one step at a time — `CSV file`, `Clay table`, `Snowflake`, `Google BigQuery`, and `Databricks` all work this way. Salesforce and HubSpot ask you to connect an account first, then add each object through a wizard.

**Note:** Non-admin workspace members (Editors and Viewers) can view, browse, and filter audience data, but adding or configuring data sources requires Admin access. Non-admins do not see source setup or configuration controls — those controls are hidden for Editors and Viewers, who instead see a prompt to contact a workspace Admin. If you need to add a data source, ask a workspace Admin to do it, or have your role upgraded to Admin.

You can import data from:

-   A new people or companies search
-   CSV
-   Snowflake
-   Google BigQuery
-   Amazon Redshift (alpha — see [Connect Clay to Amazon Redshift](connect-clay-to-amazon-redshift.md))
-   Salesforce
-   HubSpot
-   Microsoft Dynamics 365

### Importing from Salesforce

The Salesforce import flow in Audiences has been redesigned. You can import **all records** of a given Salesforce object type or use a **SOQL query** to bring in only the specific subset of records you need — useful when privacy, compliance, or data-ownership requirements make an all-or-nothing CRM import impractical. Multiple imports can be configured for the same Salesforce account — for example, an "All Accounts" import alongside a "West Coast Leads" SOQL subset.

**Supported object types:** Contacts (appear in People), Accounts (appear in Companies), Leads (appear in People), Opportunities (appear in Companies), and Custom Objects.

**Salesforce custom objects are imported as activities.** When you import a Salesforce custom object into Audiences, the **Object mapping** step ("Connect your Salesforce object to a Clay activity type.") asks you to pick the **Salesforce object** and a **Clay activity** type — for example Calls, Emails, Tasks, Meetings, Transcripts, Messages, Events, Workflow runs, or Other — or to click **Create custom activity**. Custom object records come into Audiences as activities of that type; they are not mapped to individual Clay fields. To send Clay enrichments into fields on a Salesforce custom object, see [How do I send Clay enrichments to a custom Salesforce object?](#how-do-i-send-clay-enrichments-to-a-custom-salesforce-object) in the FAQs below.

**Step 1: Connect your Salesforce account**

1.  On the `Sources` tab, click `Add source` → [**Salesforce**](https://university.clay.com/docs/salesforce-integration-overview).
    -   If you don't see a Salesforce integration listed, contact your Growth Strategist.
2.  If no Salesforce account is connected yet, select an account from the dropdown or click `+ Add account` to authenticate one. If your workspace already has a Salesforce account connected in Audiences, the panel shows it as a read-only **Connected Salesforce account** field with **Add records** and **View settings** buttons — **Audiences uses one connected Salesforce account at a time**. You can add multiple imports (different object types or SOQL subsets) from that one connected org, but you cannot add a second Salesforce account alongside it. To use a different Salesforce account instead, disconnect the current one first — see [How do I switch the Salesforce account connected to Audiences?](#how-do-i-switch-the-salesforce-account-connected-to-audiences-for-example-from-a-sandbox-to-production).
3.  Once connected, you land on the Salesforce source settings page.

**Step 2: Add a Salesforce import**

1.  Click **Add records** to open the import wizard.
2.  Select the **object type** to import: Contact, Account, Lead, Opportunity, or Custom Object.
3.  Choose the **record selection method**:
    -   **All records** — imports every record of the selected object type from Salesforce.
    -   **Record subset** — imports only the records returned by a custom SOQL query. Available for Contacts, Accounts, and Leads. Opportunities support "All records" only.
4.  If you chose **Record subset**:
    -   Enter a **Subset name** to identify this import (for example, "Enterprise Accounts" or "West US Leads").
    -   Write your **SOQL query** in the query editor. To get help, click the wand icon and describe in plain English which records you want — Clay generates a valid SOQL query automatically. Click **Test** to preview matching records before confirming.
5.  Click **Confirm** to start the import. Clay immediately begins syncing records.
6.  To add another import (a different object type or a new SOQL subset), click **Add records** again and repeat.
    -   Lead records are automatically merged with matching Contact records into a single person record in your People audience. The primary matching key is the `ConvertedContactId` field — see [Why do some of my Salesforce Lead records not appear as separate person records in Clay?](#why-do-some-of-my-salesforce-lead-records-not-appear-as-separate-person-records-in-clay) in the FAQs below for details.
    -   Opportunity data is associated with your Companies records and becomes available as a filter in any Companies audience. Opportunities aren't shown as individual records in Audiences — see [Can I see and work with individual Salesforce opportunity records in Audiences?](#can-i-see-and-work-with-individual-salesforce-opportunity-records-in-audiences) in the FAQs below.
    -   To turn on **Import sync** for a Salesforce Opportunities import, your Accounts import and your Contacts import must both have **Import sync** turned on first. See [Why can't I turn on Import sync for my Salesforce Opportunities?](#why-cant-i-turn-on-import-sync-for-my-salesforce-opportunities) in the FAQs below.

**SOQL requirements for record subset imports**

SOQL queries for Audiences must be valid SELECT statements and must include `Id`, `SystemModstamp`, and `IsDeleted`. Clay uses these fields to handle incremental syncing and soft-delete detection. For Contact queries, also include `AccountId`; for Lead queries, also include `ConvertedContactId`. The AI query generator includes these fields automatically.

**Sub-selects (semi-joins) in `WHERE` clauses are supported.** A Salesforce record subset query can filter with a sub-select such as `IN (SELECT ...)` or `NOT IN (SELECT ...)`, for example `WHERE Type = 'Dealer' AND Id NOT IN (SELECT AccountId FROM Contact)` to import accounts that have no contacts. Clay runs your query as written for the initial full import and the weekly full sync. For incremental syncs, Clay adds a `SystemModstamp > <last sync time>` condition to your `WHERE` clause so only records changed since the last sync are fetched.

**Importing a Salesforce record subset with SOQL**

Available on **Growth and Enterprise plans**. When setting up a Salesforce import in Audiences, each object type offers a **Record selection** step with two options:

-   **All records** — imports every record of the selected Salesforce object type.
-   **Record subset** — uses a custom SOQL query to import only the records that match specific criteria.

Record subsets let you bring exactly the Salesforce data you need without importing your entire CRM. This is especially useful when you have privacy, compliance, or data-ownership requirements that make an all-or-nothing import impractical.

**To set up a SOQL-filtered record subset:**

1.  In the Salesforce import setup, select the object type (People, Accounts, Leads, or Opportunities).
2.  Under **Record selection**, choose **Record subset**.
3.  Enter a **Subset name** — this label identifies the import in your Audiences sidebar.
4.  Enter a SOQL `SELECT` query. The query must:
    -   Use explicitly named fields (no `SELECT *`).
    -   Include operational sync fields: `Id`, `SystemModstamp`, and `IsDeleted`. Contacts and Opportunities also require `AccountId`; Leads also require `ConvertedContactId`.
5.  (Optional) Click **Generate with AI** to write a SOQL query from a plain-language description.
6.  Click **Preview** to verify the query returns the expected records, then save.

You can add multiple SOQL subsets per object type to bring in distinct groups of records from the same Salesforce org. Each subset syncs on the standard Audiences schedule — 15-minute incremental syncs on Enterprise plans, plus a weekly full sync.

**Sync timing and behavior**

**API method:** Audiences uses different Salesforce API methods depending on the sync operation. The initial full import and weekly full re-sync use Salesforce's **Bulk API 2.0**, which runs under a separate daily quota from your standard Salesforce REST API — Enterprise Salesforce orgs typically have very high Bulk API limits, so the full sync rarely constrains your available API capacity. Full syncs process records in batches of approximately 50,000 per API call. The **15-minute incremental sync** uses Salesforce's **standard REST API** to query only records changed since the last sync. Export from Audiences back to Salesforce also uses Bulk API 2.0.

Clay pulls data from Salesforce on two schedules:

-   **Incremental sync:** Runs every **15 minutes** on Enterprise plans, or once **daily** on Growth plans. Retrieves records whose `SystemModstamp` has changed since the last sync. Any modification to a Salesforce record — user edits, workflow updates, or integration changes — updates `SystemModstamp` and triggers the record to be re-synced. There is no field-level filtering; when a record is picked up, Clay reads all of the record's fields from Salesforce — including fields you haven't mapped yet — and syncs its mapped fields into your audience.
-   **Full sync (every 7 days):** Re-reads all records from Salesforce. Catches anything the incremental sync may miss and reconciles hard-deleted records.

**Formula and calculated fields:** Salesforce formula and calculated fields do not update `SystemModstamp` when they recalculate. Changes to these fields are not captured during incremental syncs — they appear in Audiences only after the next weekly full sync.

**Deleted records:** How quickly a Salesforce deletion is reflected in Audiences depends on the deletion type:

-   **Soft-deleted records** (records moved to the Salesforce Recycle Bin, still queryable with IsDeleted=true): Picked up by the **15-minute incremental sync** and marked **Deleted in source** in your audience within that cycle.
-   **Hard-deleted records** (records permanently purged from Salesforce, no longer queryable): Not visible to the incremental sync. Clay marks these **Deleted in source** during the next **weekly full sync**.

In both cases, the record is not removed from Audiences — it persists with **Deleted in source** status, which you can filter on in any segment to exclude it from your active audiences. If a Salesforce record is deleted and recreated (assigning it a new Salesforce ID), it will temporarily appear as a duplicate entry until the next weekly full sync resolves it. There is no self-serve option to trigger an early full sync — contact Clay support if you need an expedited cleanup. To remove records deleted in Salesforce from your Audience, see [Records I deleted in Salesforce are still in my Audience — how do I remove them?](#records-i-deleted-in-salesforce-are-still-in-my-audience--how-do-i-remove-them) in the FAQs below.

**Salesforce activities:** To import Salesforce Tasks and Events associated with your Accounts, go to your Salesforce source settings, select `Accounts`, and enable the **Also import activities (tasks and events) associated with these accounts** toggle. Accounts are associated automatically in the background. The Activity tab on each record's detail view then shows Salesforce Tasks and Events alongside other connected activity sources (for example, Gong calls or email sequence activity). Each entry displays the activity type (Task or Event), title, and timestamp. This toggle is only available for Accounts — there is no equivalent option for Contacts, Leads, or the People object. Even if your Salesforce CRM has Tasks or Events associated with contacts or leads, those activities will not appear in the People Activity tab in Audiences. Audiences links each Salesforce Task and Event to a company using the Account on the Task or Event (`AccountId`) only — not the contact or lead it's related to (`WhoId`). A Salesforce Task or Event with no Account, such as one logged only against a lead, isn't shown on any company or person in Audiences.

**Which Salesforce Task and Event fields Audiences imports:** When **Import activities** is enabled on a Salesforce Accounts import, Clay Audiences imports Salesforce Tasks and Events with a fixed set of fields. You can't add or change these fields — there is no field mapping for Salesforce Tasks or Events in Audiences.

-   **Tasks:** Subject, Type, Subtype (`TaskSubtype`), Status, and Priority, plus Title, Created at, and Updated at.
-   **Events:** Subject, Type, Subtype (`EventSubtype`), and Location, plus Title, Created at, and Updated at.

Other Salesforce Task and Event fields — including the Task `Description` field that holds the email body of a logged email — are not shown in Audiences. For example, a logged email appears in the account's Activity tab with its subject as the title, but not the text of the email. Adding the field to your Accounts field mapping won't bring it in either: Account field mappings only write company fields, not activity fields. To read the full content of a Task, such as the body of an email, open the Task in Salesforce.

**Choosing which Salesforce Tasks and Events sync:** Salesforce Tasks and Events aren't listed as objects when you click **Add records** — the Salesforce object options are Accounts, Contacts, Leads, Opportunities, and Custom Objects — because Tasks and Events come into Audiences through the **Import activities** toggle on a Salesforce Accounts import, not as their own import. There is no separate filter for which Salesforce Tasks and Events sync. The Accounts import that has **Import activities** turned on decides which Tasks and Events Audiences brings in:

-   **Accounts import set to All records:** Audiences reads all Tasks and Events in your Salesforce org and shows each one on the company that matches its Account.
-   **Accounts record subset (SOQL) import:** Audiences pulls only the Tasks and Events whose Account (`AccountId`) is one of the accounts returned by that import's SOQL query. To narrow which Tasks and Events sync, narrow the accounts in the SOQL query.

#### Importing a record subset using SOQL

**Available on Enterprise plans.** If you don't need to import your entire Salesforce org — or if privacy, compliance, or data-ownership requirements make an all-or-nothing CRM import a non-starter — you can use a SOQL query to bring only a specific subset of records into Audiences.

A record subset import works alongside any standard Salesforce import. You can add multiple named subsets for the same object type, each with its own SOQL query, and they sync independently.

**To add a record subset import:**

1.  On the `Sources` tab, click `Add source` → `Salesforce`.
2.  Select the Salesforce **object type** you want to import (Contact, Account, Lead, or Opportunity).
3.  Under **Record selection**, select **Record subset** instead of **All records**.
4.  Enter a **Subset name** — for example, `US Enterprise Accounts`. This appears as the source label in Settings and in your Sources list.
5.  Write a **SOQL query** that filters to the records you want. Your query must include `Id`, `SystemModstamp`, and `IsDeleted` so Clay can track changes and deletions. Example:
    ```
    SELECT Id, Name, Industry, BillingCountry, AnnualRevenue, SystemModstamp, IsDeleted
    FROM Account
    WHERE BillingCountry = 'US' AND AnnualRevenue > 1000000
    ```
    -   To generate a query from a plain-language description, click **Generate with AI** and describe what you need (for example, "US accounts with annual revenue over $1M"). Clay drafts the SOQL for you — review and adjust the result before continuing.
    -   Click **Preview** to verify a sample of matching records before saving.
6.  Map the SOQL fields to Audience columns.
7.  Click **Save** to activate the import.

**Multiple subsets:** You can add more than one record subset for the same Salesforce object type. Each appears as a separate named entry under your Salesforce source in Settings and syncs independently.

**Sync timing:** SOQL record subset imports follow the same schedule as standard Salesforce imports — incremental sync every 15 minutes on Enterprise plans, plus a full sync every 7 days. Clay uses the `SystemModstamp` field to detect which records changed since the last sync.

### Importing from HubSpot

**Note:** Each HubSpot object is set up as its own import, and one connection can hold several, including list imports. Clay lists every import you add in the HubSpot source settings, where you can open or remove any of them.

1.  Open **All People** or **All Companies** → **Sources** → **Add source**, select your [**HubSpot integration**](https://university.clay.com/docs/hubspot-integration-overview), then choose your account under `Select HubSpot account`.
2.  Click `Connect`, or `Add records` if the account is already connected to Audiences. Either one opens the `Add records from HubSpot` wizard.
3.  Choose the `Object type` — `Companies`, `Contacts`, or `Deals` — and select `All records` under `Record selection`.
    -   Deal data is associated with both your Companies and People records. In a Companies audience, you can filter by deal attributes. In a People audience, only contacts directly linked to a deal via HubSpot contact associations appear when you filter on deal attributes — not all contacts at the company that owns the deal.
4.  Click `Continue`. Clay saves the import and opens its settings, with `Import sync` turned on.
5.  Next to `Import record matching`, click `Set up` and choose whether Clay combines these HubSpot records with matching records from your other sources. See **Import record matching** under [Entity resolution and deduplication](#entity-resolution-and-deduplication).
6.  Map your Audiences fields to HubSpot fields — only fields you map here will appear as columns and filter options in your Audience. Click `Auto-map` to match them automatically, or `Add mapping` to add a row yourself.
7.  Click `Save and review`, then `Confirm` to start the import.
8.  Repeat the wizard for each additional object you want in Audiences.

**Note: HubSpot is currently import-only.** Clay imports HubSpot records and enriches them in your Audience, but the HubSpot source doesn't natively write enriched data or segment membership back to HubSpot. Salesforce is the only native write-back destination. To send Audiences data to HubSpot, use a workflow export — see [How do I write enriched data back to HubSpot from Audiences?](#how-do-i-write-enriched-data-back-to-hubspot-from-audiences) in the FAQs below.

**Troubleshooting — "Export permission required":** If the HubSpot account you select is missing the **Export CRM data** permission, Clay displays a warning and disables the Connect button. Click **Re-authorize HubSpot** in the warning to reconnect your account with the required permission enabled, then continue setup.

**Sync timing and behavior**

HubSpot data sync in Audiences is currently in open beta — contact your Growth Strategist to enable it for your workspace.

Clay syncs data from HubSpot automatically on the following schedules:

-   **Incremental sync:** Runs every **15 minutes** on Enterprise workspaces, or **once daily** on Growth workspaces. Picks up new and changed HubSpot records since the last sync.
-   **Full sync (every 7 days):** Re-reads all records from HubSpot and reconciles deleted records — catching anything the incremental sync may have missed.

**Deleted records:** When a HubSpot record is deleted, Clay does not automatically remove it from Audiences. After the next full sync (within 7 days), the record remains in your Audience marked **Deleted in source** — it is not hard-deleted. You can filter on **Deleted in source** in any segment to exclude these records from your active audiences and enrichment workflows.

**Merged records:** When HubSpot merges two companies (or contacts), the original record ID becomes invalid while the surviving record gets a new ID. Clay does not automatically remap the old HubSpot ID to the surviving record — rows still referencing the old ID may return "record not found" errors in enrichment or update actions. To prevent these errors, add a run condition to any HubSpot enrichment or update workflow that skips records where the sync status is **Deleted in source** or where the HubSpot record ID is blank.

To clean up records marked **Deleted in source**, see [How do I handle deleted or merged HubSpot records in Audiences?](#how-do-i-handle-deleted-or-merged-hubspot-records-in-audiences) in the FAQs below.

**Record scope:** For each object type, you can import **All records** or a single **HubSpot list**. To bring in only the contacts, companies, or deals in one of your HubSpot lists, see [Importing a HubSpot list](#importing-a-hubspot-list) below. If your HubSpot has more records than your plan's limit (250,000 for Growth; 25,000,000 for Enterprise), see [My HubSpot has more records than my plan limit — how do I limit what gets imported?](#my-hubspot-has-more-records-than-my-plan-limit--how-do-i-limit-whats-imported) in the FAQs below.

**Write-back to HubSpot:** Unlike Salesforce, the HubSpot source in Audiences does not include per-field export rules or a scheduled export toggle — there is no write-back configuration in the HubSpot source settings panel. To push enriched data from Audiences to HubSpot, use a workflow with a HubSpot action — see [How do I write enriched data back to HubSpot from Audiences?](#how-do-i-write-enriched-data-back-to-hubspot-from-audiences) in the FAQs below.

#### Importing a HubSpot list

**Plan availability:** Importing a HubSpot list into Audiences is available on **Growth** and **Enterprise** plans. Other plans can't connect HubSpot or other integrations as an Audiences source.

Instead of importing every record for an object type, you can import a single HubSpot list — the contacts, companies, or deals you've already grouped in HubSpot. Only the members of that HubSpot list are brought into Audiences, and Clay keeps the HubSpot list import up to date with recurring automatic syncs. You can pick any HubSpot list, including static lists and active (dynamic) lists.

**To import a HubSpot list into Audiences:**

1.  Click `Add data` → `Add Source` → select your [**HubSpot integration**](https://university.clay.com/docs/hubspot-integration-overview).
2.  Select your HubSpot account and click `Connect`. If the account is already connected, click `Add records`.
    -   Your HubSpot connection needs the `crm.lists.read` scope to import lists. If it's missing, Clay shows an **Export permission required** warning and disables the button. Click **Re-authorize HubSpot** in the warning to reconnect the account with CRM export and list read permissions, then continue.
3.  Choose the object type to import: **Contacts**, **Companies**, or **Deals**.
4.  Under record selection, choose **HubSpot list** ("Import one CRM list") instead of **All records**.
5.  In the `HubSpot list` field, type to search your lists by name and select the list you want. Clay shows a preview of records from the list as soon as you select it.
6.  Click `Continue`, then map the HubSpot fields you want in Audiences and click **Save and review**.

**HubSpot list sync timing:** After setup, Clay syncs your HubSpot list automatically every **12 hours** on Enterprise plans and every **24 hours** on Growth plans. There is no manual **Sync now** button for a HubSpot list import — changes to the list in HubSpot come in on the next scheduled sync.

**Replacing the HubSpot list:** If you edit an existing HubSpot list import and pick a different list, Clay asks you to confirm with **Replace list**. Replacing the HubSpot list stops the old list's sync and removes its field mappings. Records already imported stay in Audiences but no longer sync from the old list. Set up field mappings for the new list on the next screen to start syncing it — leaving that screen without saving doesn't restore the old sync.

### Importing from Microsoft Dynamics 365

You can import Microsoft Dynamics 365 **Accounts**, **Contacts**, **Leads**, and **Opportunities** into Audiences. For each Dynamics 365 object, you choose whether to import every record or only the records in one Dynamics 365 view.

**Before you start:** Connect a Dynamics 365 account to Clay. See [Microsoft Dynamics 365 CRM integration overview](microsoft-dynamics-365-crm-integration-overview.md) for connection steps.

**To import Microsoft Dynamics 365 records into Audiences:**

1.  Open **All People** or **All Companies** → **Sources** → **Add source**, select Microsoft Dynamics 365, and choose your connected Dynamics 365 account. The `Add records from Dynamics 365` wizard opens.
2.  Choose the object type: Accounts, Contacts, Leads, or Opportunities.
3.  Under `Record selection`, choose one of the following:
    -   **All records** imports every record of the selected Dynamics 365 object type.
    -   **Microsoft Dynamics 365 View** ("Import one CRM view") imports only the records in one Dynamics 365 view. In the `Microsoft Dynamics 365 View` field, search your views by name and select the view you want. For example, if your sales team already has a Dynamics 365 view of Northeast target accounts, select that view to import and enrich just those accounts.
4.  Map your Dynamics 365 fields to Audiences fields, then save to start the import.
5.  Repeat for each additional Dynamics 365 object or view you want in Audiences.

**Which Dynamics 365 views you can import:** The Microsoft Dynamics 365 View option supports **active public system views** only. Personal (saved user) views in Dynamics 365 can't be used as an Audiences import. If you pick a view that isn't an active public system view, Clay shows "Select an active public system view for this object." To import records from a personal view, ask a Dynamics 365 admin to create an equivalent public system view.

**"All records are already added":** If an object already has an **All records** import, the All records option is disabled for that object. Clay shows a tooltip such as "All Account records are already added." You can still add Dynamics 365 view imports for that object.

**Dynamics 365 sync timing:** Both All records and view imports sync automatically. After the initial full import finishes, Clay syncs the import on a recurring schedule, so new Dynamics 365 records, including records that newly match your view, come into Audiences without manual re-imports. How often the sync runs depends on your plan.

To control how Dynamics 365 records combine with records from your other sources, see **Import record matching** under [Entity resolution and deduplication](#entity-resolution-and-deduplication).

### Importing from Snowflake

1.  On the `Sources` tab, click `Add source` → `Snowflake`.
2.  Enter your connection details and SQL query.
    -   Click `Test` to preview your data before continuing.
3.  Confirm the preview looks correct, then click `Continue`.
4.  Define the `Unique Identifier`:
    -   For People: `email` or `user_id`.
    -   For Companies: `company_id` or `domain`.
5.  (Optional) Configure a `Timestamp Field` for incremental syncing:
    -   With a timestamp: Clay imports rows whose timestamp is later than the start of the last successful sync.
    -   Without a timestamp: Clay compares query results to detect changes.
6.  Map your Snowflake columns to Audience fields.
7.  Review and click `Confirm` — Clay begins importing immediately.
8.  Monitor the import. If records don't appear immediately, refresh the page to see the latest count.

**Sync timing and behavior**

Clay syncs data from Snowflake on the following schedules:

-   **Incremental sync:** With a `Timestamp Field`, the default cadence is every **15 minutes** on Enterprise plans or once **daily** on Growth plans. Without one, the default is every **12 hours** on Enterprise plans or once **daily** on Growth plans. See [how the timestamp cutoff affects late-arriving rows](snowflake-integration.md#why-did-incremental-sync-skip-a-late-arriving-snowflake-row).
-   **Full sync (every 7 days):** Re-reads all records and reconciles deleted records — catching anything the incremental sync may have missed.

**Manual sync and "Last import sync":** There is no **Sync now** button for a Snowflake import in Audiences — new and changed rows come in on the schedule above. The **Last import sync** time on the Snowflake source page shows when the most recent successful sync run finished. If you added a new column to your Snowflake field mapping and the data isn't showing up yet, see [I added a new Snowflake column to my mapping — when will the data sync in?](#i-added-a-new-snowflake-column-to-my-mapping--when-will-the-data-sync-in) below.

**Deleted records:** When a record is no longer returned by your Snowflake import query — either because it was physically removed from the underlying Snowflake table, or because you updated your SQL to exclude it — Clay marks the record's Snowflake source association as **Deleted in source** during the next full sync. The audience record itself is **not removed**. To clean up these records, see [How do I archive records that no longer match my Snowflake import query?](#how-do-i-archive-records-that-no-longer-match-my-snowflake-import-query) below.

### Importing from Google BigQuery

**Note:** Google BigQuery import is currently in early access — contact your Growth Strategist to enable it for your workspace.

1.  On the `Sources` tab, click `Add source` → [**Google BigQuery**](https://university.clay.com/docs/google-bigquery-integration).
    -   If you haven't connected BigQuery yet, click `+ Add account` and upload your service account JSON key file. See the [Google BigQuery integration](https://university.clay.com/docs/google-bigquery-integration) for setup instructions.
2.  Enter a SQL `SELECT` query to define which records to import (for example, `SELECT * FROM \`project.dataset.table\` WHERE created_at > "2024-01-01"`).
    -   Click `Test` to preview your data before continuing.
3.  Confirm the preview looks correct, then click `Continue`.
4.  Define the `Unique Identifier`:
    -   For People: `email` or `user_id`.
    -   For Companies: `company_id` or `domain`.
5.  (Optional) Configure a `Timestamp Field` for incremental syncing:
    -   With a timestamp: syncs run every **15 minutes** on Enterprise plans (once **daily** on Growth plans) and only import new/changed records.
    -   Without a timestamp: syncs run every **12 hours** on Enterprise plans (once **daily** on Growth plans).
6.  Map your BigQuery columns to Audience fields.
7.  Review and click `Confirm` — Clay begins importing immediately.

**Sync timing and behavior**

Clay syncs data from Google BigQuery on the following schedules:

-   **Incremental sync:** When a `Timestamp Field` is configured, runs every **15 minutes** on Enterprise plans or once **daily** on Growth plans, importing only rows whose timestamp changed since the last sync. Without a timestamp field, the sync runs every **12 hours** on Enterprise plans or once **daily** on Growth plans.
-   **Full sync (every 7 days):** Re-reads all records and reconciles deleted records — catching anything the incremental sync may have missed.

### Importing from people and companies search

1.  On the **Sources** tab, click **Add source**, then choose **Find people** in People or **Find companies** in Companies. Set your search filters.
2.  Review your search results and choose **Save to Audiences**. Depending on where you start the search, the button may be labeled **Save to People** or **Save to Companies**.
3.  Review the workflow details and click **Create**. Clay opens the workflow on its **Write to Audiences** node.
4.  (Optional) Add enrichment steps ahead of the **Write to Audiences** node. They run on each record before it's saved, so records arrive in Audiences already enriched.
5.  Review the destination and field mappings, then click **Publish**. To write the results on the first publish, select **Run workflow after publishing** and click **Publish and run**. The search starts with no schedule.

To capture additional search fields, review the **Write to Audiences** mappings and create any custom Audience fields you need. See [How do I create a custom Audience field that isn't tied to Salesforce?](#how-do-i-create-a-custom-audience-field-that-isnt-tied-to-salesforce).

**For existing live-search sources:** Search imports only populate field values for companies or people that are **new** to your Audience. Records already in your Audience from Salesforce, Snowflake, or another higher-priority source keep their existing field values — Clay's search data has lower precedence and will not overwrite them. To populate or update a field (such as Industry) on records that already exist in your Audience, bring the search results into a Clay table and use the `Create or update Audiences record` action to push those values to matching records.

**Excluding people (or companies) from your search**

The search setup includes an **Excluded people** panel (or **Excluded companies** for a Find Companies search) where you can specify up to 3 audiences to suppress from the results. Clay filters out any result that matches a record in your exclusion audience before importing.

**Exclusions match by LinkedIn URL or email only** — not by job title, name, or other fields. If a record in your exclusion audience has neither a LinkedIn URL nor an email, Clay cannot resolve it to a Clay person profile and that record will not be excluded from the search results. For example, an exclusion audience of "all Salesforce contacts with a title" will only suppress contacts who have a matching LinkedIn URL or email on their record in the exclusion audience.

**Exclusions operate within Clay only.** The exclusion prevents matching records from being imported into your Audience — it does not affect CRM write-back. When Clay exports enriched records to Salesforce or another CRM, whether a duplicate is created is determined by your CRM's own deduplication and upsert rules, not by the Clay exclusion. To prevent duplicate records in Salesforce, configure matching and deduplication rules in Salesforce directly.

### Importing from CSV

You can import a CSV file of people or companies directly into Audiences as a one-time import. You do not need to create a Clay table first.

1.  Open **All People** or **All Companies** → **Sources** → **Add source**, then select **CSV file**.
2.  Name your import, select whether you're importing **People** or **Companies**, and upload your CSV file.
3.  On the mapping screen, set the **Unique identifier** — the CSV column that uniquely identifies each record (such as email for People or domain for Companies). This determines whether an incoming row updates an existing record or creates a new one.
    -   On a people import, a **Company association** setting appears as an optional field. It shows a fixed **Company ID** label next to a column picker — select the CSV column that holds each person's company identifier. The value must match the **Unique identifier** value used for that company when it was imported into Audiences (for example, the value from the column you chose as the Unique identifier in your Companies CSV import). It is not the Clay company ID shown on the company record. See [Why isn't my person linked to their company after a CSV import?](#why-isnt-my-person-linked-to-their-company-after-a-csv-import).
4.  Map your remaining CSV columns to Audience fields. Click **Auto-map** to automatically suggest mappings based on column names, or **Add mapping** to add a row and configure it manually.
5.  Click **Import** to complete the import.

CSV imports are one-time — they do not re-sync automatically. To update your Audience with new CSV data, repeat the import process with an updated file.

**CSV records go into your overall audience, not into a segment.** Even if you start the upload while viewing a segment, the records are added to **All People** or **All Companies**. They appear in every segment whose filters they match, including segments with no filters. To keep an uploaded list in its own segment, filter the segment on **Sources** and select the CSV import. See [Why did my uploaded list show up in the wrong segment (or in every segment)?](#why-did-my-uploaded-list-show-up-in-the-wrong-segment-or-in-every-segment) in the FAQs below.

**To add columns or correct values on records you already imported from a CSV:** Start a new CSV import and set the same **Unique identifier** column, with the same values, that you used in the original import. Matching rows update the existing records instead of creating duplicates, so you don't need to archive the old records first. Don't archive records before you re-import them: Audiences skips CSV rows that match archived records. See [How do I add columns to or update records from a CSV import?](#how-do-i-add-columns-to-or-update-records-from-a-csv-import) in the FAQs below.

**Note:** CSV source entries remain listed in the Sources tab after import. There is no self-serve option to remove or disconnect a CSV source listing, and the source name cannot be changed after the import is set up — both are retained for filtering and audit purposes.

### Sending data from Clay table

You can also send contacts from any existing Clay table directly to your Audience:

1.  Open any table with contacts you want to save to your Audience.
2.  Click `Continue` at the bottom of the table.
3.  Select `Save to People` or `Save to Companies` depending on the record type.
4.  Map your table columns to Audience fields in the field mapping step. Click **Auto-map** to automatically suggest mappings based on column names — Clay matches existing Audience fields and creates new ones where necessary.

Records saved from tables are automatically deduplicated and merged with your existing audience data.

**Starting from Audiences instead:** you can also pull a table in from the `Sources` tab.

1.  On the `Sources` tab, click `Add source` → `Clay table`.
2.  On `Select a Clay table`, enter a `Source name` and choose the `Audience type` (People or Companies), then pick the `People table` or `Companies table` and the `View` holding the records you want.
3.  Click `Next`, then map your columns on `Field mapping` — `Clay People` or `Clay Companies` against `Table columns`.
4.  Click `Import`.

**To add enriched data to existing Audience records:** If you enriched companies or people in a Clay table — for example, adding website traffic, technographic data, or any other enrichment — and want those values to appear on records already in your Audience, use `Create or update Audiences record` (available on Launch, Growth, and Enterprise plans) as an action column in the table instead. In the table, click `Add enrichment` and search for `Create or update Audiences record` — it creates a new record in Audiences if no match is found, or updates the matching record's fields if one is found. See [Using Audiences from a Clay table](#adding-enrichments) below for the full list of table ↔ Audience actions.

### Understanding source import statuses

Each source listed on the **Sources** tab of **All People** or **All Companies** shows an **Import status** badge. The status tells you whether records are actively flowing from that source into Audiences.

**For CRM and data warehouse sources** (Salesforce, HubSpot, Snowflake, BigQuery, Databricks):

| Status | Meaning |
|--------|---------|
| **Sync on** | The source is actively syncing. New and updated records flow into Audiences on the standard sync schedule — every 15 minutes on Enterprise plans, or once daily on Growth plans. |
| **Sync off** | Syncing is paused. New and updated records from this source will not flow into Audiences until sync is turned back on. Records already imported remain in Audiences. |
| **Syncing** | An import run is actively in progress right now. |
| **Not syncing** | The last sync attempt returned an error. Check your connection settings and try reconnecting the source. |
| **Paused** | Clay has temporarily paused the Salesforce sync because your Salesforce account has reached 90% of its daily API request quota. Clay resumes the sync automatically once usage drops back below that threshold. See [Why is my Salesforce sync paused because of API limits?](#why-is-my-salesforce-sync-paused-because-of-api-limits-is-there-a-workaround) |
| **Incomplete** | Field mapping has not been configured for this source yet. Open the source settings to complete setup before records can sync. |

To turn sync on or off for a source, open its settings by clicking the **⋮** menu next to the source row and selecting **Settings**, then toggle the **Import sync** switch.

**For existing sources with live search:**

| Status | Meaning |
|--------|---------|
| **On** | The live search is enabled. Clay re-runs the search once per day and adds any new matching contacts or companies to Audiences. |
| **Importing** | A live search run is in progress right now. |
| **Error** | The last live search run failed. |
| **Off** | The live search is paused. No new results are added until you turn it back on. Contacts already imported remain in Audiences. |

**Live search runs on a daily cadence, independently of any signal cadence.** If your audience has a signal that runs on a monthly schedule, the Find People or Find Companies search still re-runs once per day. To get a point-in-time result instead of continuously growing results, turn live search off: click the **⋮** menu next to the search source in the audience sidebar, or go to the **Sources** tab of **All People** or **All Companies**, click **⋮** next to the source row, and select **Turn live search off**. Contacts already imported remain in your audience — only new daily additions stop.

### Entity resolution and deduplication

Audiences uses two systems to prevent duplicate records:

**Entity Resolution (automatic)**

Entity Resolution runs continuously in the background. It matches records by identifier strength:

-   **For People:** LinkedIn URL → Email → Probabilistic matching (name + company + location + role)
-   **For Companies:** LinkedIn URL → Domain → Probabilistic matching (name + location + industry)

When a match is found, records merge into a single unified record in Audiences. **Deduplication happens in Clay only** — Audiences does not merge or alter records in your connected Salesforce org.

Records need a high-confidence identifier to match. Auto-enrichment adds `LinkedIn URL` and `CPJ ID` at no cost to improve matching.

**Import record matching**

**Import record matching** deduplicates records at ingestion time by checking whether a specific alias field (such as email, professional network URL, or domain) matches across your import sources. Import record matching appears in the import settings for Salesforce (Accounts, Contacts, and Leads), HubSpot, Dynamics 365, Snowflake, BigQuery, Databricks, Redshift, CSV, and Clay table imports.

**Example:** If you're importing contacts from both HubSpot and Snowflake, setting `Email` as your alias field ensures that a single People record in your Audiences reflects data from both sources — rather than creating two separate records for the same person.

To configure:

1. In your import settings, find `Import record matching` and click `Set up`. The **Import record matching for Companies** (or **for People**) dialog opens.
2. Choose one of the two options:
    -   **Match existing records (Recommended)** — choose a shared field to identify records that represent the same company or person. Records without a match are added separately.
    -   **Import without matching** — skip the check. Records representing the same company or person may be added as separate records.
3. If you chose **Match existing records**, under `When`, choose an **alias field** — typically `Domain` for Companies or `Email` for People (additional options include professional network URL, phone number, and others).
4. Under `In`, map the alias field to the corresponding field in each connected source. The `Equals` (**Same value**) and `Then` (**Merge record**) rows are fixed.
5. Click `Done`, then save your import settings.

When a new record arrives, Audiences checks whether the alias value already exists. If it does, the new data is merged with the existing record instead of creating a duplicate.

You can configure one alias field per entity type (one for People, one for Companies). Import record matching runs when each record is first imported — later updates to a record don't trigger matching again, and records already in Audiences are not retroactively merged.

**What happens when a matching value is shared by more than 100 people?** If the alias field value on an incoming People record matches more than 100 active people in your Audience — for example, a shared office switchboard phone number used as the alias field — Clay skips that record. The record isn't created, isn't merged, and doesn't update any of the matching people. Values that match 100 or fewer people merge as described above, and deleted records don't count toward the 100. Clay doesn't show a separate message for a skipped record. To keep these records, choose an alias field that's unique to each person, such as `Email`. This limit applies to People records only; Companies matching is unchanged.

**Why do I see "Choose how to match records before saving." in my import settings?**

When **Import sync** is turned on for an Audiences import, you must choose an Import record matching option before you can save the import settings. If you haven't made a choice yet, Clay shows **"Choose how to match records before saving."** under `Import record matching` and next to the **Save and review** button. This applies to any change you save — for example, adding new field mappings to an existing import — not only to new imports. The message isn't caused by the fields you just mapped.

To clear the message:

1. Click `Set up` next to `Import record matching`.
2. Choose **Match existing records (Recommended)** and select an alias field (for example, `Domain` for Companies), or choose **Import without matching** to import without the check — the same as imports that had no matching configured before.
3. Click `Done`, then click **Save and review**.

Imports with **Import sync** turned off don't require an Import record matching choice.

**Unique Identifier vs. alias field (Snowflake and BigQuery imports)**

When setting up a Snowflake or BigQuery import, you also define a `Unique Identifier` — a field that must be completely unique and non-null across your dataset (for example, `domain` or `work_email_domain` for companies; `email` for people). Clay uses this to determine whether an incoming row should create a new Audiences record or update an existing one. This is distinct from the alias field used in import record matching: the Unique Identifier governs record creation and updates within a single source, while the alias field controls how Clay joins records across multiple sources.

**Other deduplication behaviors**

-   **Cross-source deduplication** — merge the same person from multiple sources.
-   **Whitespace detection** — when importing from a Find People or Find Companies search, or saving results from a Clay table to your Audience, records that already exist in All People or All Companies are automatically excluded from the merge. The draft shows a banner with the count of excluded records, and clicking **All people** or **All companies** will only add net-new records. For Companies, exclusion matches on Clay's internal company identifier (CPJ ID). Existing Audience records need entity resolution to have completed — records missing a recognized domain or professional network URL may not yet have been assigned a CPJ ID, which can cause them to slip through as apparent duplicates. Ensuring your Companies audience records have accurate domains and professional network URLs helps entity resolution complete and improves deduplication coverage.
-   **Country-code domain variants** — Clay's entity matching normalizes domains by stripping subdomains and `www` prefixes, but does not automatically merge country-code TLD variants. A company at `swarovski.co.uk` and a company at `swarovski.com` are treated as separate entities by default — this reflects how many enterprises maintain distinct regional accounts. If a regional variant appears as net new in your search results and you want to exclude it, use the **Exclude companies** filter in your Find Companies source. See [Find Companies](find-companies.md) for how to set up exclusions.
-   **Secondary domains from your CRM** — Clay entity matching uses only the primary domain field mapped from your CRM source. If your CRM stores additional domains for a company (for example, HubSpot's secondary domain fields), those alternate domains are not imported into the Audiences company record and are not used for entity matching. A Find Companies search result for a secondary domain may appear as net new even if the same company exists in your audience under a different primary domain. To exclude known secondary domains from appearing as net new, add them to the **Exclude companies** filter in your Find Companies source.

Deduplication across sources is automatic. Within Salesforce, it uses SFDC IDs — org duplicates are imported as separate records. However, because entity resolution matches companies by domain, Salesforce Accounts that share the same domain can be merged into a single company record in Audiences — see [Why does a company in my Companies audience show the wrong Salesforce Account name, type, or owner?](#why-does-a-company-in-my-companies-audience-show-the-wrong-salesforce-account-name-type-or-owner).

**Record persistence when a source is removed**

When a record disappears from a source — for example, a row is deleted from a Clay table, or the table itself is removed — the corresponding Audience record is **not deleted**. Clay marks the record's association with that source as removed, but the record itself persists in Audiences. If the same record exists in multiple sources and disappears from one, it remains in Audiences as long as it is associated with at least one other source. Removing the entire source table does not remove those records from your Audience.

To remove a record from Audiences entirely, archive it manually — see [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience).

**Conflict resolution when sources provide different field values**

When two data sources write different values to the same field on an Audience record, Clay resolves the conflict using a fixed priority order. Higher-priority source types win; within the same priority tier, the most recently updated value wins. Blank (empty) values never overwrite an existing value, and each field is resolved independently — so one record can show the email from one source and the phone number from another.

| Priority | Source types |
|---|---|
| 1 (highest) | Create or update Audiences record, Bulk Enrichments |
| 2 | Salesforce (Account, Contact, Opportunity), HubSpot |
| 3 | Salesforce (Lead) |
| 4 | Snowflake, BigQuery |
| 5 | CSV |
| 6 (lowest) | Find Companies / Find People search |

There is an optional **CSV-first override** that, when enabled for a workspace, promotes CSV to priority tier 2 — above Salesforce and HubSpot but below Create or update Audiences record and Bulk Enrichments. Contact your Growth Strategist to enable it.

**When merging happens**

Merging two Audience records into one happens only at the time of a record upsert or import — not when an existing field is later updated with a matching value. For example, if one company record has a null domain and another has `mpsworks.com`, those two records are not automatically merged when a later enrichment fills the first record's domain with `mpsworks.com`. The two records stay separate. To merge them, re-import or re-upsert the record so that the matching identifier is present at ingestion time.

## Creating an audience

Audience segments filter people or companies already in your workspace. Creating a segment does not search Clay's database for new prospects. To discover new records, use **Find leads → People** or **Companies**, then import the results. See [Where to start a search](finding-companies-and-people-in-clay.md#where-to-start-a-search).

**Segment-edit permission required.** The create controls are shown only to users who can edit segments. If they are missing, ask a workspace admin to check your permissions.

To create a new audience segment:

1.  Open **People** or **Companies** in Audiences.
2.  Click the **+** control labeled **Create segment** in the Audiences sidebar.
3.  Add a **Filter** or **Filter group** to define which existing records belong in the segment. When editing filters on an existing list, **Create segment** also becomes available after valid filter changes, if you have segment-edit permission and are not editing a draft segment.
    -   **Filters** evaluate a single condition at a time. Top-level filters are joined with AND by default — a record must match every one. To switch, click the **`and`** connector between two top-level filters to change it to **`or`**. This changes the connector for all top-level filters at once, so a record then matches if it meets any one of them.
    -   **Filter groups** combine multiple conditions using their own AND/OR logic. Within a single filter group, all conditions share the same operator — all AND or all OR; changing the operator in the group header switches all conditions at once. To mix AND and OR, use a nested filter group. For example, to build `A AND B AND (C OR D)`: add A and B as top-level filters, click **`+ Filter group`**, then add C and D inside the group. Once the group contains two or more conditions, a small **`and`** button appears between them — click it to switch to **`or`**.
    -   **Filter limit:** An audience segment can have up to **15 top-level filters**, and each filter group can hold up to **15 conditions**. A filter group counts as one top-level filter, and you can't add a filter group inside another filter group. When you reach the limit, the add-filter button is disabled and shows "You can have up to 15 top-level filters at a time. Remove some filters to add more."

**Filtering by CRM and data warehouse properties:** All fields synced from your CRM (Salesforce, HubSpot) or data warehouse are available as filter options alongside Clay's built-in fields — you are not limited to Clay's native properties. When you click **+ Filter**, type the property name in the search box to find it. For example, to build a Companies segment of your existing customers, add a filter on the field in your CRM that tracks account type (such as **Account Type** in Salesforce) and set the value to `Customer`. Any field included in your import field mapping appears in the filter picker after the next sync completes. If a CRM field isn't showing up in the filter list, see [A Salesforce field isn't appearing in my audience filters — how do I add it?](#a-salesforce-field-isnt-appearing-in-my-audience-filters--how-do-i-add-it) in the FAQs below.

**Filtering People by Country ISO:** In a People audience, you can filter by **Country ISO**, a country code stored on the person record (for example, `US`). Country ISO isn't shown as a column in the People table or on the person's record details, but it's available when you click **+ Filter**. Not every person record has a Country ISO value, so a Country ISO filter only matches people whose record has one.

If a managed segment shows **Populated by** above its filters, click the workflow name to open the node that writes to that segment. If several workflows populate the segment, select one from the dropdown.

### Saving filter changes to a segment

Filter changes on an Audiences segment aren't saved automatically. When you add, edit, or remove a filter on a saved segment, a **Save filters** button appears next to **Filters**. Until you click **Save filters**, the segment keeps its last saved filters — anyone else opening the segment, and you after you come back, sees the last saved version.

-   Click **Save filters** to save the filter changes to the current segment.
-   Click the arrow next to **Save filters** and select **Create segment** to save the current filters as a new segment instead, leaving the original segment unchanged.
-   Select **Reset to last save** from the same menu to discard your filter changes.

If you try to leave Audiences or close or refresh the browser tab with unsaved filter changes, Clay shows an **Unsaved filter changes** prompt — click **Keep editing** to go back and save, or **Discard changes** to leave. Moving between views inside Audiences (for example, to the **Archived** view) doesn't show this prompt — your unsaved filter changes stay in place for that browser session and reappear when you return to the segment, but they still aren't saved until you click **Save filters**. If you click **Discard changes** or close or refresh the tab, unsaved filter changes are lost and can't be recovered, because Clay never stored them.

### Filter operators by field type

The operators available when building a filter depend on the field's data type, shown by the icon next to the field name:

-   **Text fields (T icon)** — support text-matching operators. To match multiple values at once, use **`contains any of`** and enter each value — up to 10 values per filter. For example, to include records where Industry is Health, Beauty, or Pets, set the filter to `Industry → contains any of → Health, Beauty, Pets`. If you enter more than 10 values, Clay shows "A maximum of 10 values will be accepted" and the filter can't be saved. When pasting values, separate them with commas — a comma-separated paste is split into one value per item, but a list with one value per line (for example, copied from a spreadsheet or Salesforce report column) is added as a single value and won't match any records. `contains any of` is a case-insensitive partial match: a record matches if its field value contains any of the entered values anywhere in the text. To filter by a list longer than 10 values, see [How do I filter a segment by a long list of Salesforce Account IDs?](#how-do-i-filter-a-segment-by-a-long-list-of-salesforce-account-ids) in the FAQs below. A **`does not contain any of`** multi-value exclusion operator is not available. To exclude multiple values, add a separate **`doesn't contain`** filter for each value — top-level filters are joined with AND by default, so each additional condition narrows the results.
-   **Number fields (# icon)** — support comparison operators: **`>`** (greater than), **`<`** (less than), **`=`**, **`≥`** (greater than or equal to), **`≤`** (less than or equal to), **`is empty`**, and **`isn't empty`**. For example, `Employees → > → 500`.
-   **Date fields** — support time-based operators: **`within the last`**, **`not within the last`**, **`before`**, and **`after`**. For "within the last" and "not within the last," specify a number of days, weeks, or months as the lookback window. For example, `Created at → within the last → 30 days` targets records created in the past 30 days.
-   **Boolean (true/false) fields** — support **`is true`** and **`is false`** operators. To apply OR logic across two boolean conditions (for example, `field A is true OR field B is true`), add both filters inside a filter group and click the **`and`** connector between them to switch it to **`or`**.

#### How do I filter a segment by "greater than" or "less than" (for example, Annual revenue)?

A field that holds numbers, such as **Annual revenue**, may have been imported as text (shown by a **T** icon rather than **#**). A Text field only offers text operators in the segment filter (`=`, `≠`, `contains`, `doesn't contain`, `contains any of`, `starts with`, `ends with`, `is empty`, `isn't empty`). It does not offer greater than or less than. To filter the field by a numeric range, change the field's data type to **Number** in Data Hub:

1.  In the left sidebar of your People or Companies Audience, click **Data Hub**.
2.  On the **Fields** tab, click the field (for example, **Annual revenue**) to open the **Field details** panel.
3.  In the **Data type** dropdown, select **Number**.
4.  Click **Save**.

When you next add a filter on that field in a segment, the number operators (`>`, `<`, `=`, `≥`, `≤`, `is empty`, `isn't empty`) appear in the operator dropdown.

-   **Default Clay fields can't be retyped.** The data type of a default Clay field is locked. The Field details form is disabled and shows "This is a default Clay field. Only some settings can be edited."
-   **Existing text filters on the field stop working.** Segment filters that already use a text-only operator on the field, such as `contains` or `starts with`, can't be displayed or edited after you change the field to Number. Recreate them with a number operator.

### Filtering by current or former company

Audiences records how each person relates to each linked company. A person↔company link can be marked **Current** (Clay knows the person works there today) or **Former** (the person used to work there). A link with neither status is a known link with no current/former status. For how Clay sets these statuses, see [How does Audiences know whether a person's company is current or former?](#how-does-audiences-know-whether-a-persons-company-is-current-or-former).

You can use these statuses in two segment filters:

-   **Company name (People segments)** — when you add a **Company name** filter, choose which of the person's companies to match:
    -   **Any company** (default) — match any company linked to the person, whatever its status.
    -   **Current company** — match only people whose link to that company is marked Current.
    -   **Former company** — match only people whose link to that company is marked Former.

    The filter chip shows your choice, for example **Company name · Current**.
-   **Number of people (Companies segments)** — when you add a **Number of people** filter, choose which people to count:
    -   **All people** (default) — count every person linked to the company.
    -   **Current people** — count only people whose link to the company is marked Current.
    -   **Former people** — count only people whose link to the company is marked Former.

    For example, set **Number of people** to **Current people**, **≥**, `100` to find companies with at least 100 current people in your Audiences data.

People whose company link has no current/former status are matched only by **Any company** and counted only by **All people**.

### How does Audiences know whether a person's company is current or former?

Audiences sets the Current or Former status on a person↔company link automatically:

-   **Salesforce account changes** — when Salesforce moves a Contact to a different Account, the link to the old company is marked **Former** and the link to the new company becomes **Current**. The old link is kept, not deleted. If the Contact's Account is cleared without a new Account, the old link loses its status but isn't marked Former.
-   **Job Change signals** — when a **Job Change** signal fires for a person, the company they left is marked **Former** and the company they joined is marked **Current**. This applies only when Clay can match both the person and the companies to records in your Audiences. If your CRM (Salesforce, HubSpot, or Dynamics 365) already sets a status for that link, the CRM status takes priority over the Job Change signal.

**Primary company:** One current company can be the person's **primary company**, chosen from your connected sources — for example, the Salesforce Account on the Contact. A former company can't be primary.

**Where you see the statuses:**

-   **On a person's record**, companies are grouped into **Current** and **Former** sections, with the primary company listed first under Current. Companies with no current/former status appear in an **Other** section. If the person has no current company, the Current section shows **No current company**.
-   **On a company's People tab**, people are split into **Current**, **Former**, and **Known people** (people linked to the company with no current/former status). If no one at the company has a status yet, the tab shows a single **Known people** section.

### Excluding contacts from a specific source (suppression)

To build a segment of people who are **not** already in your CRM — for example, to select people already in Audiences who are not in your Salesforce import — use the **Origin source** filter with an exclusion operator:

1. Open **People** in Audiences and use the sidebar **+** control labeled **Create segment** (requires segment-edit permission).
2. Click **+ Filter** and search for **Origin source**.
3. Set the operator to **is not**.
4. Select the source whose contacts you want to suppress — for example, your Salesforce "All contacts" import.

Any contact whose primary source matches the selected source is excluded from this segment. As your CRM syncs on its regular schedule, contacts added to Salesforce automatically drop out of this segment on the next sync, keeping the suppression list current without any manual effort.

**Keep sync on to keep the suppression list current.** If the source's **Import status** shows **Sync off**, new contacts added to your CRM won't flow into Audiences and won't be suppressed from this segment. Make sure sync is enabled for the source you're using as a suppression list — see [Understanding source import statuses](#understanding-source-import-statuses) above.

### Saving a segment's column layout for everyone

You can reorder, show, and hide columns in an Audiences segment, then save that column layout so everyone in your workspace sees the same columns in that segment, across browsers and devices. Each segment keeps its own saved column layout, so changing the columns in one segment doesn't change the layout of any other segment.

To change and share a segment's column layout:

1.  Open the segment in **People** or **Companies** in Audiences.
2.  Click the **Columns** button in the toolbar above the records to open the columns menu.
3.  Drag columns to reorder them, or show or hide individual columns. You can also use **Show all columns**, **Hide all columns**, or **Reset to defaults**.
4.  Click **Save for everyone**. The button shows **Saving…** while Clay saves the layout. Everyone who opens the segment now sees the same column order and visibility.

**Unsaved column changes are only visible to you.** Until you click **Save for everyone**, the columns menu shows "Changes are only visible to you until you save them for everyone," and a blue dot appears next to the column count on the **Columns** button. To undo your unsaved column changes, click **Discard changes** in the same menu.

**Who can save a column layout:** Any workspace member who can view Audiences can click **Save for everyone** on a segment — saving a column layout doesn't require Admin or Editor access.

### Organizing segments with tags

You can tag Audiences segments to group them on the **Segments** page, which lists your segments under the **All**, **Created by me**, and **Drafts** tabs.

-   **To tag a segment:** open the segment row's actions menu and choose **Tag...**.
-   **To show only segments with certain tags:** click **Filters** → **Tags** and select the tags you want.

Tagging a segment requires permission to edit segments. Without it, **Tag...** is disabled and shows "You don't have permission to tag this resource." Segment tags aren't shown on the **Drafts** tab.

### Removing overlapping records between two segments or sources

If two of your segments are built from different sources (for example, two Find People searches) and some people appear in both, you can make one segment contain only the records unique to its own source. Use the **Sources** filter. It matches every source a record came from, and a person imported by two searches is a single record that lists both sources.

To keep only the people who came from Source 2 and not Source 1:

1. Open the segment in **People** (or **Companies**) and click **Filters**.
2. Click **+ Filter**, choose **Sources**, set the operator to **contains**, and select **Source 2**.
3. Click **+ Filter** again, choose **Sources**, set the operator to **doesn't contain**, and select **Source 1**.
4. Make sure the connector between the two filters reads **and**. Click it to switch between **and** and **or**.
5. Click **Save filters** to update the existing segment. If you're building a new view, the button reads **Create segment** instead.

The segment now excludes anyone who also appears in Source 1, so it contains only records unique to Source 2.

**Note: Why Audiences filters use text-based matching instead of structured categories.** If you are accustomed to filtering by Industry in Find Companies — which offers a dropdown of structured industry categories and subindustries to select from — the text-based filter in Audiences segments may feel limited. The two tools serve different purposes: Find Companies is built for prospecting discovery and uses a curated taxonomy of industry categories; Audiences segment filters are designed to quickly filter over data you have already imported (from your CRM, data warehouse, or saved searches) and must scale to millions of records, so they use text-based operators (`contains`, `does not contain`, `equals`, `starts with`) rather than enumerated category pickers. To build a company list using structured industry categories, use Find Companies first, then [save those results to your Audiences](#importing-from-people-and-companies-search). You can then use Audiences segment filters for ongoing segmentation based on CRM fields, enrichment data, and signals.

## Finding people from a Companies Audience

Once you have a Companies Audience segment, you can run a people search scoped strictly to the companies in that segment — without needing a separate company table.

**To find people from a Companies Audience segment:**

1.  Click **Companies** in the left sidebar and open the segment you want to search.
2.  Click the **⋮** (three-dot) menu at the top right of the audience view — or click the **⋮** menu next to the segment name in the sidebar.
3.  Select **Find people from this list**.
4.  In the setup panel, apply filters for job title, seniority, location, and experience.
5.  Click **Continue**. Clay searches for matching contacts at the companies currently in that segment.

The search is scoped to the exact companies in the segment at run time. After reviewing the results, choose **Save to Audiences** and [create and run the workflow](#importing-from-people-and-companies-search) to add the contacts to your People Audience. You can then run enrichment workflows (for example, to find work email or phone) and export them to an ad platform — see [Syncing audiences to ad platforms](#syncing-audiences-to-ad-platforms).

**Note:** **Find people from this list** is available only on Companies Audience segments — it does not appear on People Audience segments.

**Note:** **Find people from this list** does not appear in the **Enrich segment** workflow panel and cannot be added as an enrichment column. If you searched for it in the Enrich panel, that is expected — use the ⋮ menu on the Companies Audience segment as described above.

**Note:** You can also run a standalone **Find People** search from any workbook and set **Target companies** to a Companies Audience segment — the segment appears alongside Clay tables in the company picker, and the search is free. After reviewing the results, choose **Save to Audiences** to [write contacts through a workflow](#importing-from-people-and-companies-search), or choose the table destination to create a new Clay table. The main difference is that **Find people from this list** pre-scopes the search to the companies in the current segment, while standalone Find People requires you to set the Target companies filter yourself. **Note:** The option to use a Companies Audience segment as the Target companies filter in standalone Find People requires Audiences to be enabled on your workspace (available on Launch, Growth, and Enterprise plans).

## Enriching and monitoring

### Adding enrichments

Use [Workflows](https://university.clay.com/docs/workflows) to add contact data, firmographics, technographics, and other enrichment results to your Audience records.

Enrichment workflow creation requires Admin or Editor access; Viewers can't create one. Segment triggers also depend on your plan.

1. Open a saved Audience segment and click **Enrich**.
2. Choose **Create enrichment workflow** from the **+** menu.
3. Add the enrichment steps you need, then map their outputs to Audience fields in the setup guide.
4. Test the workflow on a small set of records and check the results.
5. Publish the workflow and choose whether to run it on existing segment members. See the run options below.

Values written back to Audience fields are available when filtering other segments. To connect an existing workflow or review the trigger's run options, see [Connecting a workflow to a segment](#connecting-a-workflow-to-a-segment).

**Why can't I continue past "Map fields" in an enrichment workflow guide?**

A workflow created as an enrichment workflow from an Audience segment opens with a setup guide in the right-hand panel. The guide has four steps: **Source**, **Enrich**, **Map fields**, and **Review & run**. On the **Map fields** step ("Save your data to Audiences"), the guide disables **Next** and shows **Complete each field mapping to continue** until you map the workflow's outputs to Audience fields.

If you don't want the workflow to write back to Audiences, switch to the manual builder. For example, your workflow might end with Salesforce **Send & export** steps instead. To switch:

1.  In the guide panel, click the **...** menu next to **Close guide**.
2.  Select **Switch to manual builder** ("Build it yourself from now on. Your steps stay.").
3.  In the **Switch to the manual builder?** dialog, click **Switch to manual builder**.

The workflow then opens in the manual builder. All of its existing steps stay in place, and the guide's Map fields requirement no longer applies, so you can publish the workflow without an Audiences write-back step.

**Note:** Switching to the manual builder is permanent. You can't switch the workflow back to the guide. **Close guide** is different: it only hides the guide panel, and the workflow stays in the guide. To leave the guide, use **Switch to manual builder**.

**Using Audiences from a Clay table:**

Four Clay actions let you move data between a Clay table and your Audience directly.

In the `Add enrichment` picker, `Upsert Audiences Record` is listed as **Create or update Audiences record**, and `Lookup in Audiences` is listed as **Look up in Audiences**.

-   In any Clay table, click `Add enrichment` and search for:
    -   `Create or update Audiences record` (previously named `Upsert Audiences Record`) pushes records from a table into your Audience — creating a new record if no match exists, or updating an existing one if a match is found. The **Lookup fields** dropdown controls how Clay finds the matching record: for **Companies**, the available options are **Domain** and the company's professional network URL; for **People**, the options are **Email**, the person's professional network URL, and **Phone**. Use it to commit data from integrations not yet natively supported in Audiences, qualify event lists in a table before adding them to your Audience, or migrate enrichment work already done in a table.
    -   `Update Audiences Record` writes data from a table row to one or more fields on an existing Audience record. Unlike `Create or update Audiences record`, it does not create a new record if no match is found. Both actions write only to fields that already exist in your Audience — to create a new custom field first, see [How do I create a custom Audience field that isn't tied to Salesforce?](#how-do-i-create-a-custom-audience-field-that-isnt-tied-to-salesforce) below.
    -   `Lookup in Audiences` pulls data from your Audience into a table row. Use it to reference enriched or signal data in a table workflow without making Salesforce API calls. By default, signal data is returned for the past **90 days** and the action returns **5 signal results** per record by default — adjust the **Signal data to include (days)** setting in the column settings to retrieve older signals, or increase the result limit (up to 50) when you need more results per record. Use `Get Audiences Activity` when you need a larger set of results. To return only records that belong to particular segments, choose up to **20** segments in **Segments to filter by** (the field appears after you pick the record type). `Lookup in Audiences` then returns a record only if it's in at least one of the selected segments, based on each segment's last refresh; leave **Segments to filter by** blank to search all records. The same setting is on the `Look up in Audiences` workflow step, so you can check segment membership partway through a workflow. If a selected segment hasn't refreshed yet, the step fails with `Segment membership snapshot is not available yet. Retry after the next segment refresh.`
    -   `Get Audiences Activity` retrieves signal and activity data for an Audiences record — including signal events and, if Gong is connected to your workspace, Gong call records. Use it when you need more results or want to query a longer time window than `Lookup in Audiences` provides by default. Set **Object type** (People or Companies) and map the Audiences **Record ID**; optionally filter by **Activity types** — for example, select `Job posting` to retrieve only job posting events, or leave it empty to return all types. Configure **Max activities per type** (default 5, max 200) and **Days lookback** (default 90, max 365). For job posting signals, each event includes the job title, URL, location, posted date, seniority, description, company name, and company domain — data you can parse in downstream columns to qualify and route companies based on the specific roles they are hiring for.

**How `Upsert Audiences Record` finds the existing record**

The **Look up fields** you configure (Email, professional network URL, or Phone for People) are matched against **identifiers that were registered on each person when they first entered your Audience** — not against the email address or other field values stored in your Audience columns.

People who entered Audiences through a Clay table import (via **Add data → Clay table** or **Continue → Save to People**) are registered under a source identifier, not an email identifier. An email-based lookup cannot find those records, so instead of updating the existing person the action creates a new duplicate on every run.

**To update existing records without creating duplicates:**

1. Add a **`Lookup in Audiences`** column to your table first — this returns each person's Audiences record ID.
2. In your **`Upsert Audiences Record`** column, set **Look up fields** to **Audiences record ID**. A record-ID write always updates the matched record and can never create a new one.

See [Why is `Upsert Audiences Record` creating duplicate people instead of updating existing ones?](#why-is-upsert-audiences-record-creating-duplicate-people-instead-of-updating-existing-ones) in the FAQs below for more detail.

**Note:** `Create or update Audiences record` and `Update Audiences Record` support scalar field types only (text, number, date, boolean). Audiences has no native array or object field type, and JSON array columns cannot be selected as write targets in the field mapper. To expand a JSON array field into individual records in another Audience, see [How do I expand a JSON array field in one Audience into individual records in another?](#how-do-i-expand-a-json-array-field-in-one-audience-into-individual-records-in-another) in the FAQs below.

### Troubleshooting an existing legacy enrichment table

Click `Enrich` in the top-right toolbar to open the enrichments sidebar. The **Bulk enrichments** tab lists all your enrichments grouped as **Active** and **Inactive**. Each card shows a completion count — for example, "1,234 / 5,000 completed." Completed enrichments appear in the **Inactive** section.

If you're viewing a specific segment, use the dropdown at the top of the list to toggle between enrichments on this segment and enrichments across all audiences.

To inspect row-level results, click `⋮` on any enrichment card and select **Open bulk enrichment**. This opens the underlying bulk enrichment table where you can see each row's output and status.

The bulk enrichment table has two tabs at the top — **Queued rows** and **Errored rows** — that let you switch between rows waiting to process and rows that encountered an error. It is not possible to filter within the bulk enrichment by specific error type; the Errored rows tab shows all rows with errors together. To see the error message for a specific row, open the bulk enrichment, click the **Errored rows** tab, and hover over the relevant cell.

If the run asks you to re-run errored rows, open **Errored rows**, fix the cause, and re-run the affected rows. A legacy bulk enrichment table normally holds up to 10,000 rows at a time. If errored rows fill the table, Clay waits for space before bringing in more rows.

If enrichment columns returned results and rows still appear in **Errored rows**, check the table's **Deletion criteria**, if configured. A conditional rule can leave completed enrichment rows in the table if they never meet the rule. For example, a rule that requires a specific creation date will leave out rows added after that date. If you export the results before removing rows, use a condition that confirms the export succeeded.

On an existing legacy Audience enrichment table, **Start run** can process current segment members even with **Auto-enrich new records** off. If a recurring schedule is configured, choose **Immediately** or **On next scheduled date**. Enrichment actions can use credits when the run starts.

**Note:** `Upsert Audiences Record` and `Update Audiences Record` support scalar field types only (text, number, date, boolean). Audiences has no native array or object field type, and JSON array columns cannot be selected as write targets in the field mapper. To expand a JSON array field into individual records in another Audience, see [How do I expand a JSON array from a Clay table into Audience records?](#how-do-i-expand-a-json-array-from-a-clay-table-into-audience-records) in the FAQs below.

### Enrichment run order

When one enrichment step needs another step's result, connect those steps in the same workflow and use the earlier step's output as an input. See [Workflows](https://university.clay.com/docs/workflows) for connecting steps and configuring dependencies.

### Reviewing enrichment results

Open the workflow's **Runs** view to inspect run status and individual step inputs, outputs, and errors. See [Workflows](https://university.clay.com/docs/workflows) for testing and troubleshooting runs.

To find Audience records that have a saved enrichment value, filter the relevant field with **is not empty**. This shows records with a value; use the workflow's run history to confirm which run produced it.

### Signals

Signals monitor your audience for key changes and write results permanently to each matching record so you can segment on them.

For **Companies** audiences, five built-in signal types are available:

-   **Web Intent** — track which companies are visiting your website.
-   **New Hire** — detect new hires at monitored companies within the last three months.
-   **News & Fundraising** — monitor funding rounds, mergers and acquisitions, strategic partnerships, product launches, and leadership changes.
-   **Job Posting** — alert when a monitored company posts a new job opening; Clay analyzes job descriptions for urgency indicators and geographic expansion signals.
-   **Company Topic Intent** (open beta) — monitor when companies show buying intent for topics you care about, with High, Medium, and Low scoring tiers. Cost: approximately 0.2 credits per account monitored. Contact your Growth Strategist to enable this signal for your workspace.

**Custom signals are not available within Audiences.** To track a more specific or custom signal (for example, website changes, RSS feed mentions, or technology adoption), build that logic in a workflow connected to the audience segment — see [Adding enrichments](#adding-enrichments) above.

For **People** audiences, use **Job change** to track contacts who move to a new company. A Job Change Signal set up on a workbook table writes to its own results table. To populate **Job change results** on People records in Audiences, set up the signal on a People segment. Importing the same contacts from a CRM does not transfer earlier results from the workbook signal.

**To add a signal to a segment:**

1.  Navigate to an audience and click `Signals`.
2.  Click `Add signal`, then click `Add signal` next to the signal type you want (e.g., `New Hire`).
3.  Set the `look-back period` for the initial run: `3 months`, `6 months`, or `1 year`.
4.  Set the `recurrence frequency` — how often it re-runs going forward.
5.  Review the `cost preview per record` shown before the run begins.
6.  Click `Save and Run`.

After you add a signal:

-   Results write to a `dedicated signal column` on each matching record — stored permanently and globally (not scoped to this segment).
-   Clay **automatically creates a draft segment** for each signal type — named **New hires** (for New Hire signals), **Companies of job changers** (for Job Change signals), or **Web visitors** (for Web Intent signals). This segment is pinned at the top of the Audiences left sidebar and shows all records in your workspace that matched that signal type. It is a segment within Audiences, not a separate table.
-   Multiple signals each get their own column; the `Signal Summary` column aggregates all results. Click any row to see per-signal detail.
-   Any other segment that filters on this signal type will also surface these results.

**Re-running a Job Change signal on a People segment**

A run checks eligible people in the monitored segment when it runs. If contacts finish importing after the run, they can be picked up on the next scheduled run once they join the segment.

To start a run sooner, open the saved People segment and click **Signals**. Open the Job Change signal card menu, select **Edit signal**, then click **Save and re-run**. If the signal has never run, click **Save and run**. Editing requires permission to manage signals in Audiences. Review the cost estimate before running again because Clay charges based on the records it checks.

**Result limits for News & Fundraising and Job Posting signals:** When a News & Fundraising or Job Posting signal monitors more than one segment, its result limit is a total for each check across all of those segments, not a separate limit for each segment. For example, a News & Fundraising signal with a limit of 500 that monitors three segments returns at most 500 news results per check in total, not 500 per segment. The shared limit applies to the first check, to **Run now**, and to scheduled checks.

-   **News & Fundraising:** Set the limit in **Max news results total**. If you leave it blank, the limit is 500. When a check reaches the limit, the most recent articles are kept.
-   **Job Posting:** Set the limit in the **Limit** field under **Limit results**. The shared total applies only when you enter a value.

**Note:** The three auto-created draft segments have different entity types. **New hires** is a **People** segment — each record is an individual new hire contact detected at a monitored company. **Companies of job changers** and **Web visitors** are **Companies** segments — each record is a company where a job change or website visit was detected.

**Monitoring signal progress**

While the signal is processing its initial run, its status shows **Running**. Once the initial run completes, the status flips to **Monitoring** and displays a **Last run** timestamp. To see how many records were detected, go to **Audiences** → **Data Hub** → **Signals** — the **Signals fired (30d)** column shows the count of events the signal emitted over the past 30 days.

**Note:** Audience-based signals appear in **Audiences → Data Hub → Signals** (within the Audiences section), not on the main **Signals** page accessible from the workspace left sidebar under Orchestration. The main Signals page shows only table-based signals — audience-based ones are managed here in the Audiences Data Hub.

To see which specific records in your audience were picked up by the signal, add a filter on your audience for the relevant results field (for example, **Job change results**). You can save that filtered view as a separate segment — or open the auto-created draft segment (**New hires**, **Companies of job changers**, or **Web visitors**) pinned at the top of the Audiences left sidebar.

**Enriching people who matched a signal**

Filter your Audience on the signal's results field and save the filtered view as a named segment. Then [connect a workflow to that segment](#connecting-a-workflow-to-a-segment) to enrich the matching records. Configure the workflow to write the results to Audience fields.

The **Send to workflow** action is unavailable on draft segments, including the automatically created signal views. Use a saved segment for this setup.

#### Track key contacts who leave target accounts

1.  Set up a **Job change** signal on a People segment of contacts at your target accounts. Each monitored contact needs a professional profile URL.
2.  In **People**, filter for **Job change results**. To narrow the results, use **Previous employment title(s)** or **Job change confidence**. Check **Previous companies** and **Current companies** on each result to identify the account the person actually left. Account filters such as territory or revenue cannot establish that direction.
3.  Save the filtered People view as a named segment. [Connect a workflow to the segment](#connecting-a-workflow-to-a-segment) to review departures and, where appropriate, update your CRM or create a task for the account owner.

The **Companies of job changers** draft segment is useful for exploring companies surfaced by job changes. Use the People result to confirm a departure before acting on an account. To research possible successors, use **New Hire** or **Find People** for the account, or use **Promotion** to monitor title changes among people you already track. Confirm who took over the role before updating ownership or starting outreach.

### Claygent-managed columns

In a **Companies** audience, columns written by a Claygent display a four-diamond icon in the column header. Workspace admins and members can click the column header and select **View Claygent** from the dropdown to open the configuration for the Claygent that populates that column. This option does not appear in People audiences or in archived audiences.

### Connecting a workflow to a segment

Connect a Clay workflow to a named audience segment to run it automatically when a person or company enters or leaves. **Enters** is the default. To monitor your entire workspace audience, open the trigger segment picker and select **All People** or **All Companies** from the top of the **All** tab.

**To connect a workflow:**

1.  Navigate to an audience segment and click `Send` → **Send to workflow**.
2.  In the modal, choose **New workflow** (to create one) or **Existing workflow** (to select from your workspace).
3.  The workflow appears as a card in the **Workflows** section of the sidebar with a **Draft** status.

**Activating the workflow**

The workflow card shows the current status — **Draft**, **Live**, or **Paused**. To activate it, click the **⋮** (three-dot) menu on the workflow card and select **Open in Workflows**, then follow [Version history and publishing](workflows.md#version-history-and-publishing). A dialog appears where you can name this version. For an audience segment trigger, enable **Run workflow after publishing** and select **Entire segment** to process existing members, or choose a smaller number of records. Leave **Run workflow after publishing** off to publish without starting that run. Publishing the workflow activates all connected triggers. The segment trigger then runs on entries or exits, depending on your **Run when a record** setting.

**Running a workflow on existing segment members**

To manually run the workflow on segment members already in the segment, open the workflow in the editor and use the **Run** dropdown on the trigger card:

-   **Run [X] [members]** — runs the workflow on a sample of up to 10 current segment members. Shown only when the segment has more than 10 members.
-   **Run all [X] [members]** — runs the workflow on all current segment members.

For a connected segment trigger, the **Run** button is available in any trigger state — draft, live, or paused — so you can run the workflow on existing members before or after publishing.

**Running a workflow when a record leaves a segment**

A segment trigger can start the workflow when a record leaves a segment, instead of when it enters. To choose the direction for a segment trigger:

1.  Open the workflow in the editor and click the **Trigger** node.
2.  Select the **Source** trigger and **On event** type, then **Add trigger**.
3.  Select the segment to monitor.
4.  Under **Run when a record**, select **Enters** or **Leaves**. The setting saves immediately, and the trigger node header changes to "When a record enters" or "When a record leaves".

How the **Enters** / **Leaves** setting works on a segment trigger:

-   **One setting for the whole trigger node.** With **Leaves** selected, the workflow runs when a record leaves any of the segments selected on the node. Segments you add to the node later use the same setting.
-   **Enters is the default.** Segment triggers created before this setting existed keep running when a record enters the segment.
-   **Leaves are detected when segments refresh,** on the same schedule as entries — see **How long does it take for a segment-triggered workflow to start?** below. A record leaves a segment when it stops matching the segment's filters, or when it's archived, deleted, or merged into another record.
-   **Permanently deleted records pass only their ID.** Their field values are no longer available.

**How long does it take for a segment-triggered workflow to start?**

Clay checks segment membership on a recurring schedule. At each check, an **Enters** trigger starts runs for records that entered since the previous check, and a **Leaves** trigger starts runs for records that left. How often Clay checks a segment depends on your plan:

-   **Enterprise plan:** every 20 minutes.
-   **Growth plan (and other non-Enterprise plans):** about every 60 minutes.

For example, on a Growth plan, a contact that joins a segment just after a check waits until the next check — up to about an hour — before the workflow starts. A contact that joins just before a check starts shortly after that check. That is why the delay between a contact joining a segment and the workflow starting can vary from a few minutes to about an hour on Growth.

If you need a workflow to start closer to real time, use a webhook trigger or a Clay table trigger instead of a segment trigger. Webhook and table triggers start a workflow when the event happens, rather than on a schedule.

**Why didn't my segment-triggered workflow start for some contacts?**

If a segment-triggered workflow never started for a contact or company, check the following:

-   **The direction doesn't match the event.** Check **Run when a record** on the trigger. Select **Enters** for records joining the segment or **Leaves** for records leaving it.
-   **The membership change happened before the trigger went live.** Membership events that precede activation don't start runs. To process current members, use the **Run** dropdown on the trigger card, or enable **Run workflow after publishing** and select **Entire segment** when you publish.
-   **The segment has no published workflow connected.** Open the segment and check the **Workflows** section of the sidebar, or list the segment's triggers from the Clay CLI (see **Listing the workflows attached to a segment from the CLI** below).
-   **The segment was deleted.** If the segment a workflow trigger points to is deleted, the trigger stops firing. The trigger card in the workflow editor shows **"Segment not found. It may have been deleted."** To fix it, open the workflow, select a different segment on the trigger, and publish the workflow again.

**Listing the workflows attached to a segment from the CLI**

The Clay CLI command `clay workflows triggers list` shows which workflows are attached to a segment and the status of each trigger, without running any workflow. It's read-only and doesn't read any Audience records, so you or an agent can use it to check a segment's workflows before changing the segment. It requires the [Clay CLI](https://university.clay.com/docs/clay-api-cli).

    clay workflows triggers list --segment-id <segmentId>

Options for `clay workflows triggers list`:

-   `--segment-id <id>` lists only triggers assigned to that segment. Triggers that watch **All People** or **All Companies** don't match a specific segment ID.
-   `--workflow-id <id>` lists only triggers in that workflow. Combine it with `--segment-id` to narrow by both. With no options, the command lists every trigger in your workspace.
-   `--scope draft` (the default) shows each trigger's draft settings, including unpublished changes. `--scope live` shows the published settings that are actually running.

Each trigger in the JSON output has a `status` of `draft`, `live`, or `paused`. A paused trigger is published but doesn't start runs.

**Why does my workflow's Runs list show many "Segment · 2,500 runs" rows?**

With **Enters** selected, an **On event** segment trigger delivers new segment members to the workflow in groups of up to **2,500 records**. Each group appears as its own row in the workflow's **Runs** list, labeled **Segment · 2,500 runs**. The last group from a segment check can be smaller, for example **Segment · 1,318 runs**.

When many records join a segment between two segment checks, every one of them is delivered after that check. For example, if 150,000 companies join a segment at once because a field used in the segment's filters was filled in for all of them, the Runs list shows 60 rows of **Segment · 2,500 runs** close together. This is expected behavior, and every new member runs through the workflow.

How On event segment triggers handle large segments:

-   **The 2,500-record group size is fixed.** You can't change it on an On event trigger.
-   **Edits that leave segment membership unchanged don't start runs.** For example, a CRM sync that changes a field without moving the record into or out of the segment doesn't start a run.
-   **To control how many records run at a time,** use a **Segment on a schedule** trigger (the **Scheduled** trigger type) with batch processing turned on. See **Processing audience members in batches** below.

**Testing a workflow on specific records**

To test a workflow on hand-picked records — rather than an automatic sample — use the **Add data** button in the test data panel at the bottom of the workflow editor:

1.  Open the workflow in the editor and locate the test panel at the bottom of the screen.
2.  Click **Add data** and select an audience segment from the dropdown.
3.  In the record picker, search for and check the specific records you want to include. You can select up to **50 records** total.
4.  Click **Run [N] rows** to run the workflow on your selected records only.

Selected records are merged with any existing test records for the trigger — duplicates across sources are removed automatically. You can add records from multiple connected audience segments.

**Processing audience members in batches**

Scheduled audience source triggers support a **Process audience in batches** option that controls how many audience members are processed per scheduled run. When enabled, each run takes the next set of members who haven't been processed yet — the trigger pauses automatically once every member in the audience has been processed.

To enable batch processing when setting up a scheduled audience source trigger, toggle on **Process audience in batches** and set the **Members per run** count. You can also edit these settings at any time after the trigger has been created: in the workflow editor, click **Edit** on the scheduled audience source trigger card to update the **Members per run** value or toggle batch processing on or off. The trigger card displays the current batch processing status — including the batch size, when processing started, and whether the full audience has been completed.

**Pausing or stopping a workflow**

Clay Workflows does not have a dedicated "unpublish" button. To stop a workflow from running without deleting it, pause or remove its triggers from the trigger card in the workflow editor:

1.  Open the workflow and click the **Trigger** node.
2.  In the **Triggers** panel that opens on the right, find the trigger you want to stop.
3.  Click **Pause** to stop that trigger from firing. The trigger's status changes from **Live** to **Paused** — the workflow keeps all its steps intact and stops processing new members for that trigger. Click **Resume** on the same card at any time to reactivate it.

To remove a trigger permanently (without deleting the workflow or its other steps), click **Remove** on the trigger card. Removing a trigger deletes its configuration; the rest of the workflow remains unchanged.

To stop a workflow completely, pause or remove all of its triggers. The workflow and its steps are preserved and can be reactivated at any time.

**Pausing and resuming individual triggers**

You can pause individual triggers in the workflow editor without stopping other triggers or deleting any configuration. To pause a trigger, open the workflow in the editor, click the trigger card to open its detail panel, and click **Pause** at the bottom of the panel. The trigger immediately stops accepting new runs. To resume, click the same trigger card again and click **Resume** — the trigger returns to live and begins processing new events.

Per-trigger pause is available for these trigger types:

-   **Audience triggers** (segment, scheduled, and signal)
-   **Webhook triggers**
-   **Scheduled triggers**

Manual triggers and CSV Upload triggers do not have a per-trigger Pause option. Manual triggers are on-demand and are not live between runs.

There is no single button to make an entire workflow "not live." To stop a workflow from processing new runs, pause each active trigger individually using the steps above.

### **Syncing audiences to ad platforms**

**The Send panel:** Clicking `Send` on a saved Audiences segment opens the `Send` panel, which lists the exports already set up from that segment. Click `Export action` at the bottom of the panel to choose one of the following export options (when only one option is available in your workspace, the button shows that option's name instead of `Export action`):

-   `Export to CSV` — downloads the segment's records as a CSV file, for segments of up to 100,000 records. Workspace Admins and Editors can start the export; Workspace Viewers can't. The file builds in the background and is downloaded from **Exports** in the left sidebar. See [How do I export an audience segment to CSV or Excel?](#how-do-i-export-an-audience-segment-to-csv-or-excel).
-   `Send to workflow` — connects the segment to a new or existing workflow. See [Connecting a workflow to a segment](#connecting-a-workflow-to-a-segment).
-   `Add to workbook` — sends the segment to a Clay table. This option isn't available in every workspace.
-   `Sync to ad platforms` — syncs the segment to an ad platform, described below.
-   `Export to email sequence` — People segments only. Creates a new campaign in Sequencer, Clay's cold email tool, with the segment as its leads, and opens the campaign. Available on Launch, Growth, and Enterprise plans.

When you have a segment ready, you can sync it to an ad platform to run account-based advertising across your highest-fit contacts and companies.

1.  Click `Send` → `Export action`.
2.  Click `Sync to ad platforms`.

**How you might use this:**

-   **Account-based advertising** — sync company segments to the professional network, which is the only ad platform that supports account-level (company) targeting. Meta, Google Ads, Bing Ads, Reddit Ads, and Vibe.co support People (contact-level) segments only — to use those platforms, sync a People segment instead. Contacts who no longer qualify are automatically removed.

**Ad syncs require a saved segment.** You can only create an ad sync from a saved segment — **Sync to ad platforms** is disabled when you're viewing the full **All People** or **All Companies** list. If you don't see a way to create an ad sync, save your contacts as a segment first.

If an ad sync fails, open it from **Ads** to review the detailed error. Clay also emails the person who created the sync. See [How do I restart a failed Ad Sync?](https://university.clay.com/docs/clay-ads#how-do-i-restart-a-failed-ad-sync).

**Creating an ad sync from a CSV upload**

Contacts imported into Audiences from a CSV file can be synced to ad platforms like any other contacts — but because ad syncs only run from a saved segment, you first need to put the CSV contacts into a segment:

1.  In Audiences, open **All People**.
2.  Click **+ Filter**, choose **Sources**, keep the operator as **contains**, and select your CSV import (it's listed by the name you gave the upload).
3.  Click **Create segment** to save the filtered list as a named segment.
4.  With the new segment open, click **Send** and choose **Sync to ad platforms**.
5.  Pick your ad platform, finish the setup, and click **Create ad sync**.

The same steps work for any source listed in the Sources tab — for example, to sync only the contacts from one Salesforce import or SOQL record subset.

**Troubleshooting — "Accept the terms of service in your ads manager to select this account":** This message appears in the Meta Ads account selector when Meta's Custom Audience terms have not yet been accepted for the ad account you are connecting. Clay reads the acceptance status from Meta's API and cannot accept these terms on your behalf — you must complete this step directly in Meta Ads Manager.

To accept the terms:

1.  Open Meta Ads Manager and select the ad account you are connecting in Clay.
2.  Navigate to **Audiences**, then choose **Create audience → Custom audience → Customer list**.
3.  Accept Meta's terms when prompted.

You can also go directly to `https://business.facebook.com/ads/manage/customaudiences/tos?act=YOUR_AD_ACCOUNT_ID` (replace `YOUR_AD_ACCOUNT_ID` with the numeric ID of the ad account) to accept from there.

After accepting, return to Clay and hard-refresh your browser (Mac: **Cmd + Shift + R**; Windows: **Ctrl + F5**) to reload the account list. Meta's API may take a few minutes to reflect the accepted terms — if the message still appears immediately after accepting, wait a moment and refresh again. Make sure you accepted the terms for the specific ad account you are connecting; terms must be accepted separately for each Meta Ads account.

**Syncing to multiple ad platforms**

You can add multiple ad platforms to a single audience sync. After your initial sync is active, an **Expand your reach** section appears on the Sync tab showing available platforms you haven't yet connected. Click **Add** next to any platform to configure field mappings for that provider — it will sync on the same schedule as your existing provider.

**Notes:**
-   You cannot add a platform while a sync is currently in progress — wait for the active sync to complete first.
-   Google Ads and Bing Ads are only available for audiences sourced from first-party data (your own CRM or data warehouse). If your audience uses Clay's company/people search (CPJ) data, Google Ads and Bing Ads will not be available to add.

**Enhanced Matching (Beta)**

Enhanced Matching improves ad platform match rates by looking up hashed personal email addresses for your contacts via Clay's provider network and sending up to three per record to the connected ad platform. It is currently in beta — contact your Growth Strategist to enable it for your workspace.

When setting up an Audiences → Ads sync, the **Map** step includes an Enhanced Matching panel where you choose a tier:

| Tier | Cost (modern plans) | Cost (legacy plans) | Expected match rates |
|------|---------------------|---------------------|---------------------|
| **Premium** | 2 credits/row | 3 credits/row | Professional network ≤ 95%, Meta ≤ 65% |
| **Standard** | 1 credit/row | 2 credits/row | Professional network ≤ 80%, Meta ≤ 50% |
| **None** | 0 credits | 0 credits | Professional network < 60%, Meta < 30% |

Modern plans include Launch, Growth, and post-2026-pricing-change Enterprise. Legacy Enterprise (EnterpriseApril2023) plans are charged the legacy rates above.

With **Premium** or **Standard**, Clay queries its provider network to find and hash personal emails for each contact automatically. With **None**, you manually map up to three existing hashed email columns from your Audience under **Include emails**.

**Hashed email limit:** All tiers support a maximum of **3 hashed email fields** per contact. If a contact has more than 3 personal email addresses available, only the first three are sent to the ad platform — there is no way to include additional emails beyond this limit.

**Professional network behavior:** The professional network creates a separate audience entry per hashed email address, so your audience size on that platform may exceed your contact count after a sync. This is expected — it means one contact was matched via multiple email addresses.

## Writing back to your CRM

**Note:** Salesforce is the only native export destination in Audiences — the only CRM with Export sync and per-field write rules. HubSpot has no native export from Audiences. To send Audiences data to HubSpot or another tool, create a workflow export from the **Exports** tab in **All People** or **All Companies** — see [How do I write enriched data back to HubSpot from Audiences?](#how-do-i-write-enriched-data-back-to-hubspot-from-audiences) in the FAQs below.

Audiences supports **bidirectional sync** with Salesforce. Write-back covers Salesforce `Accounts` and `Contacts`. To push data from Audiences back to Salesforce, you must first enable the **Export sync** toggle in your Salesforce source settings — this is the master switch for all outbound writes. Even if individual fields are configured with an "Always write" rule, no data flows to Salesforce until Export sync is enabled.

**To enable Export sync (admin-only):**

1.  Open **All People** or **All Companies**, click the **Sources** tab, then click the **⋮** menu next to your Salesforce import and select **Settings**.
2.  Select the object tab you want to export (for example, **Accounts**).
3.  Under **Export [Object] data**, toggle on **Export sync**.
4.  Confirm your field mappings and click **Save and review** → **Confirm**.

Map any Clay data or segment membership to Salesforce fields. Examples:

-   Personal email → SFDC `Personal Email` field.
-   Segment membership → CRM status, campaign enrollment, lead score, or owner assignment.

**Field-level write rules**

Each mapped field has a write rule that controls whether and how Clay pushes its value to Salesforce during an export:

| Rule | Behavior |
|------|----------|
| **Never write** | Clay never exports this field to Salesforce. This is the **default** for all newly added field mappings. |
| **Always write** | Clay writes the current Audiences value to Salesforce on every export cycle, overwriting whatever is in the Salesforce field. If the Audiences field is blank, Clay skips it and the existing Salesforce value is left unchanged — a blank never clears a Salesforce field. |
| **Write if empty** | Clay writes the value only if the corresponding Salesforce field is currently empty. Existing Salesforce values are preserved. |

To change a field's write rule, click the **pencil (edit) icon** next to any mapped field in your Salesforce source settings.

**Important:** Because **Never write** is the default, a newly mapped field will not export data until you explicitly change its write rule. If a specific field isn't showing up in Salesforce after enabling Export sync, confirm its write rule is set to **Always write** or **Write if empty**.

**Never write only affects the Audiences scheduled export.** The **Scheduled export rule** doesn't block Salesforce actions (**Create record**, **Update record**, or **Create or update record**) that you run from a workflow or a Clay table. See [Does the "Never write" scheduled export rule block writing back to Salesforce from a workflow?](#does-the-never-write-scheduled-export-rule-block-writing-back-to-salesforce-from-a-workflow) in the FAQs below.

**These write rules apply uniformly to all records — there is no native option to make a write conditional on a per-row field value match.** For example, there is no built-in way to write a field to Salesforce only when a contact's Salesforce Account ID matches the Account ID on the Audience Company Record. For conditional write-back logic, connect a [Workflow to your audience segment](#connecting-a-workflow-to-a-segment): a workflow can include lookup steps, branch (conditional) nodes, and a Salesforce Update Record action that evaluates the condition per record and writes only when it passes. See [How do I make my Salesforce export conditional on a field match?](#how-do-i-make-my-salesforce-export-conditional-on-a-field-match) in the FAQs below.

**Note: Scheduled export rules apply to Contacts and Accounts only.** The Salesforce Lead field mapping does not include a Scheduled export rule column — Lead records imported into Audiences are import-only and do not support the automated export sync. To push enriched data from Audiences back to Salesforce Leads, use a Salesforce Update Record action in a workflow — see [How do I write enriched fields back to existing Salesforce records from a workflow?](#how-do-i-write-enriched-fields-back-to-existing-salesforce-records-from-a-workflow) in the FAQs below.

Export settings also control whether Clay **creates new Salesforce records** for Audience records that don't yet have an SFDC match, or **only updates existing ones**.

The **`Create new Salesforce records`** toggle is in your Salesforce source settings under the export section. It is **off by default** — when off, Clay only updates Salesforce records that already have a matching entry in your Audience. Turn it on to allow Clay to create new **Accounts** or **Contacts** in Salesforce for any Audience record that doesn't already have a matching SFDC entry. (This toggle applies to Account and Contact object types only — Leads and Opportunities do not support record creation through this toggle.) This toggle is admin-only.

**What happens when you first enable this toggle:** Clay will attempt to create Salesforce records for *all* Audience records that currently lack a matching SFDC entry — not only records that enter the Audience going forward. For example, if your Companies Audience already contains 60,000 companies with only a subset matched to existing Salesforce Accounts, the first export will attempt to create Account records for all currently-unmatched companies. Test on a small, filtered segment first and verify your matching fields, required Salesforce fields, and permissions before enabling for a large Audience — see [How do I create new Salesforce Accounts or Contacts from an Audience?](#how-do-i-create-new-salesforce-accounts-or-contacts-from-an-audience) below for Clay ID field setup steps.

**Note:** Saving records to Audiences does not create anything in Salesforce. Record creation only happens once Export sync is enabled, field mappings are configured, and the `Create new Salesforce records` toggle is on.

Export sync behavior:

-   **Export frequency:** Once every 24 hours. Clay automatically assigns each Salesforce export (for example, your Contacts export and your Accounts export) its own stable daily export time, so exports for different objects can run at different times of day. The schedule is not user-configurable.
-   **First export:** After you enable Export Sync, the first export does not run immediately — it fires at that export's next scheduled export time, which may be up to 24 hours away. The Exports panel shows **Not set up** until the first export completes successfully.
-   **Export batch size:** ~10,000 records per batch.
-   **Subsequent syncs:** Incremental — only changed records are processed.

To estimate API calls for initial export, divide record count by 10,000 and compare against your Salesforce limit.

**Seeing your API usage in Clay:** Your Salesforce source settings in Audiences show an `API usage` card — a percentage of your daily quota, plus `Calls used` for the `Last 24 hours`. Clay reads these figures from Salesforce's Limits API.

Reading that endpoint takes a permission beyond the one that authenticates the connection. The Salesforce user Clay runs as needs `View Setup and Configuration` in addition to `API Enabled`; `API Enabled` alone is enough to connect and make ordinary API calls, but not to read your quota.

**Note:** An `API usage` card reading 0% with `0 / 0` calls used means Clay couldn't read your quota from Salesforce — not that nothing has run. Ask your Salesforce admin to open the connected app, go to Manage → Edit Policies, and confirm the Run As user. That user needs `View Setup and Configuration` through its profile or a permission set. Clay caches quota figures for 15 minutes, so allow that long before reloading.

**Note:** CRM export is admin-only. Enrichments and signals follow standard Clay table pricing.

## FAQs

### When should I use Audiences vs. a table?

Use Audiences by default for anything you want to reuse, segment on, or build automations on top of. Use tables for one-off workflows, integrations Audiences doesn't yet support natively, or cases where data doesn't need to persist beyond a single run.

The simplest framing: Tables are how you _work on_ data. Audiences is where your data _lives_. They work together — you still build and run workflows in Tables, they just pull from a cleaner, richer, always-current foundation.

|  | Clay Tables | Audiences |
| --- | --- | --- |
| Best for | One-off, one-time workflows | "Always-on" workflows that keep running |
| Role | How you work on data | Where your data lives |
| Scope | A specific working set you build and run | A slice across your entire dataset |
| Connections | Built per workflow | Continuously synced to your CRM, warehouse, and other sources |
| Scale | Up to 50,000 rows | Millions of records |

**Start with Audiences when:**

-   You want to sync contacts to an ad platform (LinkedIn Ads, Meta Ads) — Audiences is the recommended path for new ad targeting workflows. Table-based ad syncs are deprecated and display a deprecation notice in the product; Clay recommends using Audiences for all new ad sync setups.
-   You want a persistent, deduplicated contact and company database that merges data from your CRM, enrichments, and people searches and stays current over time.
-   You want to continuously enrich contacts and push the results back to your CRM automatically.
-   You're doing ongoing contact management rather than a one-time or exploratory project.

**Start with Tables when:**

-   You need complex multi-step enrichment logic — for example, conditional runs, waterfall enrichments, or AI scoring before deciding which contacts to keep.
-   You're running a one-time or exploratory enrichment project where you don't need to store results permanently.
-   You need fine-grained per-row automation — conditional logic, webhook triggers, or enrichment chains that reference each other.

**People sourcing for ad platform sync — recommended flow:**

1.  In your Companies Audience segment, click **⋮** → **Find people from this list**. Apply job title, seniority, and location filters. After reviewing the results, choose **Save to Audiences**, then [create and run the workflow](#importing-from-people-and-companies-search).
    -   Alternatively, use the standalone **Find People** source (also free) with your Companies Audience as the **Target companies** filter (requires Launch, Growth, or Enterprise plan). Choose **Save to Audiences** to [write contacts through a workflow](#importing-from-people-and-companies-search), or choose the table destination if you prefer to review the results in a table first.
2.  From your People Audience, [create an enrichment workflow](#adding-enrichments) to add the contact fields you need (for example, work email and phone number).
3.  Build a filtered segment from your enriched People Audience.
4.  Click **Send → Sync to ad platforms** to push the segment to LinkedIn Ads or Meta Ads. See [Syncing audiences to ad platforms](#syncing-audiences-to-ad-platforms).

### What if my integration isn't supported yet?

Use the `Create or update Audiences record` table enrichment as a bridge. Bring your data into a Clay table from any source, then use `Create or update Audiences record` to push those records permanently into your Audience. This works for any source Audiences doesn't yet natively support.

### How do I remove accounts that are already in my Audience (for example, my Salesforce accounts) from a Clay table?

Audiences has no native array or object field type. The `Create or update Audiences record` and `Update Audiences Record` field mappers expose only scalar field types (text, number, date, boolean) — JSON array columns cannot be selected as write targets. To expand a JSON array field — for example, a `providers` array on a Company record — into individual records in another Audience (for example, People records), use a table as an intermediate processing step:

An Audience is not a Clay table. It doesn't appear in the table picker for **Lookup single row in other table** or **Lookup multiple rows in other table**, and you don't need to copy the Audience into a table first. `Look up in Audiences` reads your Audience directly.

To find and remove table rows that already exist in your Audience:

1.  In your Clay table, click `Add enrichment` and search for `Look up in Audiences`.
2.  Set **Object type** to **Companies** for accounts, or **People** for contacts.
3.  In **Fields to filter by**, select the Audience field to match on, for example your company domain field. Then map it to the column in your table that holds the same value. The options are the fields that exist in your Audience, plus **Company ID** or **Person ID**.
4.  Run the column. Rows with no matching Audience record show **No records found**. Rows that match show the matched record.
5.  Click any cell in the column and add `totalMatched` to the table as its own column. `totalMatched` is `0` when the account isn't in your Audience, and `1` or higher when it is.
6.  Filter the table view on `totalMatched`. Filter for `0` to see only accounts that aren't in your Audience yet. Filter for values greater than `0` to find the rows to delete.

### How do I expand a JSON array from a Clay table into Audience records?

Audiences has no native array or object field type. The `Upsert Audiences Record` and `Update Audiences Record` field mappers expose only scalar field types (text, number, date, boolean) — JSON array columns cannot be selected as write targets. To expand a JSON array already stored in a Clay table into individual Audience records, use a second table as an intermediate processing step:

1.  **Open the Clay table containing your JSON array.**
2.  **Flatten the array using Send Table Data.** In the table, add a **Send Table Data** column (**Tools → Export → Send table data**) and choose **"Send row for each item in a list"**. Select the column holding your JSON array. If the array is stored as a JSON string (a text value that looks like `[{"name": "Alice"}, ...]`), click the gear icon on the list field and enter `JSON.parse(/YourColumn)` to convert it to a native list. **Note:** This method sends a maximum of 20 items per source row per run — see [Send table data](send-table-data.md) for more on this limit.
3.  **Extract fields in the destination table.** In the destination table, click the **"Rows from: …"** cell on any row and use **Add to column** to extract individual fields from each item (for example, first name, last name, phone). Run any enrichments you need at this stage.
4.  **Write to your target Audience.** Add a **`Create or update Audiences record`** action column in the destination table to push each flattened record into your target Audience — creating a new record if no match exists, or updating an existing one if it does.

The destination table serves as a processing bridge — the flattened records are committed permanently to Audiences, not to the table. For workflows that process large arrays continuously, see [Auto-delete](auto-delete.md) to configure automatic row cleanup so the processing table does not accumulate rows over time.

### How do I create a custom Audience field that isn't tied to Salesforce?

Create a custom Audience field in the Audiences **Data hub**:

1.  In the left sidebar, under **Audiences**, click **People** or **Companies**.
2.  In the People or Companies sidebar that opens, click **Data hub**.
3.  Select the **Fields** tab (it opens by default).
4.  Click **Add field** in the top right.
5.  Name the new field, select a data type (Text, Number, Email, URL, Date, or Checkbox), and click **Create**.

Once created, the field is immediately available as a filter in any segment and as a target for `Update Audiences Record` or `Upsert Audiences Record` from any Clay table.

### How do I delete a custom field from Audiences?

You delete a custom field from Audiences in the **Data hub**, which you open from the People or Companies page. Clicking a column header in the Audiences view (People or Companies) only shows **Hide** — there is no "Delete column" option in the column dropdown.

To delete a custom field from Audiences:

1.  In the left sidebar, under **Audiences**, click **People** or **Companies**.
2.  In the People or Companies sidebar that opens, click **Data hub**.
3.  Select the **Fields** tab (it opens by default).
4.  Click the row for the field you want to delete — this opens the field settings sidebar.
5.  Scroll to the bottom of the field settings sidebar and click **Delete field**.
6.  In the **Delete field** dialog, click **Delete** to confirm.

Deleting an Audiences field is permanent — the field can't be recovered. The **Delete field** dialog warns that any workflows that rely on the field may stop working. If any segments filter on the field, the dialog lists those segments, and the field is removed from their filters when you delete it. The dialog doesn't list the workflows or Clay tables that read from or write to the field, so check those yourself before you delete it.

**Note:** Only custom fields can be deleted from Audiences. This includes fields created when you map a CRM property (for example, from Salesforce or HubSpot) to a new Clay field. Clay's default fields — such as **Title**, **City**, **State**, and **Country** in a People audience — don't show a **Delete field** button. If you don't see **Delete field** on a custom field, your workspace role doesn't allow managing fields: Admins and Editors can delete Audiences fields, but Viewers can't. To stop a field from appearing in your People or Companies view without deleting it, click the column header and select **Hide**.

### Can I merge two Audience fields into one (for example, after mapping columns to the wrong field)?

No. Audiences has no option to merge two fields into one. You can delete a custom field, but you can't combine it with another field directly in your Audience. To consolidate two Audience fields — for example, when a table column was mapped to the wrong field and values are now split across two fields — combine the values in a Clay table and push them back:

1.  In a Clay table that has both values, add a formula column that combines the two columns into the single value you want to keep.
2.  Add an `Update Audiences Record` or `Upsert Audiences Record` column and map the formula column to the Audience field you're keeping.
3.  Run the column on 10 rows, then check those records in your Audience to confirm the field shows the combined value.
4.  Run the column on the remaining rows.
5.  Delete the duplicate field from the **Data Hub** — see [How do I delete a custom field from Audiences?](#how-do-i-delete-a-custom-field-from-audiences) above.

**Re-pushing with a corrected mapping updates records — it doesn't create duplicates.** `Upsert Audiences Record` matches each row to an existing Audience record using the **Lookup fields** you choose (for example, Domain for Companies or Email for People) and updates that record. A new record is created only when no match is found. See [Adding enrichments](#adding-enrichments) above for the full list of lookup fields.

**Blank cells don't clear existing values.** `Upsert Audiences Record` and `Update Audiences Record` have an **Ignore blank values** setting that is on by default — an empty cell in your table is skipped, and the Audience record keeps its current value for that field. So fixing a mapping and re-pushing doesn't remove values already written to the wrong field; those values stay until you overwrite them or delete the field. A field you map also fills in only on rows where the source column has data.

### How do I fill an Audience field with AI (for example, classify companies by channel) without using a table?

Workflow enrichment from the Data Hub is currently in beta — if you don't see the **Create workflow** button described below, contact your Growth Strategist or Clay support to check whether it can be enabled for your workspace. It requires Audiences (Launch, Growth, or Enterprise plans) and is not available to Viewers.

You can populate a People or Companies Audience field directly from that field in the **Data Hub**, without pulling records into a table and pushing them back. For example, to add a **Channel** field (Distributor, Retailer, E-commerce) and fill it with an AI classification for each company:

1.  Create the field if it doesn't exist yet — see [How do I create a custom Audience field that isn't tied to Salesforce?](#how-do-i-create-a-custom-audience-field-that-isnt-tied-to-salesforce) above.
2.  In the left sidebar, click **Data Hub** and stay on the **Fields** tab.
3.  Click the field's row to open the **Field details** sidebar.
4.  In the **Enrichments** section, click **Create workflow**. (If the field has no enrichments yet, the section shows **No enrichments** above the button.)
5.  Clay opens a new draft workflow with **All People** or **All Companies** already selected as the trigger audience and the field already selected as the destination the workflow writes to.
6.  Add the steps that produce the value — for example, an AI step that classifies each company — and test them.
7.  Publish the workflow. To run it on records already in your Audience, check **Run workflow after publishing** when you publish — see [Connecting a workflow to a segment](#connecting-a-workflow-to-a-segment) above.

### Is there a limit on how many fields I can add in Audiences? Can the field limit be raised?

Yes. Audiences limits how many fields each workspace can have. The Audiences field limit is counted separately for Companies and People, and within each record type it's counted separately for each field data type:

-   Text, email, and URL fields
-   Number fields
-   Date fields
-   Checkbox (Boolean) fields

The default Audiences field limit is **70 fields per data type** for each record type on non-Enterprise plans, and **135 fields per data type** on Enterprise plans. For example, on a non-Enterprise plan, Companies can have up to 70 text, email, and URL fields, plus up to 70 number fields, 70 date fields, and 70 checkbox fields. People has its own separate limits of the same size. Fields you map from a Salesforce, HubSpot, or data warehouse import count toward the same limits as custom fields you create in **Data Hub**.

Reaching the field limit for one data type doesn't stop you from adding fields of other types. When you hit a limit, Clay shows a message like: "You've reached the 70-field limit for text, email, and URL fields on companies in Audiences. You can still add fields of other types."

**To raise the Audiences field limit:** field limits can be raised per workspace, but you can't change them yourself. Contact Clay support with your workspace ID, the record type (Companies or People), and the field data types you need more room for.

### Why does my People audience have both Title and Job Title (or State and State/Region)?

In a People audience, **Title**, **City**, **State**, and **Country** are Clay's default fields. Fields such as **Job Title**, **State/Region**, and **Country/Region** usually come from your HubSpot import. When you add a HubSpot contact property to the import field mapping, Clay tries to match it to an existing Clay field. If no match is found, Clay creates a new custom field using the HubSpot property's name. That's how you end up with two fields for the same information.

To keep title and location data in one set of fields, map the HubSpot properties to the Clay default fields:

1.  Open your HubSpot source settings in Audiences and select `Contacts`.
2.  For each HubSpot property (for example, `Job Title`), open the Clay field dropdown.
3.  Under **Default fields**, select the matching field (for example, **Title**). Don't use the custom field or **+ Create field**.

**Note:** The HubSpot source in Audiences is import-only. Mapping fields this way keeps your Audience data consistent, but it doesn't write anything back to HubSpot. To send enriched title and location data to HubSpot, see [How do I write enriched data back to HubSpot from Audiences?](#how-do-i-write-enriched-data-back-to-hubspot-from-audiences)

### Can I connect multiple Salesforce accounts to Audiences?

No. Audiences uses one connected Salesforce account at a time. Once a Salesforce account is connected, the Salesforce source panel shows that account as a read-only **Connected Salesforce account** field — there is no dropdown or `+ Add account` option to add a second Salesforce org alongside it.

**Note:** Changing your workspace's default Salesforce connector in **Settings → Connections** does not affect which Salesforce account Audiences uses. Audiences stores a direct reference to the account that was originally connected — the Add Source panel will continue to show that account as read-only regardless of which connector is set as the workspace default.

You can still add multiple imports from the same connected Salesforce account — for example, separate imports for Contacts, Accounts, and SOQL-filtered subsets — but all imports come from the same Salesforce org.

**To switch to a different Salesforce account** (for example, moving from a UAT or sandbox org to a production org): disconnect the current Salesforce account from Audiences, then add Salesforce again and select the new account. See [How do I switch the Salesforce account connected to Audiences?](#how-do-i-switch-the-salesforce-account-connected-to-audiences-for-example-from-a-sandbox-to-production) for step-by-step instructions.

If you need data from a second Salesforce org in Audiences without removing the existing connection, the available workaround is: connect the second org under **Settings → Connections**, bring its records into a Clay table using Salesforce actions, then push those records into Audiences using `Create or update Audiences record`. Note that Clay table row limits apply in this path.

**If you need to keep each Salesforce org's audiences completely separate — with no cross-org record merging — use a separate Clay workspace for each Salesforce org.** Records in a shared workspace go through the same entity resolution pool, so contacts or companies from one org may be merged with records from the other if they share a matching identifier (professional network URL, email, or domain). Separate workspaces keep each org's Audience data fully independent.

### How do I switch the Salesforce account connected to Audiences (for example, from a sandbox to production)?

If you open Salesforce under **Add source** in Audiences and see your sandbox (or another wrong org) in the read-only **Connected Salesforce account** field with no way to pick your production org, Audiences is still linked to that first Salesforce account. Audiences uses one connected Salesforce account at a time, so to switch accounts you disconnect the current one from Audiences and then connect the new one. Adding a second Salesforce connection under **Settings → Connections** does not change which account Audiences uses.

**Who can do this:** Disconnecting and adding Audiences sources requires the **Admin** workspace role. Editors and Viewers don't see these controls.

**Audiences settings have moved.** Audiences no longer has a separate Settings page. Audiences sources are managed from the **Sources** tab on the **All People** and **All Companies** pages.

**To switch the Salesforce account connected to Audiences:**

1.  In Audiences, open **All People** or **All Companies** and click the **Sources** tab.
2.  Open the Salesforce source settings page. Either click **Add source**, select **Salesforce** in the **Browse sources** panel, and click **View settings**, or click the **⋮** menu next to any Salesforce import row on the Sources tab and select **Settings**.
3.  In the header of the Salesforce settings page, click **Manage** and select **Disconnect**.
4.  Review the disconnect dialog, then click **Disconnect Salesforce**. If the Salesforce account has imports, the dialog title shows how many imports will stop syncing (for example, **2 imports will stop syncing**) and lists the name of every import from that account that will disconnect. If the account has no imports, the dialog title reads **Disconnect Salesforce account from Audiences?**.
5.  Back on the **Sources** tab, click **Add source** and select **Salesforce**. Now that no Salesforce account is linked, the **Select Salesforce account** dropdown appears. Choose the account you want to use, for example your production org.
6.  Set up your Salesforce imports and field mappings again on the new account.

**What happens when you disconnect a Salesforce account from Audiences:**

-   **Disconnecting is permanent.** You can't undo it, but you can connect a Salesforce account again afterward.
-   **Records already imported stay in Audiences.** People, companies, leads, opportunities, and custom objects imported through that connection remain in Audiences. They are marked as unsynced and no longer sync with Salesforce. To remove them, archive them. See [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience).
-   **Imports and field mappings for that account are removed.** The Salesforce import configurations on the disconnected account, including their field mappings, are deleted. Note your current field mappings before you disconnect so you can recreate them on the new account.
-   **Your Salesforce connection itself is not deleted.** Disconnecting only removes the link between Audiences and that Salesforce account. Clay tables and workbooks that use the same Salesforce connection keep working.

### A Salesforce field isn't appearing in my audience filters — how do I add it?

The answer depends on which type of Salesforce import you are using:

**All records imports:** Only fields explicitly included in the Salesforce import field mapping are brought into Audiences as columns and made available as filter options. If a Salesforce field — including custom fields like `Account_Record_ID__c` — doesn't appear in the filter dropdown, it was not included when the import was configured.

To add a missing field to an "All records" import:

1.  Open **All People** or **All Companies** and click the **Sources** tab.
2.  Find your Salesforce import and click the **⋮** (three-dot) menu next to it.
3.  Select **Settings**.
4.  In the field mapping section, add the Salesforce field you want and name the corresponding Clay column.
5.  Click **Save and review** → **Confirm**.

**Record subset (SOQL) imports:** Fields are determined by the `SELECT` clause of your SOQL query — only fields listed in the SELECT statement are imported. The SOQL import's field mapping only lists fields from the SELECT clause. For example, if your Account query is `SELECT Id, SystemModstamp, IsDeleted FROM Account WHERE ...`, the Salesforce field dropdown in the Account field mapping shows only **Id**, **SystemModstamp**, and **IsDeleted** under **Read-only fields** — none of your other Account fields appear, because the query doesn't select them. To fix this, edit the SOQL query — you don't need to change Salesforce permissions or disconnect and reconnect Salesforce. Any field you want to write back to Salesforce through Export sync must also be in the SELECT clause. To add a new field, edit the SOQL query for that import to include the field in the SELECT clause, then reconfirm the import. Editing the query on a configured import replaces the import and resets its field mappings — see [What happens when I edit the SOQL query on an existing Salesforce record subset import?](#what-happens-when-i-edit-the-soql-query-on-an-existing-salesforce-record-subset-import) below before you confirm.

The filter option for the field becomes available after the next incremental sync (typically within 15 minutes). If you added this field to the mapping after your initial import, Clay fills it in on existing records from each record's most recently synced copy, but some records may still be missing data for it — see [I added a new Salesforce field to my mapping but some records are missing data for it](#i-added-a-new-salesforce-field-to-my-mapping-but-some-records-are-missing-data-for-it) below. Read-only Salesforce fields — fields shown with a lock icon in the mapping because Salesforce does not allow Clay to write them — can still be imported and used as filters. They will show a **Never write (Read-only)** export rule.

**If a field doesn't appear in the Settings mapping dropdown** (not just in the filter options): For a record subset (SOQL) import, first check that the field is in your query's `SELECT` clause — the SOQL import's mapping dropdown never lists fields the query doesn't select. For an "All records" import, Clay fetches the available field list live from Salesforce each time you open the mapping settings — no reconnect or reauth is required for newly created Salesforce fields to appear. If a field you recently created in Salesforce still does not show up in the dropdown, the most likely cause is that the connected Salesforce OAuth user's profile lacks Field-Level Security (FLS) Read access to that field. Salesforce's describe API only returns fields the connected user can read, so any field blocked by FLS will be absent from Clay's dropdown regardless of when it was created. To fix it, ask your Salesforce admin to grant **Read** access to the field via **Setup** → **Profiles** (or **Permission Sets**) → the user's profile → **Object Settings** → **Field Permissions**. After permissions are updated, reopen the mapping settings and the field will appear.

### Can I import Salesforce User fields (like the account owner's region) into Audiences?

Not directly. Audiences imports Salesforce Accounts, Contacts, Leads, Opportunities, and custom objects — it does not import the Salesforce User object. The field mapping for a Salesforce import in Audiences only lists fields that live on the imported object itself, so fields stored on the Salesforce User record that owns an account — for example, the account owner's user region or user subregion — can't be mapped to an Audiences field. Granting your Salesforce integration user Read access to those User fields doesn't change this.

**Workaround: copy the User field onto the Account with a formula field.** To filter a Companies audience by the account owner's Salesforce User fields:

1.  Ask your Salesforce admin to create a cross-object formula field on the **Account** object that pulls in the User field — for example, a formula field that returns `Owner.Region__c`.
2.  Make sure the Salesforce user connected to Audiences has **Read** access to the new Account formula field.
3.  In Audiences, open **All Companies** and click the **Sources** tab.
4.  Click the **⋮** menu next to your Salesforce Accounts import and select **Settings**.
5.  In the field mapping section, add the new formula field and name the corresponding Clay field.
6.  Click **Save and review** → **Confirm**.

The formula field then becomes available as a filter in your Companies audiences after the next sync. In the field mapping, Clay marks it with the tooltip **"This field comes from a related object and will only sync once a week."**

**Sync timing for User fields copied with a formula field:** When the User field changes in Salesforce (for example, the account owner's region is updated), the formula field on the Account recalculates, but the Account's `SystemModstamp` does not update. The incremental sync (every 15 minutes on Enterprise plans, once daily on Growth plans) therefore doesn't pick up the change. The new value appears in Audiences after the next full sync, which runs every 7 days — or sooner if the Account record itself is edited in Salesforce, which updates `SystemModstamp`.

### What happens when I edit the SOQL query on an existing Salesforce record subset import?

This applies to Salesforce **Record subset** (SOQL) imports in Audiences, available on Growth and Enterprise plans.

When you change the SOQL query on a record subset import that's already set up with field mappings and save, Clay shows a **Confirm your changes** dialog. Clicking **Confirm** does the following:

1.  Stops and deletes the existing Salesforce SOQL import, including its field mappings.
2.  Creates a new import with the updated SOQL query. The new import starts with no field mappings — you map your fields again in the next step.
3.  Matches records returned by the new query to existing Audience records by their Salesforce record ID. Matching records are merged into the existing Audience records instead of being created as new records.

**Before you confirm:** note down your current field mappings so you can re-add them to the new import. Make sure the new `SELECT` clause includes every field you want to map — both fields you want to use in Clay and fields you want to write back to Salesforce through Export sync. To add a field without resetting your existing mappings, add a separate record subset instead — see [How do I add a field to a Salesforce record subset import without resetting my field mappings?](#how-do-i-add-a-field-to-a-salesforce-record-subset-import-without-resetting-my-field-mappings) below.

**Will editing the SOQL query re-trigger workflows that run when a record is added to an audience?** No. Records that the new query still returns are matched to their existing Audience records by Salesforce record ID and stay in your audience throughout the change, so workflows triggered when a record is added to an audience don't fire again for them. Only records that weren't already in your audience fire the trigger.

**What if the new query returns fewer records?** If you change the `WHERE` clause so the new query returns fewer records, records the new query no longer returns are disconnected from the Salesforce SOQL import and stop receiving updates from Salesforce. If you only add fields to the `SELECT` clause and leave the `WHERE` clause unchanged, the new query returns the same records, and they all merge back into their existing Audience records.

### How do I add a field to a Salesforce record subset import without resetting my field mappings?

This applies to Salesforce **Record subset** (SOQL) imports in Audiences, available on Growth and Enterprise plans.

You can't add a field to the SOQL query of an existing record subset import without resetting it. **Edit SOQL** replaces the import and deletes its field mappings. To bring in one more Salesforce field and keep your current record subset import, its field mappings, and the segments built on it unchanged, add a second record subset for the same object that selects only the new field. Audiences supports multiple record subsets per Salesforce object. One example is the Account owner's role, `Owner.UserRole.Name`.

**To add a field through a separate record subset:**

1.  Open your Salesforce source settings and click **Add records**.
2.  Select the same object type as your existing import (for example, **Account**) and choose **Record subset**.
3.  Enter a **Subset name** that describes the field, for example "Account owner role".
4.  Write a query that selects the required sync fields plus the new field. Leave out the `WHERE` clause so the subset covers every record of that object. For example:
    ```
    SELECT Id, SystemModstamp, IsDeleted, Owner.UserRole.Name FROM Account
    ```
    For Contact and Lead queries, also include that object's other required fields. See **SOQL requirements for record subset imports** under [Importing from Salesforce](#importing-from-salesforce).
5.  Click **Test** and confirm that the new field appears in the results.
6.  Map only the new field.
7.  Turn on **Import sync**. Leave **Export sync** off unless you also want this subset to write data back to Salesforce.

Records returned by both subsets are matched by their Salesforce record ID. This second subset adds the new field to your existing Audience records instead of creating duplicates. Each record subset keeps its own field mappings and its own **Import sync** and **Export sync** settings, so your original import is not affected.

**Relationship fields in record subset queries:** Record subset queries accept fields from related objects written in dot notation, such as `Owner.UserRole.Name`. Every relationship in the path must point to a single object type. Polymorphic relationships, which are lookups that can point to more than one object type, aren't supported.

### I added a new Salesforce field to my mapping but some records are missing data for it

When you add a field to your Salesforce import mapping after the initial import, the filter option for that field becomes available after the next incremental sync (typically within 15 minutes). Clay doesn't need a change in Salesforce to fill in the new field: every Salesforce sync stores all of a record's fields, not only the mapped ones. When you click **Save and review** → **Confirm** on a mapping that adds a new field, Clay re-processes every record already imported from that Salesforce object and fills in the new field from each record's most recently synced copy. This backfill runs in the background, so values appear gradually rather than all at once.

**Does adding a new Salesforce field to my mapping trigger a large backfill that uses Salesforce API calls?** No. Filling in a newly mapped field on existing records reads only Clay's stored copy of your Salesforce records — Clay doesn't call Salesforce for this backfill, so it doesn't use your Salesforce API quota or start a new import. After that, values for the new field come in through the regular Salesforce syncs described below, which run on the same schedule whether or not you change your mapping.

The 15-minute incremental sync does **not** re-read every record — it only picks up records whose `SystemModstamp` changed in Salesforce since the last sync. So a record still shows an empty (or outdated) value for the new field if its value in Salesforce was set or changed after Clay last synced that record — for example, because the field was created in Salesforce after that record's last sync, or because it's a formula field (formula recalculations don't update `SystemModstamp`). Those records get the current value when either:

-   **The record is modified in Salesforce** — any change that updates `SystemModstamp` (a user edit, a workflow update, or an integration write-back) triggers the record to be re-synced on the next incremental sync (every 15 minutes on Enterprise plans, once daily on Growth plans). Making a small edit to the record in Salesforce is sufficient.
-   **The weekly full sync runs** — every 7 days, Clay re-reads all Salesforce records regardless of `SystemModstamp`. Missing field values are filled in automatically at that point.

This applies to standard Salesforce object imports. For record subset (SOQL) imports, Clay only imports the fields in your query's `SELECT` clause — see [What happens when I edit the SOQL query on an existing Salesforce record subset import?](#what-happens-when-i-edit-the-soql-query-on-an-existing-salesforce-record-subset-import).

**To fill in missing data immediately for specific records:** In Salesforce, make a small change to any field on the affected accounts or contacts (for example, add and remove a space in a text field, or bulk-update the affected records). This updates `SystemModstamp` and Clay will pick up those records — with all their current field values including the newly mapped field — on the next incremental sync.

### Why does my Salesforce field mapping say "Employee count expects a whole number"?

When you map the Clay **Employee count** field to a Salesforce field in your Salesforce Accounts import field mapping in Audiences, Clay checks the Salesforce field's type. If that Salesforce field can hold values that aren't whole numbers, a warning appears under the Salesforce field in the mapping row:

-   **Percent field:** "This is a percent field. Employee count expects a whole number."
-   **Currency field:** "This is a currency field. Employee count expects a whole number."
-   **Number field with decimal places:** "This field allows decimals. Employee count expects a whole number."

This warning usually means the wrong Salesforce field was picked for Employee count — for example, an employee growth rate (a percent field) instead of a headcount field. Employee count is meant to hold a whole number of employees. No warning appears when Employee count is mapped to a whole-number Salesforce field, such as the standard `NumberOfEmployees` field, or to a number field with no decimal places.

The Employee count warning doesn't block saving — you can still save the mapping as it is. To map Employee count to a headcount field instead:

1.  Open your Salesforce source settings in Audiences and select your Accounts import.
2.  In the field mapping, find the **Employee count** row and select a whole-number Salesforce field, such as `NumberOfEmployees`.
3.  Click **Save and review** → **Confirm**.

The same Employee count check applies to record subset (SOQL) import mappings. Fields that your SOQL query selects through a relationship (for example, `Parent.Foo__c`) don't show the decimal-places warning.

### I removed and re-added my Salesforce source in Audiences and my field mappings are gone — how do I restore them?

Field mappings cannot be recovered once a Salesforce import is removed. The mappings are tied to the specific import configuration — when that import is deleted and a new one is created, the previous mappings are not retained. There is no restore or mapping-history option, so you will need to add the fields back manually.

**To re-add your field mappings:**

1.  Open **All People** or **All Companies** and click the **Sources** tab.
2.  Find your Salesforce import and click the **⋮** (three-dot) menu next to it.
3.  Select **Settings**, then open the relevant object import (for example, Contacts or Accounts).
4.  In the field-mapping section, add each field you previously had configured.
5.  Click **Save and review** → **Confirm**.

The fields will appear as filter options after the next incremental sync.

**To avoid this in the future:** If your Salesforce connection has a permissions issue, do not remove the Salesforce source from Audiences — removing it deletes the import configuration and field mappings along with it. Instead:

-   Fix the permissions directly in Salesforce — update the connected user's profile or permission sets in Salesforce Setup.
-   If the connection itself needs to be refreshed, use **Reconnect** on your Salesforce connection under **Settings → Connections** in Clay. This reauthorizes the OAuth credential without affecting your Audiences import configurations or field mappings.

### Can I see when the weekly full sync is scheduled, or trigger it manually?

No. The Clay UI shows only that the Salesforce full sync runs weekly — it does not display the exact day or time the next full sync is scheduled for your workspace. The timing is assigned automatically per workspace and is not shown in the interface.

There is no self-serve option to trigger a full sync manually. If you need an expedited full sync — for example, to pick up formula field updates that are not captured by incremental syncs — contact Clay support.

**Workaround for specific records:** The incremental sync (every 15 minutes for Enterprise, once daily for Growth) picks up any Salesforce record whose `SystemModstamp` has been updated. To re-sync specific records sooner, make a small edit to those records in Salesforce — for example, add and remove a space in any field. This updates `SystemModstamp` and Clay will pick up those records on the next incremental sync, without waiting for the weekly full sync.

### What does the API usage percentage on my Salesforce settings page mean? Is that all Clay's usage?

No. The **API usage** card on your Salesforce source settings page in Audiences shows your Salesforce org's **total** API usage. That total covers every integration, connected app, and user in your Salesforce org, not just Clay. If the card shows, for example, 14%, that's your whole org's usage. It doesn't mean Clay made 14% of your org's calls.

How the Salesforce API usage card works:

-   **Where the numbers come from:** Clay reads your org's daily API request limit and remaining requests directly from Salesforce. Clay doesn't calculate these numbers itself.
-   **What the card shows:** A percentage ring labeled **API usage** with the subtitle **Last 24 hours**, plus a **Calls used** count shown as used / limit (for example, `14,032 / 100,000`).
-   **How fresh it is:** Clay caches the figure for up to 15 minutes, so the card can be up to 15 minutes behind what Salesforce shows.

**Why Clay shows your org's total Salesforce API usage:** Your Salesforce daily API request limit is shared by everything connected to your org. If other tools use up most of the limit, Clay's Salesforce sync is affected too. Clay pauses the Salesforce Audiences sync when your org has used more than 90% of its daily API request limit. See [Why is my Salesforce sync paused because of API limits?](#why-is-my-salesforce-sync-paused-because-of-api-limits-is-there-a-workaround) below.

**To see what's using the rest of your Salesforce API quota,** ask your Salesforce admin to open **Setup → System Overview → API Usage** in Salesforce, or run Salesforce's API usage report. Both show which integrations and users are making calls.

### I just connected Salesforce to Audiences and saw a big spike in API calls. Did Clay cause it?

Probably not. Connecting a Salesforce account to Audiences doesn't import any records by itself. Until you set up an import, the Salesforce source page shows **No records added**, and Clay doesn't pull any Salesforce records. Before an import exists, the only Salesforce request Clay makes is a small one that reads your org's API limits to fill in the **API usage** card. Clay caches that result for up to 15 minutes.

If the **API usage** card shows a large number right after you connect, remember that the card shows your whole Salesforce org's usage over the last 24 hours, across every app and integration, not just Clay. To find out which integration or user made the calls, ask your Salesforce admin to open **Setup → System Overview → API Usage** in Salesforce. See [What does the API usage percentage on my Salesforce settings page mean?](#what-does-the-api-usage-percentage-on-my-salesforce-settings-page-mean-is-that-all-clays-usage) above.

**When Clay starts pulling records from Salesforce:** only after you click **Add records** on the Salesforce source page, choose the object and records to import, and click **Confirm**. After that, the Salesforce sync in Audiences runs as follows:

1.  **First sync:** a full import of every record in the import you set up.
2.  **Incremental syncs:** run every **15 minutes** on Enterprise plans, or once **daily** on Growth plans. Each one pulls only records whose `SystemModstamp` changed since the last sync.
3.  **Full sync every 7 days:** re-reads every record in the import to catch anything the incremental syncs missed.

The first import and the weekly full sync use Salesforce's **Bulk API 2.0**. Bulk API 2.0 processes records in large batches, so Clay makes far fewer API calls than the number of records it imports. For more on sync schedules and API methods, see [Importing from Salesforce](#importing-from-salesforce).

### Why is my Salesforce sync paused because of API limits? Is there a workaround?

If your Salesforce source in Audiences shows **Paused** with the message "Your Salesforce account has reached 90% of its API request quota. Clay will automatically resume this sync once the quota refreshes," Clay has stopped importing Salesforce records to protect your org's remaining API capacity. This is a fixed safeguard, not an error:

-   **Threshold:** Clay pauses the Salesforce Audiences sync when your Salesforce org has used more than 90% of its daily API request limit (less than 10% remaining). The 90% threshold is the same for every workspace and can't be changed.
-   **Automatic resume:** While the sync is paused, Clay re-checks your Salesforce API usage about every 15 minutes and resumes the sync on its own once usage drops back below 90%. There is no manual override to resume the sync while your org is still above the threshold.
-   **What stops:** New and updated Salesforce records (for example, Accounts) stop flowing into Audiences, so segments built on that Salesforce source — and any workflows triggered by those segments — don't receive new members until the sync resumes. Records already imported remain in Audiences.
-   **What isn't affected:** Data you send into Clay tables through a webhook doesn't go through the Salesforce Audiences sync, so webhook-fed tables keep receiving records while the Salesforce sync is paused.

**Find what's using your Salesforce API quota.** Clay's Salesforce Audiences sync is usually a small share of your org's API usage — after the initial import, the incremental sync only pulls records that changed since the last sync, in batches. If your org stays above 90%, ask your Salesforce admin to open **Setup → System Overview → API Usage** in Salesforce to see which integrations or users are consuming the quota, then reduce that call volume (for example, by batching updates from another integration or workflow). Once your org's usage falls below 90%, the Clay sync resumes automatically.

### Why is my Salesforce Audiences import failing with "Salesforce Bulk API job failed. Records processed: 0"?

The error **"Salesforce Bulk API job [ID] failed. Records processed: 0"** means Salesforce reported the Salesforce Audiences import job as failed or aborted before it processed any records. Your Salesforce source shows **Error** in the **Sources** tab. The same message appears whether the failed job was the initial full import, the weekly full sync, or an incremental sync.

A SOQL query can pass Clay's **Preview** / **Test** step and still fail in the import job. Preview runs your query through Salesforce's standard REST API and returns at most 100 records, while the import job runs the query as a Salesforce Bulk API 2.0 job. On incremental syncs, Clay also adds a `SystemModstamp > <last sync time>` condition to your `WHERE` clause.

Sub-selects (semi-joins) such as `Id NOT IN (SELECT AccountId FROM Contact)` are supported in Salesforce record subset queries, so you don't need to remove them.

**To troubleshoot a failed Salesforce Audiences import:**

1.  Copy the SOQL query from your Salesforce import settings.
2.  Run it in Salesforce's Developer Console (**Setup → Developer Console → Query Editor**). If Salesforce returns an error there, fix the query (for example, a misspelled field name, a missing `__c` suffix on a custom field, or a field your connected Salesforce user can't access) and save the updated query in your import settings.
3.  If the query runs in the Developer Console but the Clay import still fails, contact Clay support and include the link to the failing import.

### Troubleshoot Salesforce connection access

If `Continue` shows **You do not have the proper access for this app account**, check access to the **Connected Salesforce account** shown in Audiences. A SOQL preview can succeed before Clay checks whether you can use that connection to set up the import.

If the connection is restricted, ask its owner or a workspace admin to open it under `Settings` → `Connections` and add you or your group under `Specific people and groups`. After they save, retry `Continue`. See [Access settings for connections](https://university.clay.com/docs/access-settings-for-connections) for Enterprise sharing options.

### Why does my Salesforce SOQL query time out with "Your query request was running for too long"?

When you set up a Salesforce **Record subset** import in Audiences, the **Preview** pane can show **"Salesforce rejected the SOQL query: Your query request was running for too long."** This timeout comes from Salesforce, not from Clay. Your Clay connection to Salesforce is working. Salesforce stops a SOQL query that runs for longer than about two minutes and returns this error (Salesforce's `QUERY_TIMEOUT` error) to Clay.

A SOQL query usually times out because its `WHERE` clause isn't selective. Salesforce can't use an index for the filter, so it scans every record of the object. That happens most often on large objects, such as a Contacts object with millions of records. Custom fields aren't indexed by default, so a filter on a custom checkbox field like `WHERE My_Custom_Checkbox__c = TRUE` usually forces Salesforce to scan every Contact.

To make a SOQL record subset query fast enough for Salesforce to finish:

1.  **Add a filter on an indexed field.** Standard fields such as `Id`, `CreatedDate`, and `SystemModstamp` are indexed. For example, add `AND CreatedDate = LAST_N_YEARS:2` to the `WHERE` clause next to your custom field filter.
2.  **Or ask your Salesforce admin to index the custom field.** Your Salesforce admin can ask Salesforce Support whether a custom index can be added to the field you filter on.
3.  **Check the query in Salesforce.** Your Salesforce admin can run the query through Salesforce's **Query Plan** tool in the Developer Console. The tool shows whether Salesforce can run the query selectively, using an index.
4.  **Run Preview again in Clay.** When the query is selective, the Preview pane shows matching records instead of the timeout error.

**Why does turning on Import sync for a record subset import say "Salesforce took too long to complete this query"?** When you turn on **Import sync** for an existing Salesforce **Record subset** (SOQL) import and save, Clay first asks Salesforce to count the records your SOQL query returns. The save stays pending while Clay waits for the count, for up to 3 minutes. If Salesforce doesn't finish the count within 3 minutes, or Salesforce times out the query, Clay doesn't save the change and shows **"Salesforce took too long to complete this query. Narrow the query and try again."** To fix it, make the query more selective using the steps above (for example, add a filter on an indexed field such as `CreatedDate`), then turn on **Import sync** again. Saving a record subset import that already has Import sync on, or saving with Import sync off, doesn't run this count.

**Why doesn't Contacts show a record count in the object type list?** In the **Add records from Salesforce** object type list, each object shows a record count under its name (for example, "420,633 records"). Clay gets that number by asking Salesforce to count every record of the object. On a very large object, the count query can take too long to finish, and Clay then shows no number under that object. A missing count doesn't mean your Salesforce setup or your Clay connection has a problem.

### Why does my Salesforce SOQL query show "Field aliases are not supported"?

This applies to Salesforce **Record subset** (SOQL) imports in Audiences. Clay checks your SOQL query before sending it to Salesforce. If two fields in the `SELECT` list aren't separated by a comma, Clay reads the second field name as an alias for the first, and the query stops with **"Field aliases are not supported."**

For example, the comma after `Example_one__c` is missing in this query, so Clay treats `Example_two__c` as an alias:

```sql
SELECT Id, Name, Example_one__c Example_two__c, SystemModstamp, IsDeleted
FROM Account
```

**Fix:** Put a comma between every field in the `SELECT` list (`Example_one__c, Example_two__c`), then preview the query again. Audiences SOQL queries don't support field aliases, so list each field by its Salesforce API name only. In a long field list, check the end of each line for a missing comma.

### Why do some of my Salesforce Lead records not appear as separate person records in Clay?

When Salesforce data syncs into Audiences, Leads and Contacts are not always separate Clay person records. Clay applies a built-in record-matching rule using the `ConvertedContactId` field on Lead records.

**How it works:**

- **ConvertedContactId check** — If a Lead has a `ConvertedContactId` value, Clay adds that value as an additional external record ID alias on the Lead (alongside the Lead's own `00Q…` Salesforce ID). Clay then checks whether any Contact in your Audiences shares that same external ID (the `003…` value). If a match is found, the Lead and Contact resolve to the same Clay person — not two separate records.
  - If the Contact already exists in Clay, the Lead's data is merged into that existing person record.
  - If the Lead syncs first (before the Contact exists), a single Clay person is created carrying both the `00Q…` Lead ID and the `003…` Contact ID as aliases. When the Contact syncs later, it lands on that same person via the shared alias.

- **Multiple Leads → same Contact** — If two Lead records both have a `ConvertedContactId` pointing to the same Contact, both Leads collapse into that one Clay person record. Only the Lead with the direct conversion pointer is surfaced in Clay; the other Lead is absorbed because both share the same `003…` external ID alias.

- **A Lead without `ConvertedContactId` does not merge this way** — Without a conversion pointer, no shared alias is created. That Lead appears as its own Clay person record unless a separate matching condition applies (for example, a shared profile URL resolved via entity resolution).

- **Email address is not part of this initial import matching** — Different email addresses on two Lead records that point to the same Contact are irrelevant to the `ConvertedContactId` matching step. The `003…` alias is the sole key — not email, phone, or profile URL.

**To investigate a missing Lead record:** Check whether the Lead has a `ConvertedContactId` value in Salesforce. If it does, look for a Contact in your Audiences whose Salesforce external ID matches that `003…` value — the Lead's data will be present on that Contact person record.

**Note:** This record matching is distinct from Audiences' entity resolution (which matches by profile URL, email, or probabilistic signals). `ConvertedContactId` matching happens at import time, before entity resolution runs.

### Why does "Company LinkedIn URL" appear in my audience filters when I mapped the field as "LinkedIn URL"?

These refer to the same field. In the Salesforce import field mapping, the LinkedIn URL for accounts is labeled **"LinkedIn URL"**. In the audience filter builder, that same field appears as **"Company LinkedIn URL"** — Audiences automatically adds the "Company" prefix to distinguish it from the equivalent person-level field, which appears as **"Person LinkedIn URL"** in People audiences.

The underlying field and data are identical. If you mapped Salesforce's Account LinkedIn URL field and named it "LinkedIn URL" in your import settings, filtering on "Company LinkedIn URL" in your Companies audience targets that same mapped field.

### Why is my segment empty or not pulling leads from my Clay table or workbook?

Audience segments don't read rows from Clay tables or workbooks directly. A segment is a saved set of filters over the records already in your Audience (**All People** or **All Companies**). A segment only shows people or companies that have already been added to your Audience. This also applies to any Sequencer campaign that uses the segment as its lead source. If the leads in your table were never sent to Audiences, the segment stays empty, even when the table has rows that match its filters.

To send leads from a Clay table into your Audience so your segment fills up:

1.  Open the table that holds the leads.
2.  Click `Add enrichment` and search for `Upsert Audiences Record`. The action is listed as **Create or update Audiences record**.
3.  Choose **People** or **Companies**.
4.  Pick the lookup fields Clay uses to match existing records. For **People**, the options include **Email**, the person's professional network URL, and **Phone**. For **Companies**, the options include **Domain** and the company's professional network URL.
5.  Map the table columns you want in your Audience. Include every field your segment filters on.
6.  Run the column. Clay creates a new Audience record when no match is found and updates the matching record when one is found.
7.  Open **All People** (or **All Companies**) and confirm your leads appear.

Your segment then picks up the new records automatically on its next refresh, as long as the mapped values match the segment's filters. Segments refresh about every 20 minutes on Enterprise plans and about every 60 minutes on Launch and Growth plans. See [Does Audiences update automatically?](#does-audiences-update-automatically). If the leads show in **All People** but not in the segment after that, compare the segment's filters with the values you mapped.

**Sequencer campaigns built on a segment:** a launched campaign enrolls new segment members on its own. During the first hour after launch, a one-time catch-up run enrolls them. After that, new members are enrolled on the campaign's daily enrollment run.

**To keep this from happening as you build more campaigns and workbooks:** add an `Upsert Audiences Record` column to every new table whose leads should land in a segment, and run it before you launch the campaign. You can also send a table's rows to your Audience with **Continue → Save to People** or **Save to Companies**. See [Sending data from Clay table](#sending-data-from-clay-table).

### How do I add leads with no email from my Clay table to Audiences?

If you want a master list in Audiences of the leads you couldn't find an email for, send those rows to your Audience using a lookup field other than email. This applies to workspaces with access to Audiences (see **Plan availability** at the top of this page).

**Why rows with no email are left out:** the `Create or update Audiences record` column (listed as **Create or update Audiences record**) finds or creates each Audience record using the lookup fields you pick. If **Email** is the only lookup field and a row's email is blank, that row isn't added to your Audience. When every selected lookup field is empty on a row, the cell shows the error `All lookup field values are empty` and no Audience record is created for that row.

**Which lookup fields you can use for People:** **Email**, the person's professional network profile URL, and **Phone**. You can't look people up by name, so a lead needs at least one of these values before `Create or update Audiences record` can add it to your Audience.

**To add leads with no email by professional network profile URL:**

1.  In the table, add a second `Create or update Audiences record` column for **People**, or duplicate your existing one. Your existing email-based column stays as it is.
2.  In **Lookup fields**, select the professional network profile URL field and map it to the table column that holds each person's profile URL. Map the same Audience fields as your email-based column.
3.  Add a run condition (**Only run if**) so the new column runs only when the email column is empty and the profile URL column is not empty. Rows that already went into your Audience by email skip the new column, so they aren't added twice.
4.  Run the new column on the table.
5.  Open **All People** and confirm the leads with no email now appear.

Repeat these steps in each table that holds leads you want on the same master list.

**Alternative — select more than one lookup field on one column:** if you select both **Email** and the profile URL field as lookup fields on the same `Create or update Audiences record` column, Clay skips any lookup field that is empty on a row and uses the remaining ones. The cell only shows `All lookup field values are empty` when every selected lookup field is empty on that row.

**Leads with no email and no profile URL:** these rows can't be added to your Audience yet. Run an enrichment that finds the person's professional network profile URL (or phone number) first, then run the `Create or update Audiences record` column again on those rows.

**How profile URL matching handles different formats:** before matching on the professional network profile URL, Clay normalizes the URL on both sides. It lowercases the URL and ignores `http`/`https`, `www.`, `m.` and country subdomains (such as `uk.`), query strings, `#` fragments, and trailing slashes, and it converts legacy `/pub/` profile URLs to `/in/` URLs. So the same profile written in different formats matches one Audience record. Two different profile slugs for the same person (for example, an old custom URL and a new one) are treated as different values and create separate Audience records. To avoid this, map the same profile URL column in every table you send to Audiences. Email lookups are matched after lowercasing and trimming spaces.

### Why doesn't my Clay table appear in the Person source filter?

The **Person source** filter lists each source by its display name. If you sent records from a Clay table to Audiences using **Continue → Save to People**, look for the table's display name in the Person source dropdown — the same name that appears in the **Source** column on each record.

Tables that have a `Create or update Audiences record` column configured for People also appear in the **Person source** filter by the table's display name — look for the table's name in the same dropdown. (The equivalent filter for Companies audiences shows tables that have a `Create or update Audiences record` column configured for Companies.) If your table still doesn't appear in the dropdown after checking both display names, contact Clay support.

### How do I find which Clay table a lead in Audiences came from?

Each record in Audiences has a **Source** column that shows the display name of the data source the record originated from. For records sent to Audiences from a Clay table (via **Continue → Save to People** or **Save to Companies**), the Source column displays the table's name.

The Source column is plain text — there is no direct link from the Source column to open the originating table. To open the table, use its name to find it in your workspace's tables list.

**Note:** To filter your audience to show only records that came from a specific table, use the **Person source** filter — see [Why doesn't my Clay table appear in the Person source filter?](#why-doesnt-my-clay-table-appear-in-the-person-source-filter) above.

### My CRM is messy. Should I clean it up before setting up Audiences?

You don't need a clean CRM to get started — CRM cleanup is often the first use case Audiences enables. A common approach: sync your existing CRM, run professional network enrichments to refresh contact data, use the enriched identifiers to surface duplicates, then build further enrichments from there.

### Does Audiences update automatically?

Yes. Audience segments refresh automatically as records enter or exit your filter criteria. You don't need to refresh a segment by hand. Segment membership refreshes on a recurring cycle, not instantly:

-   **Enterprise plan:** segment membership refreshes about every 20 minutes.
-   **Launch and Growth plans:** segment membership refreshes about every 60 minutes, so a change can take up to about 80 minutes to show in a segment.

How often your CRM and data warehouse data reaches Audiences in the first place depends on your plan:

-   **Enterprise plan:** CRM and data warehouse **imports** (CRM → Clay) run every 15 minutes.
-   **Growth plan:** CRM and data warehouse **imports** run daily, so CRM changes reach your segments after that daily import.

The 15-minute (or daily) cadence applies to the **import direction only** — it reflects changes from your CRM in Clay. The reverse direction — exporting enriched data from Clay back to Salesforce — runs on a **separate 24-hour schedule**. See [I enriched data in my Audience. Why hasn't it appeared in Salesforce yet?](#i-enriched-data-in-my-audience-why-hasnt-it-appeared-in-salesforce-yet) for details.

Enrichments configured with `Continuous Enrichment` enabled automatically process new records entering a segment, typically within 15 minutes. No manual runs are required after initial setup.

### What updates automatically in an Audience: new records, segment membership, or record data?

When people say an Audience "updates constantly," they can mean three different things. Audiences handles each one differently:

-   **Segment membership — automatic for every source.** Audience segments are filter-based. Each segment recalculates its membership from every record's current data, so a record joins the segment when it starts matching the filters and leaves when it stops matching. This applies no matter how the record got into Audiences — Clay search, Clay table, CSV, CRM, or data warehouse. See [Does Audiences update automatically?](#does-audiences-update-automatically) for how often segments refresh.
-   **New records — depends on the source.** Only sources that re-run or sync bring in new records on their own. Existing search sources with live search enabled re-run once a day. Searches saved through a workflow write new results when the workflow runs.
-   **Field data on existing records — never automatic.** Audiences doesn't re-enrich records in the background. A record's fields change only when something writes to them: a CRM or data warehouse sync, a CSV re-import, re-running a Clay table send or `Upsert Audiences Record` column, or an enrichment workflow that writes back to the record.

The following table shows how each Audiences source keeps records up to date:

| Source | New records added automatically | Field data on existing records refreshes automatically | Segment membership updates |
|---|---|---|---|
| Existing live search source | Yes — when live search is on | No | Yes |
| Search saved through a workflow | When the workflow runs. New workflows start without a schedule. | Depends on the **Write to Audiences** settings | Yes |
| Salesforce or HubSpot | Only with **Import sync** turned on | Only with **Import sync** turned on | Yes |
| Data warehouse (Snowflake, BigQuery, Databricks, Redshift) | Yes — on each sync | Yes — on each sync | Yes |
| Clay table | No — records are written each time you send the table or the column runs | No — re-run the send to update | Yes |
| CSV upload | No — one-time import | No — re-import an updated file | Yes |

### How do I keep my own TAM up to date in Audiences?

If you brought your own total addressable market (TAM) list into Audiences instead of building it from a Clay search, how it stays current depends on where the list comes from:

-   **Salesforce or HubSpot:** Turn on **Import sync** for the source (click **⋮** next to the source → **Settings** → **Import sync**). New and changed CRM records then flow into Audiences every 15 minutes on Enterprise plans, or once daily on Growth plans.
-   **Data warehouse:** Incremental sync brings in new and changed rows on each sync. See [Importing from Snowflake](#importing-from-snowflake) and [Importing from Google BigQuery](#importing-from-google-bigquery) for sync timing.
-   **Clay table:** A table send is a snapshot of the table at the time it runs. To keep it current, re-run the push — for example, schedule the table and use an `Upsert Audiences Record` column. `Upsert Audiences Record` matches existing records on identifiers such as email, professional network URL, or phone for people, and domain or professional network URL for companies, so re-running it updates changed fields instead of creating duplicates.
-   **CSV:** CSV imports don't sync. Re-import an updated file using the same **Unique identifier** column to update existing records.

For any source, two practices keep a TAM Audience accurate:

-   **Use filter-based criteria for segments** (for example, industry, employee count, and country), so segment membership corrects itself whenever record data changes.
-   **Fill missing or stale fields with an enrichment workflow.** Create a segment of records where a field is empty, connect an enrichment workflow to it, and write the results back to the records. Records drop out of that segment as their fields get filled in.

To also catch companies that are new to your market, set up a Find Companies search with the same criteria as your TAM and [save it through a workflow](#importing-from-people-and-companies-search).

### Do people in my Audience update automatically when they change jobs?

A person's saved title and company field values stay the same until a source or workflow writes updated values. The **Job Change** signal records the event and surfaces the company in the **Companies of job changers** segment.

In workspaces where current and former company tracking is enabled, a **Job Change** signal (or Salesforce moving a Contact to a new Account) does update the person's company *links*: the old company is marked **Former** and the new one **Current**. See [How does Audiences know whether a person's company is current or former?](#how-does-audiences-know-whether-a-persons-company-is-current-or-former).

Title and company field values can change when:

-   a CRM or data warehouse sync brings in updated data — which only reflects a job change if your CRM or warehouse already has it,
-   you re-run a Clay table send or `Upsert Audiences Record` column with new data, or
-   an enrichment workflow writes new data back to the record.

To catch job changes proactively, connect a workflow to your People segment that periodically re-enriches people (or reacts to the Job Change signal) and writes the updated company and title back to the record. Once the new data is written, filter-based segments such as "people at target accounts" adjust automatically.

### Why is a table connected to my audience segment updating Salesforce on its own?

Sending an Audiences segment to a Clay table with **Add to workbook** isn't a one-time push. The table stays connected to the segment, and new records that join the segment later are added to the table automatically. The **Send to workbook** dialog has no option to make the send one-time.

**Note: `Add to workbook` isn't available in every workspace.** It's turned on per workspace. If you need it, contact Clay support.

New rows that arrive from a connected segment behave like any other new rows in the table: every column with auto-run turned on runs for them. If the table has a Salesforce **Update Record** column with auto-run on, Clay writes to Salesforce each time new records join the segment, even if nobody has opened the table recently. In Salesforce field history, those changes show your Clay integration user as the user who made them.

**To see which tables a segment feeds:**

1.  Open the segment in Audiences.
2.  Click **Send** in the top right.
3.  The **Send** sidebar lists every connected table under **Tables**. Click the **⋮** menu on a table card to **Open table**, **Rename**, or **Delete** it.

The **Send** sidebar has no pause or disconnect option for a connected table. To stop a connected table from writing to Salesforce without deleting the table, open the table and do one of the following:

-   **Turn off auto-run on the Update Record column** to stop only the Salesforce writes. New segment records still arrive in the table, but they're no longer pushed to Salesforce.
-   **Turn off auto-run for the whole table** in the table toolbar to stop every action column from running on new rows. New segment records still arrive in the table.

### Why did my uploaded list show up in the wrong segment (or in every segment)?

When you upload a CSV or add any other data source in Audiences, the records go into your overall People or Companies audience (**All People** or **All Companies**). They are not added to the segment you happen to be viewing. The import asks only for the record type (**People** or **Companies**); you can't pick a destination segment.

A segment is a saved, filtered view of that overall audience, not a separate list. A segment's records are whatever matches its filters. A segment with no filters shows every record in the audience. For example, if you create a **Customers** segment and a **Net New Accounts** segment without adding filters, then upload your customer list, both segments show the same full list. Nothing was mapped to the wrong place; neither segment has filters to tell the companies apart.

**To split an uploaded list into separate segments:**

1.  Open the segment (for example, **Customers**) from the left sidebar.
2.  Click **Filters**, then click **+ Filter** (or **+ Filter group**).
3.  Choose a field from one of the filter categories, such as **Company attributes**, **Company Signals**, **People attributes**, or **People Signals**. For example, to keep only the companies from your customer upload, pick **Sources** and select your CSV import by the name you gave it. Or use a CRM field such as **Account Type** set to `Customer`.
4.  Click **Save filters** to save the filters to the segment. To save the filtered view as a new segment instead, open the dropdown next to **Save filters** and select **Create segment**.
5.  Repeat for the other segment (for example, **Net New Accounts**) with filters that exclude your customers.

As you add or change filters, the **Total records** count at the top of the segment updates live to preview how many records match. Click **Save filters** to keep those filters on the segment. See [Creating an audience](#creating-an-audience) for how filters and filter groups work.
### Why did my segment's filters reset or disappear?

Audiences segment filters only persist after you click **Save filters**. If you added filters to a segment but didn't save them, the segment still has its last saved filters (or no filters, if it was never saved with any) — so when you come back, the filters look like they were cleared and the record count goes back up. Clay doesn't reset or remove saved segment filters on its own.

Unsaved filters can't be restored. To fix the segment, add the filters again and click **Save filters** before closing or refreshing the tab or leaving Audiences. See [Saving filter changes to a segment](#saving-filter-changes-to-a-segment) for how saving works.

### Why didn't my audience count change after I tightened my search filters?

By default, audience searches (Find People and Find Companies sources) use **Add new results** mode — the search only adds net-new contacts going forward and never removes contacts from an earlier, broader search. To narrow your results, use the **Replace existing results** option when saving.

When you edit a search's criteria and click **Save**, a dropdown appears with two options:

-   **Add new results**: keeps the current results and adds contacts that match the updated criteria.
-   **Replace existing results**: discards the current results and rebuilds the segment using only contacts that match the updated criteria (contacts previously imported are excluded to avoid re-importing them).

To work with only the narrower set, open the search, tighten your filters, click **Save**, and select **Replace existing results**.

### Why did my people (or companies) search audience count keep growing without any changes?

If an existing Find People or Find Companies source keeps adding records even though its criteria are unchanged, check whether live search is on. Live search re-runs the search **once per day** and adds any new matching contacts or companies. This runs independently of any signal cadence you have set on the audience: a monthly signal and a daily live search are entirely separate schedules. Turning off or modifying the signal does not stop the live search from running.

To stop the audience from growing, turn live search off: click the **⋮** menu next to the search source in the audience sidebar, or go to the **Sources** tab of **All People** or **All Companies**, click **⋮** next to the source row, and select **Turn live search off**. Contacts already imported remain in your audience — only new daily additions stop. You can always turn live search back on later if you want to resume continuous sourcing.

### Does a live search keep adding new people after I save it to Audiences?

Yes. While live search is enabled on an existing source, it continues to add new matches after the original batch. Clay re-runs the search every 24 hours, counted from when you first imported it (not at a fixed time of day). Each run adds people or companies who newly match the search criteria to **All People** or **All Companies**, and skips anyone the search already imported.

**New live search matches flow into segments filtered on the search.** Every record a live search adds is tagged with that search as its source. A segment that filters on the search using the **Origin source** filter picks up the new matches automatically on its next refresh — no manual step is needed.

To stop a live search from adding new matches, open the segment, click the **⋯** menu next to the segment name, and select **Turn live search off**.

### Why does my live search segment have more people per company than my "People per company" limit?

For an existing Find People source with live search enabled, the **People per company** limit applies to each live search run. It doesn't cap the total number of people from a company in your segment. Each daily live search run skips everyone the search already imported, then adds up to your **People per company** limit of *new* matching people at each company. Each run also adds people who newly match your search criteria, for example after their profiles update.

For example, if you set **People per company** to 10 and a company has 30 matching people:

-   **Import day:** up to 10 people from that company are added.
-   **Day 2 live search run:** up to 10 more people from that company are added (up to 20 total).
-   **Day 3 live search run:** up to 10 more people from that company are added (up to 30 total).

The limit also doesn't cap how many people are added per day overall. Each run can add up to 10 people at *every* matching company, so a segment can grow by far more than 10 people a day.

**People per company** can be set from 1 to 100. If you leave it blank, there's no per-company limit. There's no setting that makes **People per company** a total cap across live search runs.

To keep at most your **People per company** limit from each company, turn live search off after the first import: open the segment, click the **⋯** menu next to the segment name, and select **Turn live search off**. People already imported stay in your audience. When live search is on, a pulsing dot appears in the segment header.

**Note:** This differs from a Find People source in a Clay table. A table source counts the people it has already imported from each company, and stops importing from a company once that company reaches the **Limit per company** cap. See [Find People](find-people-overview.md).

### How do I see the original criteria of a search I saved to Audiences?

When you open a segment created from a saved Find People or Find Companies search, the page shows the segment's records and how many were saved to **All People** (or **All Companies**), but not the search filters. To view the original search criteria:

1.  Open the segment created from the search.
2.  Click the **⋯** menu next to the segment name.
3.  Select **Edit search**. If you don't have permission to edit segments, this option is labeled **View search**.

The search panel opens with the full search setup, including filters, target companies, excluded people, and result limits.

### How do I check when a live search last ran?

The segment page for a live search doesn't show when the search last ran. To check a live search's status and last run time:

1.  In Audiences, open **All People** (or **All Companies**).
2.  Click the **Sources** tab.
3.  Find the row for your search source.

The **Status** column shows one of the following:

-   **On** — live search is enabled and waiting for its next daily run.
-   **Importing** — a live search run is in progress.
-   **Error** — the last live search run failed.
-   **Off** — live search is turned off.

The **Last import sync** column shows when the live search last ran.

### Can I sync an audience to multiple ad platforms?

Yes — you can add multiple ad platforms to a single audience sync. After your initial sync is active, an **Expand your reach** section appears on the Sync tab. Click **Add** next to any available platform to configure field mappings for that provider. The new platform will sync on the same schedule as your existing provider.

### How do I send audience records to another tool?

Connect a [workflow to your segment](#connecting-a-workflow-to-a-segment) and add an action for your destination. Map the Audience fields and enrichment outputs to that action's inputs, test the workflow on a small set of records, and check the destination before running the whole segment.

You can also export straight from a segment with Workflows. On the `Exports` tab of `All People` or `All Companies`, click `Add workflow export` to start a workflow that reads a segment on a schedule, weekly by default, and ends in an export step where you choose the action that writes the records out.

See [Workflows](https://university.clay.com/docs/workflows) for supported triggers, enrichment actions, and run controls.

### Send an Audience segment to Snowflake

For a scheduled export, [connect a workflow to your segment](#connecting-a-workflow-to-a-segment) and add a Snowflake action to write the records. Use a stable matching key with [**Create or update row**](snowflake-integration.md#action-create-or-update-row-upsert) to update existing Snowflake rows and insert new ones. The Snowflake action requires an Enterprise plan.

If your workspace has **Add to workbook**, you can also send the segment to a connected table and add **Create or update row** as an enrichment column. New segment records flow into the table automatically. To write changes from existing table rows, enable [Auto-run](auto-run.md) for the table and the action column, turn off **Keep existing results**, and test that a changed mapped value reaches Snowflake before running the full segment. Each row that runs uses one Action, including during the initial backfill. **Run in batches** reduces the number of Snowflake requests while keeping the per-row Action cost.

For a one-time transfer, [download the segment as CSV](#how-do-i-export-an-audience-segment-to-csv-or-excel) and load it into Snowflake. The CSV download uses [zero Actions or Data Credits](actions-data-credits.md#does-csv-export-consume-an-action).

### How do I export an audience segment to CSV or Excel?

You can export a saved segment in Audiences to a CSV file with **Export to CSV**. CSV exports support up to 100,000 records per segment. Audiences exports to CSV only, not to an Excel (.xlsx) file — open the downloaded CSV in Excel or Google Sheets.

Workspace Admins and Editors can start a CSV export; Workspace Viewers can't. **Export to CSV** works from saved segments only — it isn't available on **All People** or **All Companies**, so create a segment first.

**To export an audience segment to CSV with Export to CSV:**

1.  Open the segment in Audiences.
2.  Click **Send** → **Export action** → **Export to CSV**.
3.  Optionally change the **File name** and choose which fields to include under **Fields**. The fields default to the columns currently shown for the segment.
4.  Click **Start export**.
5.  The export runs in the background, and you aren't notified when it finishes. To download the file, click **Exports** in the left sidebar, find your export, click **…** on its row, and select **Download**. **Download** stays disabled while the export is still processing.

**If your segment has more than 100,000 records:** the CSV export shows "CSV exports support up to 100,000 records. Narrow your segment filters and try again." Add filters to bring the segment to 100,000 records or fewer, or export the records through a Clay table instead, as described below.

**To export an audience segment to CSV through a Clay table:**

1.  Open the segment in Audiences and click `Enrich`.
2.  Click **Add enrichment table**. (In some workspaces, the enrichment panel shows a `+` button instead — click it and select **Create enrichment table**.) You don't need to add enrichment columns.
3.  Open the new table, make sure no rows are selected, then click **Tools**, open the **Export** tab, and click **Download CSV**.

Workspace Admins and Editors can create the enrichment table; Workspace Viewers can't. See [Exporting your Clay table as CSV](csv-import-overview.md#exporting-downloading-your-clay-table-as-csv) for what the downloaded file includes.

**If the list came from a people or companies search:** you can also run the search again and save the results to a Clay table instead of to Audiences. In the search, click **Continue** and choose **Save to new table** (or **Save to new workbook and table**) instead of **Save to People** or **Save to Companies**. Then download the table with **Tools** → **Export** → **Download CSV**.

### How do I reuse an archived run from a legacy enrichment table?

If your legacy Audience enrichment table has archived runs, click **View archive** and select a run. The archive is read-only and loads up to 1,000 rows in the preview. To start a CSV export of the whole archived run, click **Export full archive** in the toolbar.

To reuse the values without running the enrichment again, [import the rows you need into a Clay table](csv-import-overview.md#importing-a-csv-into-clay). If the export contains the original **Audiences ID** values, keep those IDs. Add **Update Audiences record**, choose the matching **Record type**, map the ID column to **Record Id**, and map the values to existing Audience fields. This updates records that already exist in that Audience. See [Using Audiences from a Clay table](#adding-enrichments) for the table actions.

Archived Audience records can be restored from **Archived** in Audiences. A legacy enrichment run archive remains a read-only view.

### What happens to a contact's ad targeting when they become a customer?

If your segment has an exclusion condition (e.g., Account Type ≠ "Customer"), the contact is automatically **removed** from the synced ad audience as soon as that condition is met. See [Clay Ads](https://university.clay.com/docs/clay-ads) for platform-specific guidance.

### Why is my professional network audience sync showing "Audience failed to sync to Ad destination"?

The professional network requires at least **300 matchable records** before it accepts an audience upload. Clay validates this count before sending any data to the professional network — if your segment produces fewer than 300 matchable entries after validation, Clay stops the sync and shows **"Audience failed to sync to Ad destination"** in the Sync panel. The detailed error message shows the exact count your sync produced.

**What counts as matchable:** Not every record in your segment counts toward the 300. For contact audiences, the professional network matches on email address — contacts without a mapped email value are excluded from the matchable count. For company audiences, the professional network matches on company name, company domain, company website, or professional network company page URL — companies missing all of these identifiers are not counted.

**To resolve this:** Widen your segment to include more contacts or companies, or map additional identifier fields so more records qualify as matchable. Then follow the steps to [restart the failed sync](https://university.clay.com/docs/clay-ads#how-do-i-restart-a-failed-ad-sync).

### Will my Salesforce Account ID appear on web visitor records?

Yes — this is expected behavior. When a web intent visitor's company domain matches the domain of a Salesforce Account you have synced into Audiences, Clay merges the two into a single entity using normalized domain matching. Salesforce Account data — including the Account ID — becomes available on that unified company record automatically.

For this to work, you need both:

-   Salesforce Accounts synced into Audiences with website domain fields mapped.
-   Web intent configured as a signal in your Audiences workspace.

**If visitors arrived before your Salesforce sync was connected:** Web intent records added to Audiences before you connected Salesforce may not automatically merge with existing SFDC records. To resolve this, use the **Import record matching** option in your Salesforce import settings and select domain as the match key. This matching applies to records coming in after the setting is enabled — it does not retroactively merge records already in Audiences.

### I've mapped fields to Salesforce but the data isn't syncing — why?

The most common cause is that the **Export sync toggle is off**. Even if your field mappings are fully configured and individual fields are set to "Always write," no data flows to Salesforce until Export sync is enabled. This toggle is off by default.

To enable it (admin-only):

1.  Open **All People** or **All Companies**, click the **Sources** tab, then click the **⋮** menu next to your Salesforce import and select **Settings**.
2.  Select the object tab you want to export (for example, **Accounts**).
3.  Under **Export [Object] data**, toggle on **Export sync**.
4.  Click **Save and review** → **Confirm**.

Once enabled, the first export does not run immediately — it fires at that export's next scheduled export time, which may be up to 24 hours away. See [Writing back to your CRM](#writing-back-to-your-crm) for the full schedule and behavior details.

If Export sync is enabled but **specific fields** are still not updating in Salesforce — and you see no export errors — check each field's **write rule**. A field set to **Write if empty** only sends its value to Salesforce when the corresponding Salesforce field is blank. If that Salesforce field already contains a value, Clay skips the update silently without recording an error. Your data may look correct in Audiences while those fields remain unchanged in Salesforce.

To allow Clay to overwrite existing Salesforce values for a field:

1.  Open **All People** or **All Companies**, click the **Sources** tab, then click the **⋮** menu next to your Salesforce import and select **Settings**.
2.  Select the object tab (for example, **Accounts**).
3.  Find the field that isn't updating and click the **pencil (edit) icon** next to it.
4.  Change the write rule from **Write if empty** to **Always write**.
5.  Click **Save and review** → **Confirm**.

The updated value will be pushed to Salesforce on the next export cycle (within 24 hours).

**"Bi-directional" doesn't mean every field is exported.** On your Salesforce source settings page, the **Overview** card shows **Sync direction: Bi-directional** when both **Import status** and **Export status** are **Sync on**. Even with a Bi-directional sync, the Audiences export only sends fields that are mapped to a Salesforce field and set to **Always write** or **Write if empty**. Audience fields that aren't mapped to a Salesforce field — for example, fields a workflow fills in on your Audience records — stay in Clay. To send one of those fields to Salesforce, create a matching field on the Salesforce object, map it in your Salesforce source settings, and set its write rule to **Always write** or **Write if empty**.

### When I map a Clay field to a Salesforce field, does the value show up in Salesforce automatically, and does it use credits?

**Mapping a field doesn't push its value by itself.** A Clay field mapped to a Salesforce field is written to Salesforce only when all of the following are true:

-   **Export sync** is turned on for that Salesforce object (for example, **Accounts** or **Contacts**).
-   The field's write rule is **Always write** or **Write if empty**. New field mappings default to **Never write**, which never exports the field.
-   The next scheduled Audiences export has run. Exports run once every 24 hours.

See [I've mapped fields to Salesforce but the data isn't syncing — why?](#ive-mapped-fields-to-salesforce-but-the-data-isnt-syncing--why) if a mapped value isn't appearing in Salesforce.

**Mapping a field and the Audiences export to Salesforce don't use data credits.** Credits are used when you create the value you're exporting, for example by running an enrichment or signal on your Audience records. Enrichments and signals follow standard Clay pricing.

**Writing to Salesforce from a table or workflow is billed differently.** If you write the value with a Salesforce **Create record**, **Update record**, or **Create or update record** action in a Clay table or workflow instead of the Audiences export, each action run uses 1 Action and 0 data credits. See [Actions and data credits](https://university.clay.com/docs/actions-data-credits) for how Actions are billed.

### Will a blank Audience field overwrite my Salesforce value with NULL when the write rule is "Always write"?

No. The Audiences export to Salesforce never sends blank values. Before each export, Clay drops any field whose Audiences value is blank, for both **Always write** and **Write if empty** fields, so a populated Salesforce field is left unchanged. This applies to every field type (text, number, date, and so on) and also applies when you first enable a field mapping and Clay sends all records for it.

With **Always write**, Clay replaces an existing Salesforce value only with a non-blank Audiences value.

**Workflows writing to your Audience:** The **Upsert Audiences record** workflow action has its own per-field write mode. The default, **Write unless blank**, skips blank workflow values so they don't overwrite your Audience record. **Write if empty** only writes when the Audience field is currently empty. Only the **Always write** mode writes blank values into the Audience record — and even then, the blank is not sent on to Salesforce by the Audiences export. If your Audiences workflow step has no write rule option, see [Why doesn't my Audiences workflow step show a Write rule option?](#why-doesnt-my-audiences-workflow-step-show-a-write-rule-option) below.

### Why doesn't my Audiences workflow step show a Write rule option?

The Audiences workflow **Write rule** options (**Write unless blank**, **Write if empty**, and **Always write**) are available only on Audiences write steps whose **Field mapping** (**Save your data to Audiences**) has a **Write rule** column. Audiences write steps that set write rules in the step's side panel instead of the **Field mapping** view may still show the same three rules under their previous names: **If workflow value is present** (now **Write unless blank**), **If Audience field is empty** (now **Write if empty**), and **Always** (now **Always write**). Audiences write steps added to a workflow before write rules were introduced have no write rules. These older write steps always skip blank values, even with **Ignore blank values** turned off, so they can't clear a field on an Audience record.

**Clearing a field with the Update Audiences record step:** The **Update Audiences record** workflow step has no per-field write rules. Instead, it has an **Ignore blank values** setting, which is on by default. With **Ignore blank values** on, a blank workflow value is skipped and the Audience record keeps its current value. To clear a field with **Update Audiences record**, map a blank workflow value to the Audience field and turn **Ignore blank values** off. The blank value then erases the existing value in that Audience field.

An older Audiences workflow step can't be upgraded in place. To get write rules, for example to clear a field by setting its write rule to **Always write** and mapping it to a blank value:

1.  Delete the older Audiences step from the workflow.
2.  Add a new Audiences write step to the workflow canvas.
3.  Open the new step's **Field mapping**. Each row now shows a **Workflow field**, an **Audience field**, and a **Write rule**.
4.  Map your fields again, set each field's write rule, save the step, and re-run the workflow.
5.  Open the record in Audiences to confirm the values changed.

**Why does my Audiences workflow run show success when the Audience value didn't change?** The **Fields Updated Count** in an Audiences step's output counts the fields the workflow sent to Audiences, not the fields whose stored value changed. A step that skips blank values — an older Audiences step, or a step using the default **Write unless blank** write rule — can report every field as updated while the existing Audience values stay in place.

### How does the "Write if empty" export rule decide whether to update a Salesforce field?

This applies to the Audiences **Export sync** to Salesforce Contacts and Accounts. The Export sync and its **Scheduled export rule** column are only available in workspaces that already have the native Salesforce export set up. If you don't see Export sync in your Salesforce source settings, use a [Workflow connected to your segment](#connecting-a-workflow-to-a-segment) with a Salesforce **Update Record** action instead.

The **Write if empty** rule is checked separately for each mapped field on each record, every time the scheduled export runs:

-   **The Salesforce field is blank and Audiences has a value:** Clay writes the Audiences value to Salesforce.
-   **The Salesforce field already has a value:** Clay skips that field and leaves the Salesforce value unchanged. No error is recorded.
-   **Audiences has no value for the field:** Clay writes nothing for that field.

For example, say a person's professional network profile URL is mapped to a custom Salesforce Contact field set to **Write if empty**. A Contact whose profile URL field is blank in Salesforce gets the URL from Audiences. A Contact that already has a profile URL in that field keeps its existing value.

**How Clay checks whether the Salesforce field is empty:** Clay doesn't monitor Salesforce continuously. Right before each scheduled export that includes **Write if empty** fields, Clay runs an incremental sync from Salesforce and then checks the refreshed Salesforce values. A field counts as empty when it is missing, null, or blank text. Values like `0` or `false` count as filled in.

**The Salesforce export doesn't run enrichments.** The export only sends values that are already stored in Audiences. If a record doesn't have a value for a mapped field (for example, a profile URL) in Audiences yet, the export won't look it up. Run the enrichment first, and the next scheduled export will send the value.

**Changing a field's rule doesn't push anything right away.** When you change a field from **Never write** to **Write if empty** (or **Always write**), nothing is sent to Salesforce until the next scheduled export, which runs once every 24 hours. That next export checks the field for all existing records in the export, not only records that changed recently. Export sync must be turned on for the object. If it's off, no fields are exported no matter what their rules are. See [I've mapped fields to Salesforce but the data isn't syncing — why?](#ive-mapped-fields-to-salesforce-but-the-data-isnt-syncing--why) above.

To send a record before the next scheduled export, see [How can I export records to Salesforce immediately without waiting for the 24-hour sync?](#how-can-i-export-records-to-salesforce-immediately-without-waiting-for-the-24-hour-sync)

### How do I make my Salesforce export conditional on a field match?

The native Audiences export write rules — **Never write**, **Always write**, and **Write if empty** — apply uniformly to all records in the export. There is no per-row condition that prevents a field from being written based on a value comparison, such as "only update this contact if its Salesforce Account ID matches the Account ID on the Audience Company Record."

For that kind of conditional write-back, connect a **Workflow** to your audience segment:

1. Navigate to the segment and click **Send** → **Send to workflow**.
2. In the workflow editor, add a **Lookup** step to retrieve the values you want to compare — for example, the contact's current Salesforce Account ID and the Account ID from the Audience Company Record.
3. Add a **Branch (conditional)** node that checks whether the two values match.
4. On the matching branch, add a **Salesforce Update Record** action to write the data back to Salesforce.
5. Publish the workflow. Contacts that don't pass the check are skipped at the branch node and are not written to Salesforce.

If your goal is to control which contacts are *imported* into Audiences from Salesforce in the first place — for example, importing only contacts whose `AccountId` belongs to a specific set of accounts — use a **SOQL record subset** import rather than importing all records. A SOQL filter on `AccountId` limits which contacts enter Audiences and therefore which contacts are candidates for export. See [Importing a record subset using SOQL](#importing-a-record-subset-using-soql) for setup steps.

### How do I create new Salesforce Accounts or Contacts from an Audience?

For the native Audiences Salesforce export sync, record creation is controlled by the **`Create new Salesforce records`** toggle in your Salesforce export settings. Workflow actions that create Salesforce records are configured separately.

**Before you enable the toggle, create a Clay ID field in Salesforce.** The Clay ID field is a custom External ID field in Salesforce — for example, `Clay_ID__c` — that must be marked as **External ID** in Salesforce so it appears as a selectable option in Clay. Clay uses this field to stamp each new record it creates with a unique identifier, so it can identify and update that record on future syncs without creating duplicates. Have your Salesforce admin create this field on the relevant object (Contact or Account) before proceeding.

To push net-new Accounts or Contacts to Salesforce:

1.  Open your Audiences workspace and go to your Salesforce source settings.
2.  Under the export section, enable the **`Create new Salesforce records`** toggle. (Admin access required — the toggle is off by default.)
3.  In the **Record matching** section, select the Clay ID field you created (for example, `Clay_ID__c`) from the **Select Clay ID field** dropdown. If the field doesn't appear, confirm it is marked as **External ID** in Salesforce, then close and reopen the settings panel.
4.  Confirm your field mappings and save.

Once the toggle is on, Clay will create new Accounts or Contacts in Salesforce for any Audience record that doesn't already have a matching SFDC entry. (Leads and Opportunities do not support record creation through this toggle.)

**What about existing contacts?** Records already imported from Salesforce are tracked by their Salesforce Object IDs — Clay updates them directly without using the Clay ID field. The Clay ID field stays empty on those records and only comes into play for net-new records Clay creates.

To track which contacts in Salesforce came from a specific Audience enrichment, create a custom Audience text field (for example, an "Audience Source" field set to a label like `"Q2-enrichment"`), and map it to a Salesforce field (a custom field, campaign tag, or lead status) in your export settings. You can then filter on that value directly in Salesforce.

### What field type should I create in Salesforce for a field Clay writes to (for example, a "Clay Sourced" field)?

When you create a custom Salesforce field for the Audiences export to write to — for example, a "Clay Sourced" field on Contacts for reporting on records that came from Clay — match the Salesforce field type to the type of the Audience field you map to it. If the value is stored in a **Text** field on your Audience record, create a **Text** field in Salesforce.

**Clay doesn't check field types when you map fields.** The Audiences field mapping doesn't block or warn about a mismatch between an Audience field type and a Salesforce field type. The Audiences export sends every value to Salesforce as text, and Salesforce validates each value against the Salesforce field type. If a value doesn't fit the field — for example, a text value sent to a Salesforce Checkbox field, or a value that isn't one of the allowed values of a restricted picklist — Salesforce rejects that record and it shows up as a failed record for that export.

The following table shows the Audience field type Clay assigns when you create an Audience field from each Salesforce field type. Use the same pairings when you create a Salesforce field for an existing Audience field:

| Audience field type | Salesforce field type |
| --- | --- |
| Text | Text, Text Area, Picklist, Phone, Lookup/ID |
| Number | Number, Currency, Percent |
| Date | Date, Date/Time |
| Checkbox | Checkbox |
| Email | Email |
| URL | URL |

**Choosing between Text and Checkbox for a "Clay Sourced" field:** An Audience **Checkbox** field treats null and empty values as false. To keep blank values in addition to true and false — or to store a label such as `"Clay"` or `"Q2-enrichment"` — use a **Text** field in Audiences and a **Text** field in Salesforce.

**Leads:** The Audiences export sync writes to Salesforce Contacts and Accounts only. To write a "Clay Sourced" value to Salesforce Leads, use a Salesforce **Update Record** action in a workflow — see [How do I write enriched fields back to existing Salesforce records from a workflow?](#how-do-i-write-enriched-fields-back-to-existing-salesforce-records-from-a-workflow).

### Writing Salesforce picklist values from Audiences

For scheduled Salesforce exports from Audiences, map picklist fields to an Audience **Text** field. Salesforce receives the stored text and validates it against the destination field. For restricted picklists, use the exact Salesforce API name for an option available to the record's type. For multi-select picklists, separate API names with semicolons.

If a Clay table supplies the value, use a formula column to return only valid API names, such as `Enriched` or `Not_Enriched`. Write that text to the Audience field using a [table action that writes to Audiences](#adding-enrichments). In the Salesforce source settings, map the Audience field to the picklist field and choose the appropriate [scheduled export rule](#writing-back-to-your-crm).

### Do people I save from Find People to All People sync to Salesforce automatically?

Saving a Find People search to **All People** adds those people to your Clay Audience only. Whether they also reach Salesforce depends on the **`Create new Salesforce records`** toggle in your Audiences Salesforce export settings — you don't need to add a separate enrichment or Salesforce column to the search for the Audiences export sync to pick these people up. Salesforce export from Audiences is available on Growth and Enterprise plans and requires the workspace **Admin** role to configure.

-   **`Create new Salesforce records` off (the default):** Export sync only updates Salesforce records that already match a record in your Audience. People who are net-new from a search have no matching Salesforce record, so they stay in Clay and nothing is created in Salesforce.
-   **`Create new Salesforce records` on:** On the next export sync (exports run once every 24 hours), Clay creates a new Salesforce **Contact** for each person in your Audience who doesn't have a matching Salesforce record. Clay creates people as Contacts, not Leads — record creation isn't supported for Leads.

To check the setting:

1.  Open your Salesforce source settings and select the **Contacts** tab.
2.  In the export section, confirm **Export sync** is on, then find the **`Create new Salesforce records`** toggle ("Allow new records to be created in Salesforce. If off, only existing records will follow the field mapping export rule.").
3.  Before you can turn the toggle on, select a Clay ID field (a Salesforce field marked as **External ID**) in the **Record matching** section. If no Clay ID field is selected, the settings show "Create new records mapping is required when enabled" and won't save. See [How do I create new Salesforce Accounts or Contacts from an Audience?](#how-do-i-create-new-salesforce-accounts-or-contacts-from-an-audience) for setup steps.

Turning on `Create new Salesforce records` applies to every person in your Audience without a Salesforce match, not only the people from one search. See **What happens when you first enable this toggle** in [Writing back to your CRM](#writing-back-to-your-crm) before you enable it.

### Does the "Never write" scheduled export rule block writing back to Salesforce from a workflow?

No. When you add a field to your Salesforce field mapping in Audiences, its **Scheduled export rule** defaults to **Never write**. This rule only controls whether the Audiences scheduled export (the Export sync from Audiences to Salesforce) sends that field to Salesforce.

-   **Audiences scheduled export:** If a workflow writes a value to an Audience record and you rely on the Audiences export to sync that field to Salesforce, **Never write** prevents the field from being exported. Change the rule to **Always write** or **Write if empty** to export it — see [Writing back to your CRM](#writing-back-to-your-crm).
-   **Salesforce actions in a workflow or Clay table:** A Salesforce **Create record**, **Update record**, or **Create or update record** action writes directly to Salesforce with the fields you map in that action. The Audiences **Scheduled export rule** isn't applied to these actions, so **Never write** doesn't block them.

### How do I write enriched fields back to existing Salesforce records from a workflow?

[Connect a workflow to your Audience segment](#connecting-a-workflow-to-a-segment). Add your enrichment steps, then add a Salesforce **Update Record** action. Map the existing Salesforce record ID and the values you want to write. Connect the update step after the enrichment steps whose outputs it uses.

Test on a small set of records and verify the values in Salesforce before publishing and running the whole segment. This action writes to Salesforce during the workflow run, independently of the [Audiences export sync](#writing-back-to-your-crm).

### How do I send Clay enrichments to a custom Salesforce object?

You can't map Clay enrichment fields to a Salesforce custom object from the Audiences Salesforce settings. In Audiences, a custom object import only maps the Salesforce object to a Clay activity type (such as Tasks, Events, or Workflow runs), and the Audiences Salesforce export writes only to Contacts and Accounts.

To write Clay enrichments to fields on a Salesforce custom object, use a Salesforce action column in a Clay table:

1.  In your Clay table (for example, a table of the standard Salesforce records you enriched in your audience), click `Add enrichment` and search for **Salesforce**.
2.  Select **Create record** to create new custom object records, **Update record** to update existing ones by Record ID, or **Create or update object** to upsert using an external ID field on the object.
3.  In **Salesforce Object**, choose your custom object. The list includes every object the connected Salesforce user can access, including custom objects (API names ending in `__c`).
4.  Map each Clay enrichment column to the custom object field you want to populate.
5.  Run the column. Each row writes its mapped values to Salesforce.

**Permissions:** Clay writes to Salesforce as the connected Salesforce user. Make sure that user has create or edit access to the custom object and to each field you map — fields the user can't edit don't appear in the field mapping. See the [Salesforce integration FAQs](salesforce-integration-faqs.md) for details.

### How do I write enriched data back to HubSpot from Audiences?

HubSpot isn't a native export destination in Audiences. Only Salesforce has native Export sync. You send Audiences data to HubSpot with a workflow export instead. If you only see Salesforce offered as an export destination, use a workflow export to write to HubSpot.

**To create a HubSpot workflow export from Audiences:**

1.  Open **All People** or **All Companies** and select the **Exports** tab. If you have no exports yet, the tab shows **No exports yet**.
2.  Click **Add workflow export**. If your workspace has more than one credit budget, a **Create workflow** dialog opens: keep the default name (**New Audiences Export Workflow**) or rename it, pick a budget, and click **Create**.
3.  The workflow editor opens with a scheduled segment trigger, set to run weekly by default, and an empty export step. On the trigger, select the segment you want to export and adjust the schedule if needed.
4.  In the export step, add a HubSpot **Update object** action to update existing HubSpot records, or **Create object** to create new ones. Map the HubSpot record identifiers and properties to your Audience fields.
5.  Test on a small set of records, confirm the results in HubSpot, then publish the workflow. Your workflow export then appears in the **Exports** tab.

You can also push enriched data to HubSpot by [connecting a workflow to your Audience segment](#connecting-a-workflow-to-a-segment). Add your enrichment steps, then add a HubSpot **Update object** action for existing records or **Create object** for new records. Map the required record identifiers and properties to your Audience data and enrichment outputs.

Test on a small set of records and confirm the results in HubSpot before publishing. Use a segment trigger to process new members, or a scheduled segment trigger for recurring processing, subject to your plan's trigger access.

**If the records are already in a Clay table:** you can route Audience data to HubSpot from any Clay table instead of starting from a segment.

1.  In the table holding the records you want to update, click `Add enrichment` and add `Lookup in Audiences`. It returns the fields and signal results stored on each matching Audience record.
2.  Add **HubSpot: Update object** (to update an existing HubSpot record) or **HubSpot: Create object** (to create a new one), and map its inputs to the values `Lookup in Audiences` returned.
3.  Run the column to write the values to HubSpot.

### My HubSpot has more records than my plan limit — how do I limit what gets imported into Audiences?

Import a HubSpot list instead of all records. When you set up a HubSpot import in Audiences, choose **HubSpot list** instead of **All records** under record selection and pick the list that holds the contacts, companies, or deals you want. Only that HubSpot list's members are imported into Audiences. See [Importing a HubSpot list](#importing-a-hubspot-list) for setup steps.

Choosing **All records** pulls every record for that object type. Filtering in Audiences after an **All records** import won't reduce your record count against the plan limit (250,000 for Growth) — the records have already been imported.

**Alternative — import through a Clay table:** if you also want to transform or format fields before they reach Audiences:

1.  In a **Clay table**, add a source and select **Import objects from HubSpot**.
2.  Under **List to pull objects from**, select the specific HubSpot list containing the contacts or companies you want.
3.  Map and format the fields you need in the table.
4.  Add **Create or update Audiences record** as an action column — this pushes each row from your scoped, mapped table directly into Audiences without going through the full-object Audiences import.

This gives you control over both which records enter Audiences and how their fields are mapped, independent of the native Audiences HubSpot source connector.

**Note:** There is no add-on available to increase the Audiences record limit above 250,000 while staying on the Growth plan. To increase the limit, upgrade to the Enterprise plan, which supports up to 25,000,000 CRM/DWH records.

### Why can't I turn on Import sync for my Salesforce Opportunities?

In Audiences, Salesforce Opportunities link to the accounts and contacts they belong to. Because of that link, the **Import sync** toggle for a Salesforce Opportunities import stays disabled until **both** your Salesforce Accounts import and your Salesforce Contacts import have **Import sync** turned on. Having an Accounts or Contacts import set up isn't enough on its own — if either one shows **Sync off**, the Opportunities toggle can't be switched on. This requirement applies to Salesforce only.

The Opportunities import settings show this reminder under **Import sync**: "Contacts and Accounts imports are required." When the toggle is disabled, hovering over it shows "Opportunities require Accounts and Contacts to be imported first."

**To turn on Import sync for Salesforce Opportunities:**

1.  Open your Salesforce source settings and select your Accounts import under **Records**. If **Import status** shows **Sync off**, turn on **Import sync** and save.
2.  Select your Contacts import and do the same.
3.  Select your Opportunities import and turn on **Import sync**. The toggle is now available.

**Turning off Accounts or Contacts sync also turns off Opportunities sync.** If you later turn off **Import sync** for your Salesforce Accounts or Contacts import, Clay also turns off Import sync for every Opportunities import from that Salesforce account. Before you save, Clay warns you, for example "Opportunities import will be disabled." To resume Opportunities syncing, turn Accounts and Contacts sync back on, then turn Opportunities sync back on.

### How do I handle deleted or merged HubSpot records in Audiences?

When a HubSpot record is deleted or merged in HubSpot, Clay does not automatically remove the corresponding Audiences record. After the next full sync (within 7 days), the record is marked **Deleted in source** in your Audience — it persists in All People or All Companies until you archive it. Rows that still reference the old HubSpot ID — for example, enrichment or update actions pointing at a merged company — will return "record not found" errors because HubSpot no longer recognizes that ID.

**To reduce errors from deleted and merged records:**

1. **Exclude deleted records from workflows.** In any HubSpot enrichment or update workflow, add a run condition to skip records whose sync status is **Deleted in source** and whose HubSpot record ID is blank. This prevents workflows from repeatedly trying to look up records that HubSpot no longer recognizes.
2. **Archive the stale records.** To remove **Deleted in source** records from your Audience:
   1. Go to **All People** or **All Companies** in your Audiences view.
   2. Click **+ Filter** → **Source** → select your HubSpot import → set status to **Deleted in source**.
   3. Click **Create segment** to save the filter as a named segment — the **Archive records** option is available only on saved segments.
   4. In the left sidebar, click the **⋮** (three-dot) menu next to the segment name.
   5. Select **Archive records** and confirm. All matched records are moved to the Archived section and removed from all active segments.

   If you need records permanently deleted from Audiences rather than archived, contact Clay support.

3. **Prevent future duplicates on re-import.** If you plan to clean up and re-import your HubSpot data, configure **Import record matching** (currently in beta — contact your Growth Strategist to enable) before the initial sync, using a stable identifier such as a company domain or external record ID. This helps prevent the same company from appearing twice if it is re-imported under a new HubSpot ID after a merge. Note that matching applies only to records imported after the setting is enabled — it is not retroactive.

### Do Activities or Opportunities count toward my plan's record limit?

No. The record limit — 250,000 for Growth plans and 25,000,000 for Enterprise plans — counts only your imported **Account**, **Contact**, and **Lead** records. When you enable **Import activities** on a Salesforce Accounts import, the resulting Tasks and Events are stored as activity events linked to each account's detail view and are not counted as separate records. Similarly, Opportunity data imported from Salesforce is associated with your existing Company (Account) records and available as a filter in Companies audiences, but Opportunities are not counted as separate records against your plan limit.

### I changed a field value in Salesforce but it's not updating in Clay

Clay's incremental sync picks up Salesforce changes via `SystemModstamp` — any modification to a Salesforce record triggers a re-sync of all its mapped fields on the next incremental cycle (every 15 minutes on Enterprise, once daily on Growth). However, if the field's current value in Clay was set by a **bulk enrichment** or **Create or update Audiences record**, Clay's conflict resolution keeps that bulk-enriched value rather than accepting the incoming CRM value. Bulk enrichments and Create or update Audiences record are Priority 1; Salesforce Account/Contact/Opportunity imports are Priority 2 (see **Conflict resolution when sources provide different field values** under [Entity resolution and deduplication](#entity-resolution-and-deduplication) above).

This means: if you clear or change a field in Salesforce that was previously populated by Upsert Audiences Record, Clay's import sync will pick up the Salesforce change — but discard it in favor of the existing higher-priority enriched value.

**To correct the stored value with a workflow:** Configure the workflow to write the intended value to the Audience field, then test on a record before running the segment. See [Adding enrichments](#adding-enrichments).

**Note:** If your workspace requires Salesforce values to always take precedence over enriched values for a given field, contact Clay support — a workspace-level field precedence configuration is available.

### How do I clear (blank out) a field on Audience records, like the professional network URL?

To blank out a field on Audience records, use a workflow that writes an empty value to the field with the **Always write** rule (called **Always** in some steps). This requires a step that supports [write rules](#why-doesnt-my-audiences-workflow-step-show-a-write-rule-option). Clearing the value in Salesforce (or another connected source), or writing a blank from a Clay table, does not empty the field in Audiences.

**Why clearing the field in Salesforce doesn't blank it in Audiences:** When Audiences decides which value to show for a field, it ignores empty values from every source. If any other source (or another record from the same source, such as a second Salesforce Contact) still has a value for that field, Audiences keeps showing that value. A value written by a workflow or a table action also outranks Salesforce. For more on that, see [I changed a field value in Salesforce but it's not updating in Clay](#i-changed-a-field-value-in-salesforce-but-its-not-updating-in-clay). For person fields such as the professional network URL, Audiences can also fill the field from Clay's people data when your own sources leave it empty. See [Why does a contact in my audience show a professional network URL for a different person?](#why-does-a-contact-in-my-audience-show-a-professional-network-url-for-a-different-person). There is no setting that makes blanks from Salesforce or another source clear the field in Audiences automatically.

**Why turning off "Ignore blank values" in a table doesn't clear the field:** When you write to Audiences from a Clay table or workbook with **Ignore blank values** turned off, Clay sends the blank values, but a blank sent from a table still doesn't clear the Audience field. Audiences keeps the existing value. The table action has no per-field write rule. The **Always write** rule that clears fields is available only in workflows.

**To clear a field with a workflow:**

1.  Create a workflow that runs on the records you want to update. For example, [connect a workflow to a segment](#connecting-a-workflow-to-a-segment) containing those records.
2.  Add a step that outputs an empty value for the field, for example a code step that returns a blank value.
3.  In the step that writes to Audiences, open **Field mapping** and map the blank workflow field to the Audience field you want to clear (for example, the person's professional network URL field).
4.  Set the **Write rule** for that mapping to **Always write**, then click **Save**.
5.  Run the workflow. On each record's **Fields** tab, the cleared field now shows **—** (empty).

If the field still shows a value after the run, check that the mapping's write rule is **Always write**. The default write rule skips blank values.

**A cleared field can fill in again later.** Clearing a field with the **Always write** rule removes every value written to that field before the clear. If any source writes a new value after the clear, Audiences shows that new value. For person fields such as the professional network URL, that includes Clay's people data: when the record syncs again, for example on the next Salesforce sync, Clay's people-data match can fill the field again if it has a value for that person.

The workflow **Write rule** dropdown has three options:

| Write rule | What it does |
|---|---|
| **Write unless blank** (default) | Overwrites the Audience field when the workflow provides a value. |
| **Write if empty** | Only writes if the Audience field is currently empty. |
| **Always write** | Overwrites the Audience field with any workflow value, including a blank. |

Clearing a field in Audiences does not clear it in Salesforce, because the Audiences export to Salesforce never sends blank values. See [Will a blank Audience field overwrite my Salesforce value with NULL when the write rule is "Always write"?](#will-a-blank-audience-field-overwrite-my-salesforce-value-with-null-when-the-write-rule-is-always-write).

### Why does a company in my Companies audience show the wrong Salesforce Account name, type, or owner?

If a company in your Companies audience shows a stale or unexpected Salesforce Account Name, Type, or Account Owner — even though you sync those fields — the usual cause is duplicate Accounts in Salesforce that share the same website (domain). For example, a duplicate Account, or a partner or subsidiary Account that uses the same domain as the Account you expect.

Audiences imports each Salesforce Account as its own record, keyed by its Salesforce Account ID, so duplicate Accounts in your org are imported as separate records. However, entity resolution matches companies by domain, so Salesforce Accounts that share the same domain can be merged into a single company record in Audiences. When that happens, the company record shows field values (such as Account Name, Type, and Account Owner) from whichever of those Accounts was synced most recently — which may be the duplicate rather than the Account you expect.

To fix wrong Account Name, Type, or Owner values caused by duplicate Salesforce Accounts:

1.  In Salesforce, search for other Accounts with the same website as the affected company.
2.  Merge or delete the duplicate Accounts in Salesforce.
3.  Wait for the next sync. The merged-away Account is marked **Deleted in source** in Audiences — soft-deleted records on the next incremental sync (every 15 minutes on Enterprise, once daily on Growth), hard-deleted records on the next weekly full sync — and the remaining Account keeps syncing normally.
4.  If the company still shows the duplicate's values after the next incremental sync, make a small edit to the remaining Account in Salesforce (for example, add and remove a space in any text field). This updates `SystemModstamp`, so Clay re-syncs that Account and writes its values to the company record.

**Note:** Duplicate Salesforce Accounts are merged only inside Clay — Audiences never merges or changes Accounts in your Salesforce org. To stop this from recurring, clean up duplicate Accounts in Salesforce.

### Why does a contact in my audience show a professional network URL for a different person?

Audiences matches each person record to a person in Clay's people data. That match fills in fields that your own sources leave empty, such as the person's professional network URL. If the match lands on a different person, for example someone with the same name, that person's professional network URL can appear on your contact.

When several different people in Clay's people data match a contact equally well, for example when your sources send only the contact's name and email and more than one person has that name, Audiences leaves the contact unmatched instead of picking one of them. In that case, fields such as the professional network URL aren't filled in from Clay's people data for that contact, and values from your own sources still appear as usual.

Values from your own sources take precedence over values from Clay's people data. When your Salesforce import sends a professional network URL for a contact, Audiences shows the Salesforce value. Audiences shows the value from Clay's people data when Salesforce sends no value, either because the professional network URL field isn't mapped in your Salesforce Contacts import or because the Salesforce field is blank for that contact. Fields that Salesforce does send, such as title and email, keep their Salesforce values.

To see which sources contributed to a contact, open the contact and check the **Sources** section of the record's summary pane.

To show the professional network URL from Salesforce instead:

1.  Open your Salesforce source settings and select your Contacts import.
2.  In the field mapping, map Clay's default professional network URL field to the Salesforce field that holds the correct URL, for example a custom profile URL field on your Contact object.
3.  Click **Save and review** → **Confirm**. For when existing contacts pick up the newly mapped value, see [I added a new Salesforce field to my mapping but some records are missing data for it](#i-added-a-new-salesforce-field-to-my-mapping-but-some-records-are-missing-data-for-it).

### I enriched data in my Audience. Why hasn't it appeared in Salesforce yet?

Clay Audiences syncs in two separate directions on different schedules:

-   **Salesforce → Clay Audiences (import):** Changes made in Salesforce appear in your Audience automatically — every **15 minutes** on Enterprise plans, or once **daily** on Growth plans.
-   **Clay Audiences → Salesforce (export):** Enrichments and field updates you make in Clay Audiences are exported back to Salesforce automatically **once every 24 hours**. No manual "Start run" is needed to trigger this.

The 15-minute (or daily) sync applies to the **import direction only** — it reflects Salesforce changes in your Audience. Enriched data written in Clay flows back to Salesforce on the 24-hour export cycle.

After you enable Export sync, the first export does not run immediately — it fires at that export's next scheduled export time, which may be up to 24 hours away. Subsequent exports run on the same 24-hour schedule. See [Writing back to your CRM](#writing-back-to-your-crm) for the full export schedule and behavior.

To push enriched data to Salesforce before the next scheduled export, see [How can I export records to Salesforce immediately without waiting for the 24-hour sync?](#how-can-i-export-records-to-salesforce-immediately-without-waiting-for-the-24-hour-sync)

**If a newly added field is still showing as `false` or empty in Clay:** The 24-hour export pushes whatever value a field holds in Clay at the time it runs — if an enrichment workflow that populates the field is still in progress (or hasn't been started yet), the export will push those in-progress or default values. There is no need to reconnect or reconfigure the sync. Wait for enrichment to finish and the field to hold its correct values; the next 24-hour export will then carry those values to Salesforce automatically.

### How can I export records to Salesforce immediately without waiting for the 24-hour sync?

The 24-hour export schedule is fixed and cannot be triggered manually. Two options let you push records to Salesforce sooner:

-   **Export a single record on demand (admin-only):** Open any record in Audiences and click **Export** in the top right of the record panel. This sends that record to Salesforce immediately, without waiting for the next scheduled sync. The button appears only when the record has a Salesforce export configured.
-   **Export many records immediately:** Add a **Salesforce Update Record** action to a workflow — see [How do I write enriched fields back to existing Salesforce records from a workflow?](#how-do-i-write-enriched-fields-back-to-existing-salesforce-records-from-a-workflow) above.

### Does Clay have its own persistent IDs for companies and people that I can sync to Salesforce?

Yes. Every company record and every person record in Audiences has its own Clay record ID. This entity-level ID is separate from data provider IDs, Salesforce record IDs, and Clay table row IDs. It's a good durable key for reconciling Audiences records with your CRM.

**Where to find the Clay record ID:** Open a company or person record in Audiences. The record ID is the number at the end of the page URL. For example, in `.../companies/1744148267` the company's record ID is `1744148267`, and in `.../people/audience/<segment ID>/1793401248` the person's record ID is `1793401248`.

**How the Clay record ID behaves:**

-   Clay assigns the record ID once, when the record is created in Audiences.
-   Enrichment runs, field updates, and sending the record to different Clay tables don't change the record ID.
-   When two duplicate records are merged, the surviving record keeps its own record ID.

**How to get the Clay record ID into a table and send it to Salesforce:**

1.  In Audiences, open your segment, click **Send**, and select **Add to workbook** to send the segment to a Clay table.
2.  In the table, click a cell in the record column (the column that shows the company or person, for example `visa.com`).
3.  In the cell details panel, expand **Fields** and find the **Id** field.
4.  Click **Add to column** to add the record ID as its own column.
5.  Add a Salesforce action, such as **Update Record**, and map the record ID column to a custom field on the Salesforce record.

**Clay record ID vs. Clay Company ID:** Company records can also show a **Clay Company ID** field under **Fields → Default fields**. The Clay Company ID is a different number from the record ID in the URL. It comes from Clay's company data and identifies the same company across company search, enrichment, tables, and Audiences, including through renames, domain changes, and professional network URL changes. Unlike the record ID, the Clay Company ID can be blank, and it can change when two company profiles in Clay's company data are merged. If you need an ID that never changes for a given Audiences record, use the record ID. The **Clay Company ID** field in Audiences is currently rolling out and may not be visible in every workspace yet. If you don't see it on your company records, contact Clay support.

**People records:** People records in Audiences have no equivalent of the Clay Company ID field. For a persistent, person-level ID, use the person's Clay record ID described above.
### Why is the Company column blank on my People records, and why can't I map a Company field from Salesforce?

In a People audience, the **Company** column isn't a regular field that you map. Company is Clay's built-in link between a person record and a company record in your Companies audience. That's why Company doesn't appear in the Salesforce Contacts field mapping dropdown. Mapping a text field instead, such as a custom "Clay Company Name" field, brings the company name in as text but doesn't create the Company link, so the Company column stays blank.

For Salesforce Contacts, Clay creates the Company link automatically. There's no company key setting to configure. Clay reads each Contact's `AccountId` and links the person to the company record whose Salesforce Account `Id` exactly matches it. The Company column fills in when both of the following are true:

1. **Your Salesforce Accounts are imported into Audiences.** The company records, and the Salesforce Account `Id` that each person is matched against, come from an Accounts import on your Salesforce source. If you haven't added one, click **Add records** in your Salesforce source settings and select **Account** (see [Importing from Salesforce](#importing-from-salesforce) above). If your Accounts import was removed or the company records were archived, people can't be linked to those companies until the companies are restored or imported again.
2. **The Contact has an Account in Salesforce.** A Contact with an empty `AccountId` has no company to link to. If you import Contacts with a SOQL record subset, the query must include `AccountId`.

You don't need to re-import your Contacts after you add your Accounts. Clay links people to their companies in the background once the matching company records exist, and the Company column then fills in on its own.

**Salesforce Leads aren't linked to a company.** Salesforce Leads don't have an `AccountId` field, so the Company column stays blank for people imported from a Leads import, even when your Accounts are imported. To filter Lead records by company details, map the Lead's own company fields instead. For details, see [How do I access Account-level fields (like Company Name or Company Domain) from a People audience?](#how-do-i-access-account-level-fields-like-company-name-or-company-domain-from-a-people-audience) below.

### How do I access Account-level fields (like Company Name or Company Domain) from a People audience?

When you import Salesforce Contacts into a People audience, only fields from the **Contact object** are available as columns — Account-level fields (Company Name, Company Domain, and any custom Account object fields) are not included automatically, even if the Contact has a linked Salesforce Account.

To pull Account-level data into a Clay table:

1. In your table, open the **Audiences Record** cell for a Contact row and navigate to **Records → Related IDs → Account IDs**. This value is the Clay record ID of the linked company — the same number shown at the end of the company record's URL in Audiences. It is **not** the Clay Company ID, and it is **not** the Salesforce Account ID.
2. Add a `Lookup in Audiences` action column.
3. Set **Object type** to **Companies**.
4. Set the filter field to **Company ID** and map it to the Account IDs value from step 1.

The lookup returns the matching Company record from your Audiences, including all Account-level fields configured when you imported Salesforce Accounts into the Companies audience (for example, Company Name, Company Domain, and custom Account fields).

**Salesforce Leads (vs. Contacts):** The steps above apply specifically to records imported from Salesforce **Contacts**. Salesforce **Lead** records in your People audience do not have an automatic Company association. Clay builds the **Account IDs** link by reading the `AccountId` field during Contact import — Lead records have no equivalent Account relationship in Salesforce (they carry a plain-text `Company` field, not an Account lookup), so **Records → Related IDs → Account IDs** is empty for Lead-sourced person records.

Two approaches that do not apply to the Lead → Company case:

- **Mapping a "Linked Account" custom lookup field from the Lead object:** if your Salesforce Leads have a custom lookup field pointing to an Account record, mapping that field in the Leads import brings it in as a text column containing the Salesforce Account ID. However, it does not create a Company association in Audiences — the **Account IDs** path remains empty.
- **Import record matching:** this feature merges records of the same entity type (person records with person records; company records with company records). It cannot link a Lead record in People to an Account record in Companies.

To filter your People audience by company attributes for Lead records, map company-related fields directly from the Lead object in your Salesforce import field mapping — for example, the Lead's built-in **Company**, **Industry**, or **Annual Revenue** text fields. Mapped Lead fields are available as People audience filter options immediately after the next sync.

**People records from a Find People search — why is the Company name blank?** People audience records have a built-in **Company** column (cube icon) that shows the name of the company record the person is linked to in your Companies audience. When you import people from a Find People search, Clay links each person to their current company only if that company is also in your Companies audience. If it isn't, the person has no linked company and the **Company** column shows blank (—), even though the company name appeared in the Find People search results.

To fill in the Company name for people from a Find People search:

1. Import those companies into your Companies audience — for example, run a Find Companies search using the same criteria as your people search.
2. Once the companies are in your Companies audience, turn on **Live search** for your Find People source (so it re-runs automatically) or run a new Find People search. People are linked to matching companies when they are imported, and the company name appears in the **Company** column.

**People records sent from a Clay table:** The company linking described above applies to people imported from a Find People search. People sent from a Clay table are not linked to Companies audience records through the **Company** column, and there is no path in Audiences to copy company-level fields directly onto People records.

If you need company name alongside each person in a table workflow, the recommended approach is to build that association in Clay Tables:

1. Build your company list in a Clay table.
2. In that company table, click **Tools → Import → Find people at these companies**. Apply title, seniority, and location filters, then click **Continue** to generate a people table.
3. Clay automatically adds a **Company Table Data** column to the resulting people table. This column carries all fields from the linked company row — including company name, domain, and any other columns you've added to your company table — into each person's row.

This gives you company context directly alongside each person in the table without requiring company name to be stored as a field in Audiences.

### Why aren't my people linked to companies when my Salesforce org uses Person Accounts?

This applies to Salesforce Contacts imports in Audiences, available on Growth and Enterprise plans.

Clay links each Salesforce Contact in your People audience to a Company record using only the Contact's standard `AccountId` field: the person is linked to the Company record imported from the Salesforce Account with that ID. If your Salesforce org uses Person Accounts, a Contact's `AccountId` points to that person's own Person Account, not to the business account you imported into your Companies audience. Clay doesn't link the person to the business account's Company record, so the **Company** column on that People record stays blank.

**Custom lookup fields can't be used to link people to companies.** Audiences doesn't support linking people to companies through a custom lookup field on the Contact, such as `Business_Account__c`. Salesforce imports have no setting to choose a different field for the company link. Mapping the custom lookup field in your Salesforce Contacts field mapping brings the business account's Salesforce ID in as a text field on each person, which you can filter segments on, but it doesn't fill in the Company column.

### Are linked Company fields (like Industry) available in a workflow triggered by a People segment?

When a workflow runs from a **Segment on a schedule** trigger on a **Person** segment, the trigger's inputs are the person record's own Audiences fields. Fields from the person's linked Company record — for example, an Account-sourced field like Industry — are not included by default. Each person's trigger input does include an `accounts` list with the Clay Company ID (`id`) of each linked Company record, but not the company's field values.

You have three ways to use linked Company fields in a segment-triggered workflow:

- **Turn on Include company fields.** In the workflow editor, click the **Trigger** node. In the **Triggers** panel, under **Options**, turn on **Include company fields** ("Add fields from each person's company as workflow inputs."). Each entry in the `accounts` input then includes the linked company's name and all of its Company fields, so later steps can reference fields like Industry directly without an extra step. You can also turn this toggle on when you first add a segment trigger.
- **Add a Lookup in Audiences step.** Add a `Lookup in Audiences` step after the trigger, set **Object type** to **Companies**, and map the company `id` from the trigger's `accounts` input to the **Company ID** filter. The step returns the full linked Company record.
- **Trigger from a Company segment instead.** If the workflow mainly needs company context, choose **Company** instead of **Person** as the segment type on the **Segment on a schedule** trigger. The trigger inputs are then the Company record's fields.

**Include company fields** applies only to Person segment triggers. Linked Company data is available only for people who have a Company association in Audiences — a person with no linked Company record has no entries in the `accounts` input, so neither the toggle nor a Company ID lookup returns company fields for them. For Salesforce Leads and other people records without a Company association, see [How do I access Account-level fields (like Company Name or Company Domain) from a People audience?](#how-do-i-access-account-level-fields-like-company-name-or-company-domain-from-a-people-audience) above.

### My Clay segment has far fewer records than my Salesforce report with the same filters — why?

Clay audience segments count only the records that currently match your filters based on data that has been synced into Audiences — not live Salesforce data at query time. A large gap between your segment count and a matching Salesforce report usually traces to one of two causes.

**A filter field is empty for most records.** If you added a field to your Salesforce import mapping after the initial sync, existing records whose value changed in Salesforce after Clay last synced them can still have no value for that field in Audiences. A numeric range condition — for example, Annual Revenue between $50M and $5B — excludes every record where the field is empty, even if those same records have a value for the field in Salesforce. This also happens when a segment filter points at a newly added duplicate of an existing field rather than the original mapped field: the duplicate has no data for any record that hasn't been re-synced since it was added.

To resolve this:
1. Check which field your range condition targets. If two similarly named fields appear in the filter picker, use the one that was part of the original import — not a recently added copy.
2. To fill in missing values for specific records right away, make a small edit to those records in Salesforce (for example, add and remove a space in any text field). This updates `SystemModstamp` and Clay re-syncs the record — with all its current field values — on the next incremental sync (within 15 minutes on Enterprise plans, once daily on Growth plans). All records are backfilled automatically on the next weekly full sync.

For more on how newly added fields are populated, see [I added a new Salesforce field to my mapping but some records are missing data for it](#i-added-a-new-salesforce-field-to-my-mapping-but-some-records-are-missing-data-for-it).

**A filter is using a contact-level field instead of the account-level field (or vice versa).** Fields mapped from the Salesforce Contact object and fields mapped from the Salesforce Account object are stored separately in Audiences and answer different questions. For example, a **Type** field mapped from the Salesforce Contact object reflects the type value on each individual contact record. A **Type** field mapped from the Salesforce Account object reflects the type on the contact's parent account — which is what most Salesforce account-level reports filter on. If your Salesforce report uses the account's Type but your segment filters on the contact's Type, the two conditions measure different things and return different counts.

To match your Salesforce report, confirm your segment filter is using the field from the same Salesforce object as the report. Both contact-level and account-level fields appear in the filter picker, and similarly named fields from different objects may look identical if your import mapping did not give them distinct column names. Edit the filter condition and verify the source object to confirm you are filtering on the right field.

### How do I filter a segment by a long list of Salesforce Account IDs?

The **`contains any of`** filter in Audiences accepts up to **10 values per filter**, and a segment can have up to **15 top-level filters**. You don't need a separate filter for each Account ID. Don't put the IDs into one **`=`** (**equals**) filter either: **`=`** compares the field to the full text you enter, so a value like `0011U00001JaaJJQAZ, 0011U00000B4VmqQAF` only matches a record whose Account ID is that exact comma-separated text, and the filter returns 0 results.

**For up to 150 Account IDs, split the list across `contains any of` filters inside one filter group set to OR:**

1.  Click **`+ Filter group`**.
2.  Inside the group, add a filter on the Account ID field, set the operator to **`contains any of`**, and enter the first 10 IDs.
3.  Add another **`contains any of`** filter on the same field inside the group for the next 10 IDs. Repeat until every ID is entered. A filter group holds up to 15 filters, so one group fits up to 150 IDs (15 filters × 10 IDs).
4.  Click the **`and`** connector between the filters inside the group to switch it to **`or`**. A record now matches if its Account ID is in any one of the filters.
5.  Click **Create segment** to save the segment.

For example, a list of 19 Account IDs needs two `contains any of` filters inside one OR filter group: 10 IDs in the first filter and 9 in the second. Don't add the two filters as separate top-level filters while the top-level connector is **`and`**. A record would then have to match both lists, so the segment returns 0 results. The filter group counts as one top-level filter, so you can still combine it with other conditions joined by AND, such as a filter on Title.

**For more than 150 IDs**, pasting the list of Salesforce Account IDs (or any other IDs or domains) into filters won't fit. To build an Audiences segment from a long list, tag those records with a custom field through a CSV import, then filter on that one field:

1.  **Prepare a CSV** with one row per account and two columns:
    -   `Salesforce Account ID` — the account's existing Salesforce ID.
    -   `Target list` — the same label on every row, for example `October target accounts`.
2.  **Start a CSV import in Audiences → Companies.** Open **All Companies** → **Sources** → **Add source** → **CSV file**, select **Companies**, and upload the file.
3.  **Set the Salesforce Account ID column as the Unique identifier** so each row matches an existing Salesforce record instead of creating a new one. Choose this before you run the import, because a CSV import's identifier can't be changed afterward.
4.  **Map `Target list` to a custom text field.** In the field mapping dropdown, pick an existing field under **Custom fields** or click **Create field**. Don't map the label onto a Salesforce-owned field.
5.  **Test with a few known accounts first.** Check that the label appears on the existing company records rather than on new duplicate records, then import the full list with the same settings.
6.  **Create and save a Companies segment** with a filter that matches `Target list` to `October target accounts`. This one filter value covers the whole list.

A CSV import is a one-time snapshot, not a live Salesforce list sync. To add or remove accounts later, import an updated CSV.

**Use the full 18-character Salesforce ID.** Salesforce's 15-character IDs are case-sensitive, but `contains any of` in Audiences is a case-insensitive partial match. A 15-character ID can therefore match more than one record. If a `contains any of` filter on Salesforce IDs returns more records than you entered, switch to the 18-character IDs. The last 3 characters of an 18-character ID are a checksum calculated from the first 15.

### Why is a company still in my segment when my "doesn't contain" filters should exclude it?

If you exclude several values from an Audiences segment with separate **`doesn't contain`** filters — for example, to remove companies whose Tech Stack field includes Omeda, Zephr, or BlueConic — check the connector between those filters in the segment's filter bar. When the **`doesn't contain`** filters are joined with **`or`**, a record stays in the segment if it passes any one of them, so a company only has to be missing one of the excluded values to stay in. For example, with `Tech Stack doesn't contain "Omeda"` **or** `Tech Stack doesn't contain "BlueConic"`, a company whose Tech Stack is "BlueConic" stays in the segment, because its Tech Stack doesn't contain "Omeda".

To exclude every record that has any of the values, join the **`doesn't contain`** filters with **`and`**:

1.  Open the segment and find the connector between your **`doesn't contain`** filters in the filter bar.
2.  If the connector shows **`or`**, click it once to switch it to **`and`**. All connectors at the same level share one setting, so clicking one switches every top-level filter (or every condition inside the same filter group) at once.
3.  If other top-level filters in the segment need to stay joined with **`or`**, put the **`doesn't contain`** filters inside a **`+ Filter group`** instead and set that group's connector to **`and`**.

With **`and`**, the segment keeps only records whose field contains none of the excluded values. New filters are joined with **`and`** by default, so this usually comes up only after the connector has been switched to **`or`**.

Two more things to know about **`doesn't contain`** in Audiences segment filters:

-   **It ignores capitalization.** `Tech Stack doesn't contain "blueconic"` also excludes a company whose Tech Stack is "BlueConic".
-   **Empty fields match it.** A company with an empty Tech Stack passes every **`doesn't contain`** filter on that field, so it stays in the segment. To keep only companies that have a value, add an **`is not empty`** filter on the same field.

### Can I create a segment from a Salesforce Campaign ID (Salesforce campaign members)?

Yes, with a Salesforce **Record subset** (SOQL) import. Record subset imports are available on Growth plans and above. Audiences doesn't import Salesforce Campaigns or Campaign Members as their own records, so a People segment has no built-in filter for a Salesforce Campaign ID or campaign membership. Instead, import the contacts (and leads) that belong to the campaign as a named record subset, then filter your segment on that import.

**Query from Contact or Lead, not from CampaignMember.** A record subset query must select from the object type you chose for the import: Contact, Lead, Account, or Opportunity. A query such as `SELECT ContactId FROM CampaignMember WHERE CampaignId = '701...'` is rejected, and a Contact import shows **"The query must select from Contact."** Filter on campaign membership with a sub-select in the `WHERE` clause instead.

**To build an Audiences segment of a Salesforce campaign's members:**

1.  Open your Salesforce source settings in Audiences and click **Add records**.
2.  Select **Contact** as the object type, choose **Record subset**, and enter a **Subset name**, for example `Q4 webinar contacts`.
3.  Enter a SOQL query that filters contacts by the campaign's ID (the 15- or 18-character ID starting with `701`):
    ```
    SELECT Id, FirstName, LastName, Email, AccountId, SystemModstamp, IsDeleted
    FROM Contact
    WHERE Id IN (SELECT ContactId FROM CampaignMember WHERE CampaignId = '701XXXXXXXXXXXXXXX')
    ```
    Don't add a top-level `OR` condition to a query that uses a sub-select.
4.  Click **Preview** to check the matching contacts, map the fields you need, and confirm the import.
5.  If the campaign also has Lead members, repeat steps 1–4 with **Lead** as the object type and this `WHERE` clause: `WHERE Id IN (SELECT LeadId FROM CampaignMember WHERE CampaignId = '701XXXXXXXXXXXXXXX')`. Include `ConvertedContactId` in the Lead query's `SELECT` clause.
6.  In **People**, click **+ Filter** and select the filter named after your record subset (for example, `Q4 webinar contacts`). Set the value to **Synced**. Add the Lead subset's filter in an OR filter group if you imported leads too.
7.  Click **Create segment** to save the segment.

**Filter on the subset's sync status, not on Sources or Origin source.** A **Sources** filter keeps matching a person after they are removed from the campaign, and **Origin source** only shows the source that first created each record. The record subset's own filter shows **Deleted in source** for people the query no longer returns.

**When campaign changes reach the segment:** Adding someone to a Salesforce campaign creates a Campaign Member record but doesn't change the Contact or Lead record itself. The incremental sync (every 15 minutes on Enterprise plans, once daily on Growth plans) only picks up Contacts and Leads that changed, so new campaign members are added on the next weekly full sync, every 7 days. People removed from the campaign are marked **Deleted in source** on that same full sync. To bring in a specific new member sooner, make a small edit to their Contact or Lead record in Salesforce.

**Creating the segment with the Clay CLI:** The Clay CLI can create a saved segment with `clay audiences create --entity-type people --name "Q4 webinar" --filter ./filter.json`. The `--filter` value is a filter definition as inline JSON, a file path, or `-` for standard input. The Clay CLI can't set up Salesforce imports, so create the record subset in the Audiences UI first.

### Why does filtering my People audience by deal attributes return fewer contacts than expected?

When you filter a People audience by opportunity or deal attributes (for example, Stage, Amount, or a custom deal field), Clay only includes contacts that are **directly linked to the matching deal via OpportunityContactRole** in Salesforce — not all contacts at the account that owns the deal.

This means the filter answers "find me everyone who is a contact role on these specific deals," not "find me everyone at companies that have these deals." If your Salesforce org doesn't link contacts to opportunities via OpportunityContactRole, or only a subset of contacts are linked, the resulting People audience will be smaller than you might expect.

**To pull all contacts at accounts with matching deals:**

1.  Build a **Companies** audience filtered by your deal criteria (for example, Stage, Amount, or deal name).
2.  Connect a workflow to that Companies audience (**Send** → **Send to workflow**) that writes a flag value to a custom Salesforce field on each matching account — for example, a **Salesforce Update Record** action that sets a text field to `"target-campaign-q2"`. Publish the workflow, then use the **Run** dropdown in the workflow editor to run it on all current segment members.
3.  In your **People** audience, add a filter on **Account → [your flag field] equals your flag value**.

This pulls every contact tied to those accounts, regardless of their OpportunityContactRole status.

### Can I see and work with individual Salesforce opportunity records in Audiences?

Salesforce Opportunities come into Audiences as their own Salesforce import, alongside Accounts, Contacts, and Leads, and each opportunity is linked to its Salesforce Account. In Audiences, opportunity data shows up at the **company (account) level**. You can't browse opportunities as a list of their own or build an audience segment where each record is an opportunity. Audiences segments are People or Companies segments only.

**Where Salesforce opportunity data appears in Audiences:**

-   **Deals filter group** — in a Companies audience, opportunity fields appear under the **Deals** group in the filter picker. Use them to build account-level segments from deal data, for example "companies with an open opportunity whose close date has passed."
-   **Deals tab** — each company's record detail view has a **Deals** tab that lists the opportunities linked to that account.

**Opportunity fields mapped by default:** A Salesforce Opportunities import maps these fields by default: **Deal name**, **Stage**, **Close date**, **Deal type**, **Amount**, **Is closed**, and **Is won**. Other Opportunity fields, such as Owner (`OwnerId`) or Next Step (`NextStep`), aren't mapped by default. To filter on them, add them to your Opportunities import's field mapping. They appear under the **Deals** filter group after the next sync. See [A Salesforce field isn't appearing in my audience filters — how do I add it?](#a-salesforce-field-isnt-appearing-in-my-audience-filters--how-do-i-add-it)

**Example: a Companies segment of accounts with an overdue open opportunity**

1.  Open **Companies** in Audiences and click **+ Filter**.
2.  From the **Deals** group, add **Is closed → is false**.
3.  Add a second **Deals** filter: **Close date → before →** the date you want to compare against (for example, today's date). The **before** operator uses the fixed date you enter. It doesn't move forward to "today" automatically, so update the date when you want to refresh the cutoff.

When you combine several **Deals** filters, the same opportunity must match all of them. In this example, a company matches only if one of its opportunities is both open and has a close date before your cutoff. A company with one open opportunity and a different, closed opportunity with a past close date doesn't match. This is true whether the Deals filters are top-level filters or inside a filter group.

**To act on the opportunities themselves** — for example, flagging an overdue close date or a missing next step on each deal — use Audiences to pick the accounts, then handle the opportunity-level logic in a Clay table or workflow:

1.  **Use Audiences to pick the accounts.** Build a Companies segment with the Deals filters you care about, as in the example above.
2.  **Pull the opportunities into a Clay table or workflow.** Look up the opportunities for those accounts in Salesforce by Account ID, or use a SOQL query (for example, with the **Lookup records via SOQL** action or the [Salesforce SOQL](salesforce-soql.md) source), such as `SELECT Id, Name, StageName, CloseDate, NextStep, AccountId FROM Opportunity WHERE IsClosed = false AND (CloseDate < TODAY OR NextStep = null)`.
3.  **Flag and write back.** Add formula or AI columns to flag each opportunity, then write the result back to the Opportunity in Salesforce with a Salesforce **Update record** action.

To connect a workflow to the Companies segment so it runs on each account that enters it, see [Connecting a workflow to a segment](#connecting-a-workflow-to-a-segment).

### Why does my HubSpot deal Stage filter return no results in a Companies audience?

When you filter a Companies audience by **Stage** under the Deals filter group, the value you enter must match HubSpot's **internal stage ID** — not the human-readable display name shown in the HubSpot UI. Clay stores the raw `dealstage` property value as it comes from HubSpot, so entering "Closed Won" returns no results even though that is the stage's display name in HubSpot.

**HubSpot's default pipeline stages** use internal IDs that resemble their display names (for example, `closedlost` for Closed Lost and `closedwon` for Closed Won in the default pipeline). Stages in custom pipelines, or any stage that has been renamed, use a numeric internal ID assigned by HubSpot — which is why trying common text patterns like "closed" or "won" may not match.

**To find the internal stage ID for any deal stage:**

1.  In HubSpot, go to **Settings → Objects → Deals → Pipelines**.
2.  Select the pipeline that contains the stage you want to filter by.
3.  Hover over the stage name — HubSpot displays the internal stage ID.
4.  Copy that value and paste it into the Clay **Stage** filter (for example, use the `contains` operator and enter the internal ID).

**Note:** This limitation applies only to the deal Stage filter in Audiences. In Clay table enrichment columns, deal lookup and retrieval actions return both the internal stage ID and the readable display label as separate fields — so you can see the label there and use it to look up the matching internal ID.

### Why does Clay MCP show activity data for a contact when the Audiences Activity tab shows no activity?

When a Salesforce lead is converted to a contact, Audiences merges both records into a single People entry using the lead's `ConvertedContactId`. The underlying activity data from the lead record — including activity counts and last-activity dates — is stored in Audiences and is accessible via Clay MCP, including the `ask-question-about-accounts` tool, which queries your Audiences data at the backend level.

However, the current Audiences UI contact view does not yet display a full union of all data from the converted lead. This means activity counts and last-activity dates that originated from the lead record may not appear in the contact's Activity tab even though the data exists in Audiences and is retrievable via MCP.

**Note:** This discrepancy is a known limitation in the current Audiences UI. When you see activity data returned by Clay MCP for a contact whose Activity tab appears empty, that data is sourced from the corresponding converted lead record. A future update will show the full union of contact and converted lead data in the UI.

### How does filtering work in Lookup in Audiences when I select multiple fields?

When you select multiple fields in **Fields to filter by**, the lookup uses **AND logic** — a record must match on **all** selected fields to be returned. There is no option to switch to OR logic.

Two behaviors to keep in mind:

-   **All fields must have an exact match.** If you filter by both `Email` and a secondary identifier field (such as a profile URL), a record must match both to be returned — a partial match on only one field returns nothing.
-   **Empty fields count as non-matches.** If a field value in your Audience record is empty (null), it will not match any filter condition on that field — including equality checks. For example, filtering by `Profile URL = <value>` will not return records that have an empty Profile URL field, even if the Email matches.

If you need to look up a record that may be missing one of your identifier fields, filter by the field most likely to be populated (typically `Email` or `Profile URL`), and use a single-field filter rather than combining multiple conditions.

### Can I delete a source from All People or All Companies?

No. You can't delete a source, or the records it imported, from the **Sources** tab in Audiences (**All People** or **All Companies** → **Sources**). What the **⋮** menu on a source row shows depends on the source type, and no source type has a delete option:

-   **Clay table import:** **View table**, which opens the Clay table the import came from.
-   **CRM or data warehouse integration** (for example Salesforce, HubSpot, or Snowflake): workspace Admins see **Settings**, plus **Turn off import** when import sync is on and **Reconnect** when the connected account can be reconnected.
-   **CSV upload:** no options.

The source stays listed in the Sources tab.

To remove the people or companies a source added, for example after you imported a Clay table of companies into All People by mistake:

1.  In **All People** or **All Companies**, click **+ Filter**, choose **Sources**, keep the operator as **contains**, and select the source.
2.  Click **Create segment** to save the filtered list as a named segment.
3.  In the left sidebar, click the **⋮** (three-dot) menu next to the segment's name.
4.  Select **Archive records in segment**, or, to remove the records permanently, **Delete records in segment** (available only to workspace Admins).

Archiving or deleting the records in Audiences doesn't change the original Clay table the source imports from. The table and its rows stay as they are. For the difference between archiving and deleting, see [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience) below.

### How do I remove records from an audience?

You can remove records from your Audience in two ways:

-   **Archive records (can be restored):** available to workspace Admins and Editors.
-   **Delete records permanently (cannot be restored):** available only to workspace Admins. See **To permanently delete records** later in this section.

Archiving moves a record to the **Archived** section in the left sidebar — it is no longer visible in any active segment, including All People or All Companies. Archived records can be restored from the **Archived** section at any time.
### Why is `Upsert Audiences Record` creating duplicate people instead of updating existing ones?

The most common cause: **Look up fields** is set to Email (or professional network URL or Phone), but the people already in your Audience were not registered with that value as an identifier.

`Upsert Audiences Record` resolves an existing person by matching the lookup field value against **identifiers registered at import time** — not against the email address or other field values stored on your audience record. People who entered Audiences through a Clay table import are registered under a source identifier (not an email identifier). An email-based lookup finds nothing, so a new duplicate record is created on every run.

**Fix:**

1. Add a **`Lookup in Audiences`** column to your table — this returns each person's Audiences record ID.
2. In your **`Upsert Audiences Record`** column, set **Look up fields** to **Audiences record ID**. A record-ID write always updates the matched record and can never create a new one.

**To clean up duplicates already created:** filter your Audiences view by the duplicate import source using the **Person source** filter, select the unwanted records, then archive them. See [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience) below for steps.

### How do I remove records from an audience?

To remove people or company records from your Audience, you archive them. Archiving moves a record to the **Archived** section in the left sidebar — it is no longer visible in any active segment, including All People or All Companies.

**You archive records through a saved segment.** The People and Companies lists in Audiences have no row checkboxes, no bulk-action toolbar, and no **Archive record** option in a record's **⋮** menu. To remove records — whether that's one person, a few hundred people, or everyone in your People list — create a segment that matches exactly the records you want to remove, save it, and then archive the records in that segment. Archiving records in a segment requires the Admin or Member workspace role; Viewers don't see the option.

**Note:** Removing a data source from your import settings (for example, disconnecting HubSpot from your Sources) does not remove the contacts or companies already imported — records persist in Audiences even after their source is removed. To remove those records, archive them using the steps below.

**To archive records in your People or Companies list:**

1.  Open **People** or **Companies** in Audiences.
2.  Click **+ Filter** (if you don't see it, click **Filters** first) and add filters that match only the records you want to remove. For example:
    -   To remove **every record** in your People list, filter on **Name** → **isn't empty**.
    -   To remove all records from one source — for example, contacts imported from a HubSpot account you have disconnected — filter on **Origin source** and select that source (for example, `HubSpot Contact - [your account name]`).
3.  Click **Create segment** to save the filtered list as a named segment. The **Archive records in segment** option only appears on saved segments — it is not available while the filter is in unsaved (draft) state.
4.  In the left sidebar, click the **⋮** (three-dot) menu next to the segment's name.
5.  Select **Archive records in segment**.
6.  In the **Archive people in this segment?** dialog (or **Archive companies in this segment?** for Companies), click **Archive**. Only records that match the segment's latest saved filters are archived. They are moved to the Archived section and removed from all active segments. The segment itself stays in your sidebar.

**Note:** **Delete segment** in the same segment menu removes the segment from the sidebar but leaves its records in place. Use **Archive records in segment** when you want to remove the contact or company records themselves.

**To permanently delete records:**

Only workspace Admins can permanently delete records. If you don't see **Delete records in segment** in the segment menu, contact Clay support.

1.  Save the records you want to delete as a segment, as in steps 1–2 of the bulk-archive instructions above. The delete option, like the archive option, appears only on saved segments.
2.  In the left sidebar, click the **⋮** (three-dot) menu next to the segment's name.
3.  Select **Delete records in segment**.
4.  In the **Permanently delete people in this segment?** dialog (it says "companies" for a Companies segment), tick the confirmation checkbox and click **Delete permanently**.

How permanently deleted records differ from archived records:

-   **Deleting can't be undone.** Deleted records don't go to the **Archived** section, and you can't restore them from Clay.
-   **A syncing source can bring a deleted record back.** If the record still exists in a source that keeps syncing, such as a connected CRM, a future sync can import it again as a new record. Archived records aren't re-imported this way. Use archiving to keep records out for good while the source keeps syncing, and use deleting for cleanup, such as removing test data or a source you imported by mistake.
-   **The original source data is unchanged.** Deleting records in Audiences doesn't delete rows from the Clay table the source imports from, or records in your CRM.

Workspace Admins can also delete records in two other places: **Delete record** in the **⋮** menu of a single record's detail panel, and **Delete records** in the **Archived** section.

**Note:** Archived records can be restored from the **Archived** section in the left sidebar. Archiving a record also stops sources from updating it. If a source sends an archived record again — for example, when the underlying Salesforce record is modified and re-synced, or when a CSV import includes the same **Unique identifier** value — Audiences skips it. The record isn't created again as a new record, and it stays in **Archived**. For a source to update the record again, restore it from **Archived** first.

### Records I deleted in Salesforce are still in my Audience — how do I remove them?

When you delete an Account, Contact, or Lead in Salesforce, Clay Audiences does not automatically delete or archive the matching record. This is by design: Clay keeps the record so you can decide what to do with its data. Instead, Clay detects the Salesforce deletion and sets the record's **Sync status** for that Salesforce import to **Deleted in source**. Records deleted to the Salesforce Recycle Bin are marked on the next incremental sync (every 15 minutes on Enterprise plans, once daily on Growth plans); records permanently purged from Salesforce are marked on the next weekly full sync — see [Importing from Salesforce](#importing-from-salesforce).

To remove records deleted in Salesforce from your Audience, archive them in bulk with a segment:

1.  In **People** or **Companies**, click **+ Filter** and select the filter named after your Salesforce import (for example, your Salesforce Contacts import). This filter checks each record's sync status for that import.
2.  Set the value to **Deleted in source**.
3.  Click **Create segment** to save the filtered list as a named segment. The archive option only appears on saved segments.
4.  In the left sidebar, click the **⋮** (three-dot) menu next to the segment's name and select **Archive records in segment**.
5.  Click **Archive** to confirm. The records are removed from all segments and won't be included in any future activity.

Clay does not archive **Deleted in source** records automatically, so repeat these steps whenever you want to clean up newly deleted Salesforce records. To keep records deleted in Salesforce out of a specific segment without archiving them, add a filter to that segment that excludes the **Deleted in source** sync status for your Salesforce import.

### I merged two Accounts in Salesforce, but both companies are still in my Audience — how do I fix the duplicate?

When you merge two Salesforce Accounts, Clay Audiences does not merge the two matching company records automatically. Salesforce deletes the Account that lost the merge, so Clay marks that company record **Deleted in source** on the next sync, just like any other deleted Salesforce Account. The company record itself stays in your Companies audience next to the Account that survived the merge. See [Records I deleted in Salesforce are still in my Audience — how do I remove them?](#records-i-deleted-in-salesforce-are-still-in-my-audience--how-do-i-remove-them) for when the status is set.

If a workflow or signal is connected to a segment that includes the stale company record, it keeps acting on that record. For example, a step that writes a record (such as a custom object) to the Salesforce Account can fail, because that Account no longer exists in Salesforce.

To fix duplicate company records left behind by a Salesforce merge:

1.  **To stop workflows from acting on stale records:** add a filter to the segment connected to your workflow that excludes the **Deleted in source** sync status for your Salesforce Accounts import.
2.  **To combine the two company records into one:** merging Audiences records isn't self-serve. Contact Clay support with links to both company records and tell them which one matches the Account that's still live in Salesforce. Support can merge the stale record into that one, which moves the people associated with the stale record onto the surviving company record.
3.  **Don't archive either record before the merge.** Archived records can't be merged. If you plan to ask support for a merge, wait until it's done before you archive anything.
4.  **To clean up stale records you don't need to merge:** archive them in bulk with a **Deleted in source** segment. See [Records I deleted in Salesforce are still in my Audience — how do I remove them?](#records-i-deleted-in-salesforce-are-still-in-my-audience--how-do-i-remove-them).

Turning off **Export sync** or setting field write rules to **Never write** doesn't stop this from happening. Those settings only control whether Clay writes data to Salesforce, not how Clay imports records from Salesforce. Clay doesn't detect future Salesforce merges automatically, so check your **Deleted in source** segment from time to time to find new stale records.

### How do I add columns to or update records from a CSV import?

Audiences CSV imports are one-time, and you can't re-upload, edit, rename, or delete an existing CSV source from the **Sources** tab. To add new columns (fields) to records you already imported from a CSV, or to correct their values, run a new CSV import that uses the same unique identifier. You don't need to archive the old records first.

1.  Prepare an updated CSV that contains the unique identifier column from your original import (for example, a company registration number such as SIREN, a domain, or an email), plus the new or corrected columns.
2.  Open **All People** or **All Companies** → **Sources** → **Add source**, then select **CSV file**.
3.  Name the import, select **People** or **Companies** (the same type as the original import), and upload the updated file.
4.  On the mapping screen, set **Unique identifier** to the same column you used in the original import.
5.  Map the new and corrected columns to Audience fields.
6.  Click **Import**.

**How Audiences matches the rows in your new CSV import:**

-   **Matching rows update existing records.** If a row's unique identifier value matches a record from an earlier CSV import, Audiences updates that record instead of creating a duplicate. Newly mapped fields are added. For fields that both CSV imports supply, the most recent CSV import's value is shown.
-   **Matching works across all CSV imports.** Audiences matches the unique identifier value against every CSV import in your workspace, not only the import with the same name.
-   **New values create new records.** If a row's unique identifier value doesn't match any existing record, Audiences creates a new record.
-   **Both imports stay listed in the Sources tab.** The original CSV source stays in the **Sources** tab next to the new one.

**CRM and data warehouse values take priority over CSV values.** By default, CSV ranks below Salesforce, HubSpot, Snowflake, and BigQuery in conflict resolution. If a field already has a value from one of those sources, Audiences keeps showing that value after a CSV import supplies a different one. See the conflict resolution priority table in [Entity resolution and deduplication](#entity-resolution-and-deduplication).

**Don't archive records before re-importing them.** Archiving a record also stops future imports from updating it. If you archive records and then import a CSV with the same unique identifier values, Audiences skips the matching rows. They aren't created again as new records, and the archived records aren't restored.

**If you already archived the records:** Restore them before you run the new CSV import.

1.  Open the **Archived** section in the Audiences left sidebar.
2.  Click **Restore** to restore the records.
3.  Run the new CSV import with the same unique identifier, following the steps above. The restored records are updated with the new columns.

**To remove the records from a CSV import entirely** (for example, if you imported a file you don't want in Audiences), archive them in bulk with a saved segment filtered on that CSV source. See [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience).

### Why isn't my person linked to their company after a CSV import?

When you import people from a CSV into Audiences, the **Company association** setting links each person to a company in your Companies audience. The value in the column you map to **Company ID** must exactly match the company's **Unique identifier** from its import — the value from the column you selected as the Unique identifier when you imported that company (for example, a Companies CSV column like `Company Unique ID`). Clay does not match Company association against the Clay company ID shown on the company record, so entering that number won't link the person.

Linking also isn't instant. Person-to-company linking from a CSV import runs in the background on a 15-minute cycle, so a correctly mapped person can take up to about 25 minutes to appear on the company's **People** tab.

To fix a person who isn't linked to their company:

1.  Find the Unique identifier value for the company. Clay stores the Unique identifier for matching only — it isn't shown as a field on the company record and can't be exported from Audiences — so look it up in the original file you used to import the company.
2.  Put that exact value in the person's Company association column in your People CSV.
3.  Re-import the People CSV using the same Unique identifier column for people as before. Clay updates the existing person record instead of creating a duplicate, and links the person to the company.
4.  Wait up to about 25 minutes, then refresh the company's **People** tab.

A company link created by an earlier import isn't removed when you re-import with a different company value. If an earlier import linked the person to the wrong company, contact support to remove that link.

**Tip: keep the Unique identifier visible for future imports.** When you import companies, map the column you select as the Unique identifier to a regular Audience field as well (for example, a custom field called `External Company ID`). The same column can be both the Unique identifier and a mapped field, so the value appears on each company record and you can copy it into future People CSVs without the original file.

### Why does my Upsert Audiences Record column fail with "Record was not upserted"?

The `Upsert Audiences Record` column shows the error **Record was not upserted** when the row matches a person or company that is **archived** in your Audience. Archived records keep their identifiers (such as email, professional network URL, or domain), so the upsert still finds the match. Because the matching record is archived, the `Upsert Audiences Record` action skips the row: it doesn't update the archived record, and it doesn't create a new duplicate record. The same behavior applies to People and Companies upserts.

This often looks like the upsert only works for some new people and fails for others. The failing rows are usually people or companies that were in your Audience at some point and were later archived.

**To find the affected rows:** In your Clay table, filter to rows where the `Upsert Audiences Record` column has an error.

**To fix the failing rows, choose one of the following options:**

-   **Restore the archived records (to update them).** Open the **Archived** section in the Audiences left sidebar and click **Restore** to restore the records. Then re-run the `Upsert Audiences Record` column for the failing rows. The restored records are updated with the values from your table. Restoring archived records is available on Launch, Growth, and Enterprise plans.
-   **Permanently delete the archived records (to create them again as new records).** Open the **Archived** section for People or Companies, add a filter that brings the records you want to remove into the view, and click **Delete records**. Deleting permanently removes the records from Audiences. Then re-run the `Upsert Audiences Record` column for the failing rows — they're created as new records in your Audience. The **Delete records** button only appears for workspace admins, and only after a filter is applied to the archived view. **Delete records** is currently in beta and may not be enabled for every workspace — contact Clay support if you don't see it.

### How does the Audiences record limit work? What counts toward it?

The Audiences record limit is a cap on the number of records your workspace imports into Audiences from CRM and data warehouse sources. Growth plans cap at 250,000 CRM/DWH records; Enterprise plans cap at 25,000,000.

The Audiences record limit is a running total of the records currently imported, not a monthly or yearly allowance. It does not reset at the start of a billing period.

Records that count toward the Audiences record limit:

-   Records imported from a CRM: Salesforce Accounts, Contacts, and Leads; HubSpot Companies and Contacts
-   Account and Contact records imported from a data warehouse (Snowflake, Google BigQuery, Databricks, or Amazon Redshift)

Records that do **not** count toward the Audiences record limit:

-   Records added by CSV upload
-   Records added from Clay People or Company search
-   Records sent from a Clay table (including `Upsert Audiences Record`)
-   Segment memberships (a record in 10 different segments still counts as one record)

**Launch plan:** Launch workspaces have no Audiences record limit. Launch doesn't include CRM or data warehouse sources, and records added by CSV upload, Clay search, or Clay table sends are not capped.

**When your workspace reaches the Audiences record limit:** Clay blocks the CRM or data warehouse import instead of skipping records, and shows: `This import would exceed your plan's Audience record limit. Disable sync or narrow the query/source to import fewer records.` To import fewer records, narrow the source's query or object selection, or disable a sync you no longer need. To raise the limit, upgrade your plan.

Growth plans have a hard cap — there is no add-on to increase the limit without upgrading to Enterprise.

### Can I add a "notes" or "memo" field to an Audience record?

Yes — you can create a custom text field in Audiences and update it from a Clay table using `Update Audiences Record` or `Create or update Audiences record`. There is no built-in "notes" column, but a custom field works the same way.

**To set this up:**

1.  Create a custom Audience text field — see [How do I create a custom Audience field that isn't tied to Salesforce?](#how-do-i-create-a-custom-audience-field-that-isnt-tied-to-salesforce) above.
2.  In your Clay table, add an `Update Audiences Record` or `Create or update Audiences record` column.
3.  Map the text column in your table to the custom notes field in Audiences.
4.  Run the column — the value writes permanently to the Audience record.

You can then filter segments on this field, export it to Salesforce, or use it as input for enrichments.

### Why does my Databricks import fail with a schema or permission error?

Databricks imports in Audiences use the Unity Catalog. Two common causes of failure:

**1. The service principal lacks SELECT on the target table.**

In Databricks, grant the service principal read access to the catalog, schema, and table you're importing:

```sql
GRANT USE CATALOG ON CATALOG <catalog_name> TO `<service-principal-id>`;
GRANT USE SCHEMA ON SCHEMA <catalog_name>.<schema_name> TO `<service-principal-id>`;
GRANT SELECT ON TABLE <catalog_name>.<schema_name>.<table_name> TO `<service-principal-id>`;
```

Replace `<service-principal-id>` with the application ID of the service principal connected to Clay.

**2. The table is not registered in Unity Catalog.**

Audiences can only import from tables registered in Unity Catalog — it cannot query tables or views defined in the legacy Hive metastore. To migrate a legacy table, use `CREATE TABLE ... AS SELECT` in Unity Catalog to register a copy, or move the underlying data to a Unity Catalog volume.

If neither of these applies and the import still fails, contact Clay support with the error message shown in the import setup.

### I added a new Snowflake column to my mapping — when will the data sync in?

When you add a new Snowflake column to your Audiences field mapping and click **Save and review** → **Confirm**, Clay re-processes every record already imported from that Snowflake import and fills in the new field from Clay's stored copy of each row. Clay stores every column your SQL query returned at each row's last sync — not only the mapped columns — so this backfill doesn't re-query Snowflake. It runs in the background right after you confirm, so values appear gradually rather than all at once.

A record still shows an empty (or outdated) value for the new field if the value in Snowflake was added or changed after Clay last synced that row — for example, because the column was added to your Snowflake table, or populated, after the row's last sync. Those records get the current value when either:

-   **The next incremental sync finds the row.** If you configured a `Timestamp Field`, its value must be later than the start of the last successful sync. Without a timestamp field, Clay compares the query results to detect changes.
-   **The weekly full sync runs** — every **7 days**, Clay re-reads all rows from your Snowflake query, regardless of the `Timestamp Field`.

**Can I trigger a Snowflake sync manually?** No. There is no **Sync now** button for a Snowflake import in Audiences. For rows that missed the timestamp cutoff, see [the Snowflake troubleshooting steps](snowflake-integration.md#why-did-incremental-sync-skip-a-late-arriving-snowflake-row).

Before building a segment, signal, or workflow that depends on the new field, check that the field is populated on your records — for example, by filtering the segment on the new field and confirming the record count matches what you expect.

### I accidentally imported records with bad or missing data — how do I clean up my Audiences?

If you imported people or companies you didn't intend to keep — for example, records with mostly empty fields from a test import or a data experiment — you can clean up by removing the records and deleting any custom fields the import created.

**Remove the imported records**

Archive the records to remove them from all audience segments and enrichments. To target just the records from a specific import, create a segment with an **Origin source** filter set to the import's source name, then click **⋮** next to the segment name and select **Archive records**. See [How do I remove records from an audience?](#how-do-i-remove-records-from-an-audience) for full steps.

**Remove the custom fields the import created**

If the import added new fields to your Audiences that you no longer need, you can delete them from the **Data Hub**: go to **Data Hub → Fields**, click the field you want to remove, then click **Delete field** at the bottom of the sidebar. See [How do I delete a custom field from Audiences?](#how-do-i-delete-a-custom-field-from-audiences) for full steps. Built-in system fields (such as Email and LinkedIn URL) cannot be deleted — if you want to declutter your column view without deleting a field, click the column header and select **Hide**.

**There is no self-serve reset option.** There is no single action to restore your Audiences workspace to a blank state. To undo a bad import, archive the records and delete any custom fields it created using the steps above. For a large-scale cleanup, contact Clay support.

### How do I archive records that no longer match my Snowflake import query?

When you update your Snowflake SQL query to exclude records — for example, removing rows below a revenue threshold — those records are marked **Deleted in source** in your Audience on the next full sync (within 7 days). They are not automatically archived; they remain in All People or All Companies with a **Deleted in source** status.

To remove them from your Audience, archive them in bulk with a saved segment:

1.  Go to **All People** or **All Companies** in your Audiences view.
2.  Add a filter: **Source** → select your Snowflake import → set status to **Deleted in source**.
3.  Click **Create segment** to save the filtered list as a named segment. The archive option only appears on saved segments.
4.  In the left sidebar, click the **⋮** (three-dot) menu next to the segment's name and select **Archive records in segment**.
5.  Click **Archive** to confirm.

Archived records can be restored at any time from the **Archived** section in the left sidebar.
