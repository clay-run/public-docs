---
title: HubSpot integration
description: All-in-one CRM platform for marketing, sales, and customer service.
last_synced: 2026-09-29T16:17:52.785Z
---

# HubSpot integration

All-in-one CRM platform for marketing, sales, and customer service.

HubSpot is a customer relationship management (CRM) platform that helps businesses manage sales, marketing, and customer service.

With this integration, you can import, create, update, and manage HubSpot objects directly in Clay.

**Heads up!** The HubSpot integration requires a **Growth plan** or higher. See [Plans & billing](plans-and-billing.md) for details.

## Connect your HubSpot account in Settings

The HubSpot integration requires a **Growth plan** or higher. You can connect your HubSpot account from **Settings → Connections** before you build anything in a table.

The `Connections` list only shows accounts your workspace has already added. If you've never connected HubSpot, you won't see HubSpot in that list — you add it with the `Create` button instead:

1.  Go to `Settings` > `Connections`.
2.  Click `Create` in the top-right corner. The `Connect an account` modal opens.
3.  Type "HubSpot" into the `Search` field and select **HubSpot**.
4.  Click `Sign in with HubSpot` and complete the authorization in HubSpot. See [OAuth scopes](#oauth-scopes) for the permissions Clay requests.
5.  Your HubSpot account now appears in the `Connections` list and can be selected in any HubSpot source or action.

**If the `Sign in with HubSpot` button is disabled:** HubSpot still appears in the `Connect an account` modal on plans below Growth, but the modal shows an upgrade banner and the `Sign in with HubSpot` button can't be clicked. Upgrade your workspace to the Growth plan or higher to connect HubSpot.

## Enriching data with HubSpot

1.  While in a Clay table, click `Add enrichment` and search for `HubSpot`.
2.  Under `Integrations`, select one of the HubSpot options.
3.  In the modal, select your HubSpot account.
    -   If you haven't connected your HubSpot account yet, click `+ Add account` and complete authentication.

### `Source` Import objects from HubSpot

Use this source to import objects from HubSpot into Clay.

**Inputs**

-   **Object type:** The type of HubSpot object to import.
-   **List to pull objects from (Optional):** Select a list to pull objects from. If no list is selected, all objects will be pulled.
-   **Include read-only properties? (Optional):** Include all HubSpot calculated fields for each contact (e.g., `hs_analytics_first_timestamp`). If not selected, only editable properties will be included (e.g., `domain`).
-   **Exclude empty properties? (Optional):** Exclude all empty properties from the response. If not selected, all properties will be included, even those with empty values.

**Credit and auto-run note:** If [Auto-run](auto-run.md) is enabled on your table, every row this source imports immediately triggers any enrichment or AI column that references other columns as inputs — consuming credits for every row imported. Enrichment and AI columns with fully hardcoded configurations that reference no other columns are not triggered by new row imports. For a large HubSpot list, a single import or scheduled sync can result in significant unexpected credit usage.

To import records without triggering enrichments, turn off table-level auto-run before running or scheduling this source: click the `⛭` icon → **Run Settings** → toggle **Auto-run** off. After reviewing the imported rows, re-enable auto-run and choose `Update cells` to process them — or select specific rows and right-click → **Run [N] rows**. See [Auto-run](auto-run.md) for the complete step-by-step.

### `Action` Create object

Use this action to create an object in HubSpot.

**Inputs**

-   **Object type:** The type of HubSpot object to create (Contact, Company, Deal, Lead, or a custom object type).
-   **Properties:** After selecting an object type, HubSpot's writable properties load dynamically. Map each Clay column to the HubSpot property you want to populate (for example, map your company name column to `name` and your domain column to `domain`).

**Note:** For Contact, Company, Deal, and custom objects, associating a created record with another HubSpot object (for example, linking a contact to a company) is not part of the Create Object step — it requires a separate **Create association** action. See [How do I create a contact-to-company association in HubSpot from Clay?](#how-do-i-create-a-contact-to-company-association-in-hubspot-from-clay) for a step-by-step workflow. **Lead is an exception:** when **Object type** is set to Lead, the Create Object step includes required association fields (**Association Object Type**, **Association Type**, and **To Object ID**) directly, so a Lead is always created with an association in the same step.

### `Action` Lookup object

Use this action to look up an object in HubSpot.

**Inputs**

-   **Object type:** The type of HubSpot object to look up.
-   **Fields to filter by:** The HubSpot properties to search against (e.g., select `Domain Name` to find a company by domain, or `Email` to find a contact by email address). Available filter fields are loaded dynamically based on the selected object type.
-   **Remove blank values from results (Optional):** Helpful for reducing result size.
-   **Limit (Optional):** Maximum number of objects to return. Defaults to 10.

### `Action` Update object

Use this action to update an object in HubSpot.

**Inputs**

-   **Object type:** The type of HubSpot object to update.
-   **HubSpot Object ID:** The unique identifier of the object to update. This field does not auto-populate — you must manually select the column containing your HubSpot Record IDs. Click the field and type `/` to open the column picker, then select the appropriate column.
-   **Ignore blank values (Optional):** When enabled (default), blank values from Clay will be ignored in HubSpot — existing HubSpot values are left unchanged. When disabled, blank values from Clay will overwrite existing HubSpot field values.

### `Action` Create association

Use this action to create an association between two objects in HubSpot.

**Inputs**

-   **From object type:** The type of the source object.
-   **To object type:** The type of the target object.
-   **Association type:** The type of association to create.
-   **From Object ID:** The ID of the source object.
-   **To Object ID:** The ID of the target object.

### `Action` Get associated objects

Use this action to retrieve associations between two objects in HubSpot.

**Inputs**

-   **From object type:** The type of the source object.
-   **To object type:** The type of the target object.
-   **From object ID:** The unique identifier of the object you want to look up associations for.
-   **Remove blank values from results (Optional):** Exclude empty properties from the response.
-   **Include read-only properties (Optional):** Include calculated fields in the response.
-   **Limit (Optional):** Maximum number of associated objects to return per run. Minimum 1, maximum 20. Defaults to 20.

**Note:** This action performs a single API call and does not paginate automatically. If an object has more than 20 associated records in HubSpot, only up to 20 are returned.

### `Action` Find owner

Use this action to find a HubSpot owner by ID or email address.

**Inputs**

-   **Owner ID (Optional):** The HubSpot owner ID to search for. If both ID and email are provided, the email will be validated against the owner found by ID.
-   **Email (Optional):** The email address to search for. If both ID and email are provided, the email will be validated against the owner found by ID.

### `Action` Add record to list

Use this action to add a HubSpot record to a static list, so your team can work it as a segment.

**Inputs**

-   **Object type:** The type of HubSpot record you want to add to a list. `Company`, `Contact`, `Deal`, and `Lead` are always there, with your portal's custom objects listed after them.
-   **List:** The list to add the record to. Pick an `Object type` first — the dropdown fills in once you have, and shows the lists built on that type.
-   **HubSpot record ID:** The unique identifier of the record to add, such as the record ID that `Create object` returns. It has to be HubSpot's numeric ID, so a row carrying an email address or a domain here won't run.

**Outputs**

-   **Added to list:** `true` when the record was added to the list, `false` when it wasn't.

Only lists whose membership you can edit appear in `List`. HubSpot recalculates the membership of an active list from that list's filters, so those aren't offered — create a static list in HubSpot for the records you're sending over.

A row can succeed with `Added to list` set to `false`, which means HubSpot took the request but didn't add the record, because it's already in the list or isn't eligible for it. A record ID that doesn't exist in your portal fails that row instead.

**Note: this action needs the `Create and edit lists, including adding records to a list` permission.** HubSpot asks for it by default when you connect. If your connection doesn't have it, `List` shows an error asking you to reconnect your account and select it.

### `Action` Enroll a contact in a sequence

Use this action to enroll a HubSpot contact in an automated follow-up sequence.

**Note:** This action requires the `automation.sequences.read` and `automation.sequences.enrollments.write` OAuth scopes, which are **disabled by default** in Clay's HubSpot connection. If the Sequence dropdown shows no options, see [Why is the Sequence dropdown empty?](#why-is-the-sequence-dropdown-empty-when-i-set-up-enroll-a-contact-in-a-sequence) for how to enable them.

**Inputs**

-   **Contact ID:** The unique identifier of the HubSpot contact to enroll in the sequence.
-   **Sequence:** The sequence to enroll the contact in. Options load dynamically from your HubSpot account once the required scopes are enabled.
-   **Sender email:** The email address of the user who will send the sequence emails.
-   **Sender alias address (Optional):** An alternate address from which the sequence emails will appear to be sent. Alternate email addresses must be set up in HubSpot.

### `Action` Get enrollment status of a contact

Use this action to check whether a contact is currently enrolled in a HubSpot sequence. Set **Contact ID** to the HubSpot record ID. If your connection is missing sequence permissions, see [Why is the Sequence dropdown empty?](#why-is-the-sequence-dropdown-empty-when-i-set-up-enroll-a-contact-in-a-sequence).

## OAuth scopes

When connecting your HubSpot account, Clay uses optional OAuth scopes to give you fine-grained control over permissions.

Learn more about [optional scopes](https://university.clay.com/docs/oauth-optional-scopes).

### Required scopes

These permissions cannot be disabled and are always requested:

-   [`crm.lists.read`](http://crm.lists.read) — View contact list details.
-   [`crm.objects.contacts.read`](http://crm.objects.contacts.read) — View contact properties and details.
-   [`crm.objects.companies.read`](http://crm.objects.companies.read) — View company properties and details.
-   [`crm.objects.leads.read`](http://crm.objects.leads.read) — View lead properties and details.
-   [`crm.objects.owners.read`](http://crm.objects.owners.read) — View details about users assigned to CRM records.
-   [`crm.schemas.companies.read`](http://crm.schemas.companies.read) — View company property settings.
-   [`crm.schemas.contacts.read`](http://crm.schemas.contacts.read) — View contact property settings.

### Optional scopes (enabled by default)

These permissions are requested by default but can be disabled:

-   `crm.objects.companies.write` — Create, delete, or edit companies.
-   `crm.objects.contacts.write` — Create, delete, or edit contacts.
-   `crm.objects.leads.write` — Create, delete, or edit leads.
-   `crm.lists.write` — Create and edit lists, including adding records to a list.
-   [`crm.objects.deals.read`](http://crm.objects.deals.read) — View deal properties and details.
-   \[`crm.objects.deals](<http://crm.objects.deals>).write` — Create, delete, or edit deals.
-   [`crm.schemas.deals.read`](http://crm.schemas.deals.read) — View deal property settings.
-   `crm.export` — Export CRM records in bulk.

### Optional scopes (disabled by default)

These permissions are available but not requested by default:

-   `crm.schemas.custom.read` — View custom object definitions.
-   `crm.objects.custom.read` — View custom objects.
-   `crm.objects.custom.write` — Create, delete, or edit custom objects.
-   [`automation.sequences.read`](http://automation.sequences.read) — View sequence details.
-   `automation.sequences.enrollments.write` — Enroll contacts in a sequence.

The three custom object scopes require HubSpot Enterprise. To authorize a HubSpot account without custom objects, leave these scopes off. Reconnecting preselects the scopes your connection already had.

### Run settings

-   **Auto-update**
-   **Only run if:** The enrichment will only run when conditions are met. [Learn more about conditional formulas](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101).

## FAQs

### Why does lifecycle stage (or another dropdown field) show an internal code like `marketingqualifiedlead` instead of a readable label?

This is a known limitation of HubSpot's API: it returns the internal value for enum/dropdown properties rather than the display label you see in HubSpot's UI. For example, the lifecycle stage field returns `marketingqualifiedlead` instead of "Marketing Qualified Lead." Clay passes these values through as-is.

**Workaround:** Add a Formula column that maps the internal codes to readable labels. For the default HubSpot lifecycle stages, the mapping is:

| Internal value | Display label |
|---|---|
| `subscriber` | Subscriber |
| `lead` | Lead |
| `marketingqualifiedlead` | Marketing Qualified Lead |
| `salesqualifiedlead` | Sales Qualified Lead |
| `opportunity` | Opportunity |
| `customer` | Customer |
| `evangelist` | Evangelist |
| `other` | Other |

For custom lifecycle stages, the internal value is a numeric ID — you can find it in your HubSpot lifecycle stage settings or by querying the HubSpot properties API.

This behavior applies to all HubSpot enumeration properties (dropdowns, radio buttons), not just lifecycle stage.

### What happens if I update a HubSpot list or segment filter after import?

Changing a HubSpot list's membership criteria (for example, tightening segment filters so certain companies are no longer included) does **not** automatically update your Clay table. Records already imported into Clay **stay in the table** — they are not removed just because they no longer match the updated list.

To refresh your table to reflect the updated list, see [Why doesn't my Clay table update when I change the source filters?](https://www.clay.com/university/guide/sources#faqs) in the Sources guide.

### How often does my HubSpot source update, and how do I refresh it immediately?

The update frequency is set by the run schedule you configure in Clay — not by any schedule within HubSpot itself. Options include daily, weekly, and monthly; hourly is available on some plans. To view or change the schedule, click the source column title, select your source, and check the **Run settings** section.

To pull the latest HubSpot data immediately without waiting for the next scheduled run, click the source column title, select your source, and click **Run now**. This triggers a fresh source execution and updates your table with the current state of the HubSpot list.

### Why did my HubSpot source succeed without adding contacts?

The HubSpot source can find records upstream that it has already added to your table. Running the same source again skips those records, including rows you deleted. Check [the Source history counts and how to run a fresh import](sources.md#i-deleted-rows-from-my-table-and-re-ran-the-source-but-they-didnt-reappear).

### When I schedule my HubSpot list source to refresh, does it pick up removals from the list?

**No — scheduled refreshes are additive only.** When a HubSpot list source runs on a schedule, it adds new records from the list to your Clay table but does not remove records that have since been dropped from the list. Records stay in your table even after they are no longer members of the HubSpot list in HubSpot.

**Schedule options:** The default frequency when setting up a scheduled source is daily. You can also choose weekly or monthly. To set or change the schedule, click the source column title, select your source, and choose **On a schedule** under **Run this source**. For all available intervals and plan requirements, see [Scheduled sources](https://www.clay.com/university/guide/scheduled-sources).

**If your HubSpot list rotates periodically** (for example, a quarterly suppression or exclusion list that gets replaced with a new list), a scheduled refresh of the existing source will not remove the old records. To get a clean slate:

-   **Create a new table** from the updated list — this starts a fresh import containing only the current list members.
-   **Manually delete** the rows you want to remove from the existing table, then re-run the source to pull in any new additions.

For more on additive source behavior across all source types, see [Will rows already in my table be removed if they no longer match the source filter?](https://www.clay.com/university/guide/sources#will-rows-already-in-my-table-be-removed-if-they-no-longer-match-the-source-filter) in the Sources guide.

**If you need companies to exit automatically when they leave the HubSpot list** — for example, to keep a Signal running only on current list members — use [Clay Audiences](audiences.md) instead (currently in beta on Growth and Enterprise plans — contact your Growth Strategist to enable). With Audiences, you connect HubSpot directly as a live, continuously-syncing source and build a segment using the same criteria as your HubSpot list. When a company is no longer returned by that source, it is automatically removed from the segment — so any Signal on that segment evaluates only companies that are currently in the list. See [Importing from HubSpot](audiences.md#importing-from-hubspot) for setup.

### My HubSpot list has more than 50,000 records — how do I process all of them?

The **Import objects from HubSpot** source is limited to 50,000 records. Enabling auto-delete does not bypass this limit for HubSpot imports — auto-delete only resets the record count for webhook and send-table-data sources, not for CRM imports.

For large, one-time batch processing, use [Workflows](https://university.clay.com/docs/workflows):

1. Export your HubSpot list to CSV from HubSpot.
2. Use the **On CSV upload** trigger in Workflows to process the file. Follow the [Workflows setup guide](https://university.clay.com/docs/workflows) to configure your enrichment steps, test, and run.

For ongoing processing, connect HubSpot as an [Audiences source](audiences.md#importing-from-hubspot) and [connect a workflow to a segment](audiences.md#connecting-a-workflow-to-a-segment).

### Why does my HubSpot lifecycle stage column show an internal code instead of the display label?

HubSpot's API returns internal codes for enumeration/dropdown fields rather than the human-readable labels shown in HubSpot. For example, a contact at the "Marketing Qualified Lead" stage will appear as `marketingqualifiedlead` in Clay. This applies to any HubSpot dropdown property, not just lifecycle stage.

**Workaround:** Add a Formula column that maps the internal code to the label you want to display. The default HubSpot lifecycle stage codes are:

-   `subscriber` → Subscriber
-   `lead` → Lead
-   `marketingqualifiedlead` → Marketing Qualified Lead
-   `salesqualifiedlead` → Sales Qualified Lead
-   `opportunity` → Opportunity
-   `customer` → Customer
-   `evangelist` → Evangelist
-   `other` → Other

If your HubSpot account uses custom lifecycle stages, find their internal codes in HubSpot under **Settings → Properties → Lifecycle Stage**.

### Why do I get a "property values were not valid" error when pushing to a HubSpot dropdown property?

When you use **text with tokens** to map a dynamic Clay column value to a HubSpot dropdown (enumeration) property, HubSpot validates the string against its accepted internal option values — and the match is case-sensitive. Clay passes your mapped value to HubSpot's API as-is, without any case transformation or label-to-value mapping.

**HubSpot's built-in dropdown properties store their internal values in ALL CAPS.** For example, the Industry property's internal value for "Design" is `DESIGN`, not `Design`. Passing the display label or a mixed-case string returns a `property values were not valid` error even when the value looks correct to you in HubSpot's UI.

**To find the correct internal values for a dropdown property:**

- Use Clay's **Lookup object** action on a record where the property is already populated in HubSpot. The raw value returned (e.g., `DESIGN`, `INFORMATION_TECHNOLOGY_AND_SERVICES`) is the internal value you must pass.
- Or open **Settings → Properties** in HubSpot, select the property, and check each option's internal name — that is what HubSpot's API expects.

**Mapping enriched industry values to a dropdown**

Clay's Native Company Enrich aggregates industry data from multiple underlying providers (Clearbit, Apollo, Owler, HG Insights, and others), each using its own taxonomy. Because the exact industry string returned varies by provider and per row, there is no single fixed list of values. Before pushing to a HubSpot dropdown, add a **Use AI** or Formula column to normalize the raw enriched value to one of your HubSpot dropdown's internal option names. For example, a Use AI column can classify an enriched industry string into one of your defined dropdown option names, and a Formula column can apply `.toUpperCase()` to ensure the casing matches HubSpot's expected format.

If your use case requires storing free-form industry values that don't map to a fixed set of options, consider using a **plain text property** in HubSpot instead.

### Why isn't my HubSpot Update Object populating a property that already exists in HubSpot?

If a property exists in HubSpot but doesn't get updated when you run the Update Object action, two things are worth checking:

**Blank values are silently skipped.** The **Update Object** action has an **Ignore blank values** setting that is enabled by default. When enabled, any property field that is empty or null in your Clay table is not sent to HubSpot — existing HubSpot values are left unchanged with no error shown. If the column you are mapping has no value for a given row, the update for that property is skipped. To override this, open the column settings and disable **Ignore blank values** — but note that doing so will overwrite existing HubSpot data with blank values from Clay. (This setting applies only to the Update Object action; the Create Object action does not have an equivalent option.) **Note:** If *every* property mapped in that column is blank for a row, the column shows a "No properties found to update" error rather than silently skipping — see the FAQ below for how to address this with a run condition.

**A different HubSpot account is selected.** If multiple HubSpot accounts are connected to your workspace (for example, if teammates each added their own HubSpot connection), the Update Object action may be authenticating against a different instance than the one you intend to update. Open the column settings and confirm the HubSpot account shown is the correct one. You can verify by running a **Lookup object** action on the same record — if the property appears updated there, the write reached the right account.

### How do I stop Clay from overwriting a HubSpot property that already has a value?

If HubSpot already fills in a property on its own — for example, a contact's job title added by HubSpot's built-in enrichment — you can set up Clay to write its enriched value to HubSpot only when that HubSpot property is still empty. This setup uses three columns: a **Lookup object** column that checks the current HubSpot value, a Formula column that stays blank whenever HubSpot already has a value, and your **Update object** column with **Ignore blank values** enabled.

**Step 1 — check the current HubSpot value with Lookup object**

1.  Add a **HubSpot → Lookup object** column before your **Update object** column, using the same HubSpot account.
2.  Filter by the same identifier your Update object column uses to find the record (for contacts, usually **Email**).
3.  *(Optional)* If HubSpot fills in the property shortly after the record is created, give it time to finish first: open the Lookup object column's **Run settings**, set **Delay run** to **Run after delay**, and enter the number of seconds to wait — up to 600 seconds (10 minutes). The delay starts after the column's run conditions are met. Setting a delay doesn't cost extra credits — the lookup is charged normally when it actually runs.

**Step 2 — add a Formula column that is blank when HubSpot already has a value**

Add a Formula column that returns your Clay-enriched value only when the HubSpot property is empty. For a job title, the formula looks like this:

`{{Lookup object}}?.jobtitle ? "" : {{Enriched title}}`

Type `/` to open the column picker and insert the `jobtitle` field from your Lookup object column in place of `{{Lookup object}}?.jobtitle`, and your enriched title column in place of `{{Enriched title}}`. When HubSpot's job title is empty, the Lookup object result has no value for it — with **Remove blank values from results** on (the default), empty properties may be left out of the result entirely — so the formula returns the Clay-enriched title. When HubSpot already has a job title, the formula returns a blank value.

**Step 3 — map the Formula column in Update object**

In your **Update object** column, map the HubSpot property (for example, Job Title) to the Formula column from step 2 instead of the raw enrichment column, and leave **Ignore blank values** enabled (it's on by default). When the Formula column is blank, Clay doesn't send that property to HubSpot, so the existing HubSpot value stays unchanged. Any other non-blank properties mapped in the same Update object column still update normally.

**If the HubSpot property shows the same value twice** (for example, a job title of "Director of Ops Director of Ops"), check whether the column you map to that property is a formula that joins two values together — such as the HubSpot title and the Clay-enriched title with a space between them. Replace it with the formula from step 2 so only one value is ever sent.

**Limitations:**

-   The delay in step 1 is capped at 600 seconds (10 minutes). If HubSpot fills in the property after the Lookup object column has already run, Clay sees an empty value for that row and writes the Clay-enriched value.
-   If every property mapped in the Update object column is blank for a row, the column shows a "No properties found to update" error — see [Why does my HubSpot Update Object show "No properties found to update"?](#why-does-my-hubspot-update-object-show-no-properties-found-to-update-when-ignore-blank-values-is-enabled) for how to skip those rows with a run condition.

### Why does my HubSpot Update Object show "Required inputs missing" after I deleted a column?

If the column that was previously mapped to the **HubSpot Object ID** field has been deleted from the table, the field retains a stale reference to that removed column. The action sees this as a missing required input and will not run.

**To reconnect:**

1.  Open the Update object column's settings.
2.  Click the **HubSpot Object ID** field — the broken reference will appear in the input.
3.  Clear the existing value, then type `/` to open the column picker and select the column that contains your HubSpot Record IDs.

**Tip:** The most reliable source for the HubSpot Object ID is the `hs_object_id` value returned by a HubSpot **Import source** or **Lookup object** action on the same table. If you are using a plain text column of IDs (for example, values imported from a CSV), the column type does not matter — but the values must exactly match the HubSpot Object IDs of the records you want to update.

### Why does my HubSpot Update Object show "Object not found"?

This error means the value mapped to the **HubSpot Object ID** field is not a valid HubSpot record ID. The most common cause is mapping an email address (or another non-ID value such as a domain or name) to this field. HubSpot's API expects a numeric internal record ID and responds with *"Object not found. objectId are usually numeric"* when any other value is passed.

**To fix:**

1. Open the **Update object** column's settings.
2. Click the **HubSpot Object ID** field and replace the current mapping with a column containing the numeric `hs_object_id` value.

**Where to get `hs_object_id`:**

- **If you imported contacts via Import objects from HubSpot:** The `hs_object_id` field is included in the import result. Select that column.
- **If you don't have the ID yet:** Add a **HubSpot → Lookup object** column before your update step — filter by **Email**, then map the `hs_object_id` from the Lookup result to the **HubSpot Object ID** input in the Update object column.

**Note:** Email addresses cannot be used as a HubSpot Object ID. Use **Lookup object** to find a record by email and retrieve its `hs_object_id`, then pass that value to **Update object**.

### Why do I get "Missing input: Please provide at least one filterable field" when setting up Lookup Object?

This error means you've selected a field to filter by but haven't mapped a value to it yet. The **Lookup Object** setup requires two steps:

1. Under **Fields to filter by**, select a HubSpot property to search against (e.g., **Domain Name** to find a company by domain, or **Email** to find a contact by email address).
2. After you select a field, a new value input appears for that field. Map it to the column in your table that contains the value you want to search for (e.g., your domain column or email column).

Both steps are required — the action needs to know which field to search AND what value to look for. If you select a filter field but leave its value input unmapped, the action can't run and shows this error.

**Tip:** For contacts, **Email** is the most reliable filter field because it's the primary identifier HubSpot uses for contact lookups.

### How do I create a contact-to-company association in HubSpot from Clay?

The **Create object** action does not set associations when **Object type** is **Contact**. Use **Lookup object** and **Create association** in your contacts table to link the contact to its company.

**Step 1 — get the company's `hs_object_id` onto each contact row**

Add a **HubSpot → Lookup object** column to your contacts table:

1.  Set **Object type** to **Company**.
2.  Under **Fields to filter by**, select **Domain Name** (or another shared identifier like email domain).
3.  Map the filter value to the domain column on your contacts table.

The lookup needs a company domain or another searchable identifier on each row. Select the ID of the matching company from the result. If the company does not exist, create it first and use the `id` returned by **Create object**.

**Step 2 — create the association**

Add a **HubSpot → Create association** column:

-   **From object type**: Contact
-   **To object type**: Company
-   **Association type**: select the appropriate relationship (e.g., "Contact to Company")
-   **From Object ID**: the contact's record ID from your HubSpot import, or the `id` returned when **Create object** created the contact
-   **To Object ID**: the matching company ID from the lookup or its creation step

**Note:** The **From Object ID** and **To Object ID** fields appear only after you have selected both object types and an association type.

### How can I track which HubSpot records Clay enriched?

Create a writable custom property in HubSpot, such as a checkbox named **Clay Enriched**. In Clay, use **HubSpot → Update object** and map the HubSpot record ID from your import or lookup to **HubSpot Object ID**. Map the checkbox to `true` and use **Run settings → Only run if** to require the enrichment values you want before writing. See [Conditional runs](conditional-runs.md#running-a-downstream-action-only-after-all-upstream-columns-have-finished).

-   **Track partial enrichment:** Create a number property and map a Formula column that counts populated fields. For example, for two text fields use `[{{Field 1}}, {{Field 2}}].filter(value => value != null && value !== "").length`. Type `/` to insert your columns. To set **Clay Enriched** only when both fields have values, map the checkbox to a formula that checks whether the count is 2.
-   **Track when the enrichment ran:** Map a formula to a custom HubSpot date or datetime property. Use `moment().toISOString()` for a timestamp, or `moment.utc().format("YYYY-MM-DD")` if the property is date-only. This stores the time or date when the formula last evaluated. See [Formulas](formula-generator.md#how-do-i-use-todays-date-in-a-formula) and [HubSpot property formats](https://developers.hubspot.com/docs/api-reference/legacy/crm/properties/guide).
-   **Use the status downstream:** Filter a HubSpot view or segment on **Clay Enriched**. If HubSpot syncs to Salesforce, you can use an active [Salesforce inclusion segment](https://knowledge.hubspot.com/salesforce/create-a-salesforce-inclusion-list) based on the flag to control which HubSpot records are eligible for that sync.

### Is there a single "Create or Update" action for HubSpot contacts or companies?

No — Clay does not have a customer-facing "Create or Update" (upsert) action for HubSpot. To create new records and update existing ones in the same run, use three separate columns:

1. Add a **Lookup object** column. Filter by the same field you will write to when creating (for contacts, use **Email**). This checks whether the record already exists in HubSpot.
2. Add a **Create object** column. Open **Run settings → Only run if** and add a condition that the HubSpot Object ID returned by your Lookup column is empty — this ensures Create only runs for rows where no existing record was found. Also require the value you looked up (for example, the email) to be present, or rows with a blank email will create a new record on every run — see [Why is my HubSpot Create object creating duplicate contacts even though I look them up first?](#why-is-my-hubspot-create-object-creating-duplicate-contacts-even-though-i-look-them-up-first)
3. Add an **Update object** column. Set an **Only run if** condition to check that the Lookup column returned a result, then map the returned `hs_object_id` to the **HubSpot Object ID** input.

**Important:** Map all the fields you want to write (first name, last name, email, job title, and so on) in **both** the Create object and Update object columns. A common mistake is mapping only some fields in the Update object step — for example, mapping only Company — which means the other fields never reach HubSpot for contacts that already exist.

For full details on writing run conditions, see [Conditional runs](conditional-runs.md).

### Why is my HubSpot Create object creating duplicate contacts even though I look them up first?

If you check for existing HubSpot contacts with a **Lookup object** column and only run **Create object** when nothing is found, but HubSpot still gets duplicate contacts, look at rows where the email is blank. Those are usually the cause.

**Why rows with no email create duplicates:**

-   When the email mapped to the Lookup object's **Email** filter is blank for a row, the Lookup object cell doesn't search HubSpot. It shows **Missing input** and returns no value.
-   A run condition like `!{{Look up contact}}?.totalFound` ("only run if totalFound is zero") is **true** when the lookup has no value. A Missing input lookup therefore passes the condition, the same way a lookup that searched and found nothing does.
-   **Create object** then creates a new HubSpot contact, with no email, every time the row runs. A person with no email is never matched, so each run adds another contact.

The blank-input issue affects rows with no email. When the email is present and no contact matches, Lookup object returns `totalFound: 0` and Create object can run. When a contact matches, `totalFound` is 1 or more and Create object is skipped.

**To stop the duplicates:**

1.  Open the **Create object** column, go to **Run settings → Only run if**, and add the email to the condition so the create is skipped when the email is blank. For example: `{{Work Email}} && !{{Look up contact}}?.totalFound`. Type `/` to insert your own email column and lookup column.
2.  *(Optional)* To update contacts that already exist, add an **Update object** column with the run condition `{{Look up contact}}?.totalFound`. Map the record ID from the lookup result (for example, `results[0].id` from your Lookup object column) to the **HubSpot Object ID** input. Without an Update object column, a found contact is skipped and nothing in HubSpot changes.
3.  *(Optional)* For rows with no email, add a second Lookup object column that searches by another identifier, such as a professional profile URL or name plus company.
4.  Merge the duplicate contacts with no email that were already created, in HubSpot.

### Why does my Lookup Object return no results, but my Create Object still fails with "contact already exists"?

**Check whether the two actions use the same email property.** HubSpot has separate email properties:

-   **Email** (`email`) — the primary contact email address.
-   **Work email** (`work_email`) — a separate secondary property for professional email.

If your Lookup Object filters by "Work email" but your Create Object maps data to the standard "Email" property (or vice versa), the lookup will return no results while the create still fails with a duplicate error — the same address already exists under the other field.

**Fix:** Open both column settings and confirm they reference the **same email property**. If your contacts in HubSpot are stored under "Email," update your Lookup Object to filter by "Email" rather than "Work email."

**Check for repeated email addresses in Clay.** Two rows with the same email can both finish the lookup before either creates the contact. One create can then succeed while the other returns **Contact already exists**. Compare the email values on both rows. Use [Auto-dedupe](table-management-settings.md#auto-dedupe) on your email column or remove repeated rows before the write.

**Setting up a create-or-update (upsert) workflow**

To handle both new and existing contacts without hitting duplicate errors:

1.  Add a **Lookup object** column. Configure it to search by the same identifier (e.g., email address) and the same field you write to when creating contacts.
2.  Add a **Create object** column. In **Run settings**, open **Only run if** and add a condition that the ID field returned by your Lookup column is empty — this ensures Create only runs for rows where no existing contact was found. Also require the email you looked up to be present, or rows with a blank email will create a new contact on every run — see [Why is my HubSpot Create object creating duplicate contacts even though I look them up first?](#why-is-my-hubspot-create-object-creating-duplicate-contacts-even-though-i-look-them-up-first)
3.  *(Optional)* Add an **Update object** column for existing contacts. Set an **Only run if** condition to check that the Lookup column returned a result, and map the returned contact ID to the **HubSpot Object ID** input.

For full details on writing run conditions, see [Conditional runs](https://university.clay.com/docs/conditional-runs).

### Does the Lookup Object check all domains on a HubSpot company record, or only the primary domain?

**The Lookup Object searches only the specific HubSpot property you select** — it does not fan out to all domains associated with a company. When you filter by **Domain Name**, Clay searches HubSpot's primary **Company domain name** property (`domain`) only.

HubSpot companies can have multiple domains on a single record — one primary domain and additional alternate domains. The Lookup Object does not search those alternate domains. If your input matches only a secondary domain that is not set as the primary Company domain name in HubSpot, the lookup returns no results even if that domain is associated with an existing HubSpot company record.

**One exception:** When filtering by **Domain Name**, Clay automatically searches both the bare domain and its `www.` variant — for example, both `example.com` and `www.example.com`. You do not need to add the `www.` prefix manually.

**Workaround:** If your contacts match a secondary domain in HubSpot rather than the primary Company domain name, the Lookup Object will not find those companies. The most practical Clay-side approach is to add a second **Lookup Object** column that searches an alternate domain property in HubSpot:

1. In HubSpot, create a custom company property to store the secondary domain (for example, a text property called "Secondary Domain") and populate it for the relevant companies.
2. In Clay, add a second **HubSpot → Lookup object** column. Set **Object type** to Company and set **Fields to filter by** to your custom secondary domain property.
3. Set the second column to run only when the first Lookup Object returns no result: open **Run settings → Only run if** and add a condition that the first Lookup Object column is empty. This turns the second column into a fallback that fires only when the primary domain lookup finds nothing.

You can also update the company's **Company domain name** in HubSpot to match the domain you are searching by, or use the HubSpot Object ID to look up the record directly.

**Alternative: search the domains in a Clay table.** Import HubSpot companies and check whether the source result includes the **Additional domains** property (`hs_additional_domains`). Combine the primary and additional domains in a Formula column. Trim and lowercase each domain, and separate and wrap the values with semicolons (for example, `;example.com;example.net;`). In your contacts table, use [Lookup Rows](lookup-rows.md) with **Contains** and search using the normalized contact domain wrapped in the same delimiters (for example, `;example.net;`). Skip rows without a domain and review any multiple matches before writing to HubSpot.

### Why do I get an `INVALID_OWNER_ID` or `INVALID_INTEGER` error when setting `hubspot_owner_id`?

HubSpot uses two separate identifiers for each user who can own a contact:

-   **Owner ID** — the value used for the `hubspot_owner_id` contact property. This is the `id` field returned by HubSpot's Owners API (`/crm/v3/owners`).
-   **User ID** — HubSpot's internal account ID for the same person, which appears in contexts like HubSpot's Settings → Users & Teams.

These two values are sometimes identical and sometimes different. Passing a user ID where an owner ID is expected returns an `INVALID_OWNER_ID` error — or an `INVALID_INTEGER` error with the message "*X* was not a valid integer (for owner ID)" — even though the ID appears valid in HubSpot.

**Fix:** Use Clay's **Find owner** action to look up the owner by email address. The `id` field in the returned result is the correct owner ID to pass as `hubspot_owner_id` in an Update Object action.

Also, keep the column storing the owner ID as a **Text** type in Clay, not a **Number** type. HubSpot's API expects owner IDs as strings — passing a numeric value can cause type-mismatch errors.

### Why is my HubSpot Owner ID column blank in Clay?

A blank Owner ID column in Clay means the corresponding contact (or other object) in HubSpot does not have an owner assigned. Clay reflects the data present in HubSpot at the time of import — if no owner is set on the record in HubSpot, the Owner ID field will be empty in Clay.

**To resolve:**

1. Open the record in HubSpot and confirm whether an owner is set on the contact.
2. If no owner is assigned, set the owner directly in HubSpot.
3. Once updated in HubSpot, re-run the relevant column in Clay (for example, your **Import objects** source column or a **Lookup object** enrichment) to pull in the updated value.

**Note:** This is different from the `INVALID_OWNER_ID` error, which occurs when an owner *is* set but the wrong identifier type is passed when writing back to HubSpot. See [Why do I get an `INVALID_OWNER_ID` or `INVALID_INTEGER` error?](#why-do-i-get-an-invalid_owner_id-or-invalid_integer-error-when-setting-hubspot_owner_id) for that scenario.

### Why does my HubSpot column still show "Missing authentication" after I reconnect my account?

Each HubSpot column stores a reference to the specific connection it was configured with at creation time. If you **delete** your HubSpot connection and **add a brand-new one**, the new connection gets a new internal ID — but your existing columns still reference the old (now deleted) connection ID. The columns continue to show "Missing authentication" even though the new connection shows **Success** in Settings.

**To avoid this in the future:** When troubleshooting HubSpot authentication, use the **Reconnect** option on your *existing* connection instead of deleting it and adding a new one. In **Settings → Integrations → HubSpot**, click the `···` menu next to your connection and choose **Re-authenticate** or **Update connection**. This refreshes the credential while keeping the same connection ID that your existing columns already reference.

**To fix columns that are already broken:**

1. Open each affected column's settings and change the **Account** dropdown to select the new connection. This updates the column to use the new connection ID.
2. If re-selecting the account in the existing column doesn't resolve the error, create a new column with the same HubSpot action and configuration. New columns automatically pick up the currently active connection and will run successfully.

### Why is the Sequence dropdown empty when I set up "Enroll a contact in a sequence"?

If the Sequence dropdown is empty or shows **No options found**, check that your Clay connection requested the HubSpot sequence permissions. Approving permissions in HubSpot alone does not add scopes to an existing Clay connection.

1.  In Clay, go to **Settings → Connections**. Open the `···` menu on the HubSpot connection your column uses and select **Reconnect**.
2.  Under **Optional scopes**, select **View details about sequences** (`automation.sequences.read`) and **Enroll contacts in a sequence** (`automation.sequences.enrollments.write`). Reconnecting preselects the scopes your connection already had.
3.  Complete HubSpot authorization, then reopen the Sequence dropdown or rerun the rows that failed because the connection lacked these permissions.

If some sequences are still missing, check which HubSpot user authorized the connection. Clay requests the list from HubSpot using that user's ID. Check access with that user in HubSpot.

**Note:** If after enabling these scopes you see an "Authorization failed" error, check the wording. "Your account lacks access to the required scopes" means your HubSpot plan may not include the Sequences feature — see [Why do I get "Authorization failed because your account lacks access to the required scopes"?](#why-do-i-get-authorization-failed-because-your-account-lacks-access-to-the-required-scopes-automationsequencesenrollmentswrite-automationsequencesread) below. "This app hasn't been approved to access the required scopes" means HubSpot App Governance is blocking the scopes — see [Why do I get "Authorization failed because this app hasn't been approved to access the required scopes"?](#why-do-i-get-authorization-failed-because-this-app-hasnt-been-approved-to-access-the-required-scopes-for-example-crmexport-or-automationsequencesenrollmentswrite-crmlistswrite-automationsequencesread) below.

### Why do I get "Authorization failed because your account lacks access to the required scopes [automation.sequences.enrollments.write, automation.sequences.read]"?

This error comes from HubSpot when you attempt to connect an account with Sequences permissions that your HubSpot plan doesn't include. The two scopes listed — `automation.sequences.read` and `automation.sequences.enrollments.write` — are only needed to enroll contacts in HubSpot Sequences, and they are **disabled by default** in Clay's connection flow.

If these scopes were checked during setup and your HubSpot subscription doesn't include the Sequences feature, HubSpot rejects the entire OAuth connection with this error.

**To fix:**

1. Go to **Settings → Connected accounts**.
2. Find your HubSpot account and click **Reconnect**.
3. In the scopes screen, make sure the **Sequences** permissions (`automation.sequences.read` and `automation.sequences.enrollments.write`) are **unchecked**. They're unchecked by default on a new connection, but the reconnect modal keeps the scopes your previous HubSpot connection had, so uncheck them if they're selected.
4. Complete the reconnection flow.

You only need to enable these scopes if you're specifically using Clay to enroll contacts in HubSpot Sequences. For standard CRM syncing, contact and company management, or Audiences setup, leave them unchecked.

### Why do I get "Authorization failed because this app hasn't been approved to access the required scopes" (for example, [crm.export] or [automation.sequences.enrollments.write, crm.lists.write, automation.sequences.read])?

This error comes from HubSpot when your organization has **App Governance** (also called App Permissions) enabled and the Clay app has not been approved to use one or more of the scopes listed in the error. App Governance is a HubSpot feature that lets super admins control which OAuth scopes third-party apps are permitted to access — even when your HubSpot plan supports those scopes. Until the scopes are approved for the Clay app in App Governance, the HubSpot OAuth connection fails with this error. Being a HubSpot super admin doesn't bypass App Governance: the scopes still have to be approved for the Clay app in HubSpot's App Governance settings before the connection succeeds.

A missing scope can also show up when a **Create object** or **Update object** action runs, even if lookups still work. Check that the connection has the write scope for the object you’re updating, such as `crm.objects.contacts.write` for contacts. If your organization uses App Governance, ask a HubSpot super admin to approve the required scope for Clay, then reconnect with that scope selected.

The scopes in the error message are the ones Clay requested during that connection attempt. Common examples:

-   `crm.export` — used to export CRM records in bulk (for example, when importing records via the HubSpot source or the Audiences HubSpot import). Enabled by default in Clay's HubSpot connection.
-   `crm.lists.write` — used by the **Add record to list** action. Enabled by default in Clay's HubSpot connection.
-   `automation.sequences.read` and `automation.sequences.enrollments.write` — used by the **Enroll a contact in a sequence** action. Disabled by default; they're only requested if you check them under **Optional scopes** when connecting or reconnecting HubSpot.

**If you only need to add contacts to a HubSpot list,** you don't need the sequence scopes. The **Add record to list** action needs `crm.lists.write`, not `automation.sequences.read` or `automation.sequences.enrollments.write`. Clay only requests the optional scopes that are checked under **Optional scopes** in Clay's connection modal, so unchecking both sequence scopes when you reconnect removes them from the request. Your HubSpot super admin then only needs to approve `crm.lists.write` (and any other scopes still listed in the error). You choose which scopes Clay requests in Clay's reconnect modal; your super admin approves them in HubSpot's App Governance settings.

**To fix:**

1.  In HubSpot, go to **Settings → Integrations → Connected Apps** (or search "App Governance" in HubSpot Settings).
2.  Find **Clay** in the list and click **Manage**.
3.  On the app detail page, expand **App access and permissions**.
4.  Under **Conditionally required** permissions, enable every scope listed in the error message (for example, `crm.export`, or `automation.sequences.read`, `automation.sequences.enrollments.write`, and `crm.lists.write`).
5.  Return to Clay, go to **Settings → Connections**, find your HubSpot connection, and click **Reconnect** to complete the authorization. If you're setting up **Enroll a contact in a sequence**, make sure both sequence scopes are checked under **Optional scopes** in the reconnect modal. If you don't use that action, make sure both sequence scopes are unchecked. The reconnect modal keeps the scopes your previous HubSpot connection had, so review the **Optional scopes** checkboxes before you continue.

**Note:** Only a HubSpot super admin can approve permissions in App Governance. If you are not a super admin, ask your HubSpot account administrator to complete steps 1–4.

### Why do I get "You don't have the right permissions to install Clay" when connecting HubSpot?

Check both the permissions Clay requests and the permissions your HubSpot user has to install the app.

1.  In Clay, go to **Settings → Connections** and open a new HubSpot connection or select **Reconnect** on the existing one. Under **Optional scopes**, leave off any permissions for features your HubSpot account doesn't have, such as custom objects or sequences.
2.  Complete authorization in HubSpot. If the error persists, ask your HubSpot Super Admin to check your App Marketplace access, whether you can install Clay, and the [permissions required to connect the app](https://knowledge.hubspot.com/integrations/resolve-a-request-for-integration-permissions-error).

If the message says the app hasn't been approved for specific scopes, follow the App Governance steps above.

### Why does my HubSpot Create Object show "Invalid input" on some rows?

When a row is missing a required input — for example, the company ID needed to associate a new Lead with a company — Clay shows an **"Invalid input"** error for that row (e.g., *"Invalid input: Please provide all association fields"*). This error is separate from authentication errors: it means the row does not have the data needed to complete the create request.

**Fix:** Add a run condition so the action only runs on rows where the required field is populated. Open the column settings, go to **Run settings → Only run if**, and add a condition that checks the required input field is not empty. Rows without the required value will be skipped cleanly without showing an error.

**Tip:** If you see both "Missing authentication" and "Invalid input" errors in the same column, resolve the authentication issue first (see the FAQ above), then re-run the column to identify which remaining errors are due to missing field values.

### Why does my HubSpot Update Object show "No properties found to update" when Ignore blank values is enabled?

This error appears when **every** property mapped in that column is blank for a given row. When **Ignore blank values** is enabled (the default), Clay strips all blank fields from the payload before sending to HubSpot. If every mapped field is blank, nothing is left to send — and HubSpot returns "No properties found to update," which Clay surfaces as an error in the cell.

This is different from the case where some mapped fields have values: when at least one field is populated, the blank fields are simply skipped and the non-blank ones are sent to HubSpot normally.

**Fix:** Add a run condition so the column only fires when the source input has a value. Open the column settings, go to **Run settings → Only run if**, and add a condition that checks the mapped source field is not empty. Rows with no value will be cleanly skipped with no error.

**Note:** The older **Update Contact** and **Update Company** actions handle this case differently — they return a success result with "Nothing to update" instead of an error. If you previously used one of those actions and recently switched to **Update Object**, this difference in behavior is expected.

### Why do HubSpot property fields not appear in the Update Object mapping section?

When you open an **Update Object** column and select an **Object type**, the available HubSpot properties are fetched from your HubSpot account in real time. Both **Create object** and **Update object** show only writable HubSpot properties for the selected object type. If a particular property is missing, check whether HubSpot marks it as read-only. To write a contact’s name, map **First Name** and **Last Name** separately. To store one combined value, map a formula that joins the names to a writable single-line text property.

If the field picker is empty or the mapping section shows no properties, check the following:

**The fields may still be loading.** Property lists are retrieved from HubSpot's API asynchronously — wait a few seconds after selecting the Object type before assuming something is wrong. If nothing appears after waiting, close and reopen the column settings to trigger a fresh fetch.

**The HubSpot connection may be missing required OAuth scopes.** Clay uses the `crm.schemas.companies.read` and `crm.schemas.contacts.read` scopes to load property lists for Company and Contact objects (for deals, `crm.schemas.deals.read` is also required). If these scopes were not granted when you first connected HubSpot, the field picker returns no properties. To fix this, open **Settings → Integrations → HubSpot**, click the `···` menu next to your connection, and choose **Re-authenticate** — this re-requests the full scope set without changing your connection ID or breaking existing columns.

**The connection may be broken or expired.** If Clay cannot reach HubSpot with a valid access token, the field picker silently returns no properties. Open the column settings and verify the selected account shows **Success** in Settings. If it shows an error, see the FAQ above ("Why does my HubSpot column still show 'Missing authentication' after I reconnect my account?") for how to restore the credential without losing your column configurations.

### How can I create HubSpot notes from Clay?

Clay's HubSpot integration does not include a native action for creating Notes. To create notes from Clay, use the **HTTP API** integration with a HubSpot Private App token to call HubSpot's CRM objects endpoint directly.

**Setup:**

1. In your Clay table, add an **HTTP API** column.
2. Set the **Method** to `POST` and the **URL** to `https://api.hubapi.com/crm/v3/objects/notes`.
3. Add an `Authorization` header set to `Bearer <your-private-app-token>`.
4. In the request body, include a `properties` object with the fields you want to populate:
   - `hs_timestamp` — the date and time of the note in ISO 8601 format (e.g. `2024-01-15T10:00:00Z`)
   - `hs_note_body` — the text content of the note
   - `hubspot_owner_id` — optional; the HubSpot owner to assign the note to. Use Clay's **Find owner** action to get the correct owner ID.
5. To associate the note with an existing contact, deal, or other HubSpot object, include an `associations` array in the request body. For a note-to-contact link, use HubSpot association type `202`.

**Tip:** Use the `hs_object_id` returned by a HubSpot **Lookup object** column to get the correct object ID for the association target.

If a note you created does not appear in HubSpot, confirm that your HubSpot role has permission to view unassigned notes and that your HubSpot view filter includes notes.

### How do I update a HubSpot contact from a company row?

Add **Get associated objects**, set **From Object Type** to **Company** and **To Object Type** to **Contact**, then map **From Object ID** to the company record ID. Select one contact ID from the results and map it to **HubSpot Object ID** in an **Update object** action with **Object Type** set to **Contact**.

Each **Update object** run takes one record ID. To update multiple contacts from a result, use [Send table data](send-table-data.md) to send each contact to its own row, then map that row's ID to **Update object**. **Get associated objects** returns up to 20 results per run.

### Why does "Get associated objects" return at most 20 results, even when HubSpot shows more?

The "Get associated objects" action has a maximum result count of 20 per run, enforced in Clay's code. The **Limit** field accepts values between 1 and 20 — entering a higher value is not possible. The action does not paginate the association results: if an object has more than 20 associated records in HubSpot, only up to 20 are returned in a single run. There is no built-in way to retrieve more than 20 associated objects through this action in a single run.

### Why does "Get associated objects" return No data even though the association exists in HubSpot?

The most common cause is a mismatch between **From Object Type** and the actual type of the record whose ID you pass as **From Object ID**. Clay passes both values directly to HubSpot's API without checking that they match — if they don't, HubSpot queries the wrong path and returns `{"results":[],"totalFound":0}`, which Clay renders as **No data**.

For example, to retrieve all deals associated with a contact, both settings must reference the same contact record:

-   **From Object Type:** Contact
-   **To Object Type:** Deal
-   **From Object ID:** the contact's numeric `hs_object_id` (not a company ID, email address, or any other value)

If **From Object Type** is set to Company but **From Object ID** holds a contact's `hs_object_id` (or vice versa), HubSpot returns empty results even though the association is correctly set up in HubSpot.

**To fix:** Open the column settings and confirm that **From Object Type** matches the actual type of the record you're looking up associations for, and that **From Object ID** is mapped to the `hs_object_id` of that same object type. The most reliable source for `hs_object_id` is the **Import objects from HubSpot** source or a **Lookup object** action for the matching object type.

### Why can't I import HubSpot Activities (calls, emails, meetings, notes, or tasks) into Clay?

HubSpot Activities — including calls, emails, meetings, notes, and tasks — are not available as importable object types through Clay's HubSpot integration. Clay's HubSpot integration connects to HubSpot's CRM Objects API, which covers **Company**, **Contact**, **Deal**, **Lead**, and **custom objects**. It does not connect to HubSpot's separate Engagements API where Activity types live — so Activity types do not appear in the object type selector regardless of your HubSpot plan, settings, or permissions.

**Workaround — rollup properties:** Create HubSpot rollup properties on your Contact or Company objects to capture the activity data you need. For example, to track completed meetings for a contact, create a Contact property in HubSpot that stores the most recent completed meeting date — populated by a HubSpot workflow or rollup. Once those properties are in place, import the Contact or Company into Clay using the **Import objects from HubSpot** source or a **Lookup object** action; Clay reads the rollup property like any other contact or company field. Using date-based rollup properties (rather than booleans) lets you compute recency-based values in Clay with a formula, such as the number of days since the last completed meeting.

**Advanced workaround — HTTP API:** To fetch raw Activity records directly, use Clay's **HTTP API** integration with a HubSpot Private App token to call HubSpot's Engagements endpoints — for example, `https://api.hubapi.com/crm/v3/objects/calls` for calls or `https://api.hubapi.com/crm/v3/objects/meetings` for meetings. This requires configuring the HTTP API action manually and does not use Clay's native HubSpot connection.

### Should I use Lookup in Audiences or a live HubSpot lookup to pull CRM context into a workflow?

If HubSpot is connected to [Clay Audiences](audiences.md#importing-from-hubspot), you can pull HubSpot context into a table or workflow in two ways: `Lookup in Audiences`, which reads the HubSpot records Clay has already synced into Audiences, or a native HubSpot action such as **Lookup object** or **Get associated objects**, which reads from your HubSpot account when the step runs.

The following table compares `Lookup in Audiences` with live HubSpot actions for pulling CRM context:

| | `Lookup in Audiences` | Live HubSpot action (**Lookup object**, **Get associated objects**) |
|---|---|---|
| Where the data comes from | HubSpot records already synced into Audiences | Your HubSpot account, at the time the step runs |
| HubSpot API calls | None — reads Clay's Audiences data | Calls HubSpot's API each time the step runs |
| How current the data is | As of the last Audiences HubSpot sync — see [Importing from HubSpot](audiences.md#importing-from-hubspot) for the sync schedule | Current HubSpot values |
| HubSpot objects available | Contacts, Companies, and Deals | Company, Contact, Deal, Lead, and custom objects |
| HubSpot activities (calls, emails, meetings, notes) | Not available | Not available |

**HubSpot activities aren't available through either option.** The Audiences HubSpot source imports Contacts, Companies, and Deals only — unlike the Salesforce source in Audiences, it has no option to import activities. Clay's native HubSpot actions don't read calls, emails, meetings, or notes either; **Get associated objects** returns associated Company, Contact, Deal, Lead, and custom object records, not activities. To reference HubSpot activity history in downstream steps or messaging, use one of the workarounds in [Why can't I import HubSpot Activities (calls, emails, meetings, notes, or tasks) into Clay?](#why-cant-i-import-hubspot-activities-calls-emails-meetings-notes-or-tasks-into-clay):

-   **Rollup properties:** Store the activity data you need in HubSpot rollup properties on the Contact or Company. A live **Lookup object** action reads them like any other property, and `Lookup in Audiences` reads them once you add them to your Audiences HubSpot import field mapping.
-   **HTTP API:** Call HubSpot's Engagements endpoints directly with Clay's **HTTP API** integration and a HubSpot Private App token.

**Call transcripts and other data in a data warehouse:** To combine HubSpot context with data stored in your warehouse, such as call transcripts, add a Snowflake, Google BigQuery, or Databricks lookup step alongside your HubSpot steps. Select only the columns you need so results stay within Clay's cell size limits — see [Manage cell data](manage-cell-data.md).

### Can I create HubSpot tasks from Clay?

Clay's HubSpot integration does not include a native action for creating Tasks — tasks aren't one of the object types available in the HubSpot **Create object** action. To create HubSpot tasks from Clay, use the **HTTP API** integration with a HubSpot Private App token to call HubSpot's Tasks API directly.

**Setup:**

1.  In HubSpot, go to **Settings → Integrations → Private Apps**, create a private app with permission to create tasks, and copy its access token.
2.  In your Clay table, add an **HTTP API** column.
3.  In the column's **Account** section, open **Select account** and click **Add account**. Under **API Request Headers**, add a key-value pair with the key `Authorization` and the value `Bearer <your-private-app-token>`. See [HTTP API integration](https://university.clay.com/docs/http-api-integration-overview) for details.
4.  Set the method, endpoint, and JSON body as described in [HubSpot's Tasks API guide](https://developers.hubspot.com/docs/api-reference/legacy/crm/activities/tasks/guide).
5.  Save the column and test it on 1 row before running it on the whole table.

To create HubSpot notes instead, see [How can I create HubSpot notes from Clay?](#how-can-i-create-hubspot-notes-from-clay)

### How do I find which Clay tables are creating contacts in HubSpot?

If contacts, companies, or other records are arriving in your HubSpot CRM from Clay and you want to know which tables or workflows are sending them, check which resources use your HubSpot connection in **Settings → Connections**.

1.  Go to `Settings` > `Connections` and type "hubspot" into the search bar.
2.  If your workspace has more than one HubSpot connection (for example, one per teammate), repeat the next steps for each one — the **Added by** column shows who connected each account.
3.  Click the count in the **Resources** column for a HubSpot connection (or click `…` > **View resources**). A panel opens with the message "This connection is used in the resources below."
4.  Expand each workbook and table in the panel. Under each table you'll see the columns and sources that use this connection, listed by column or source name — for example, `Create object`, `Look up object`, or `Import objects from HubSpot`.
5.  Tables with a column that uses the HubSpot **Create object** action are the ones creating new records in HubSpot. Click the external-link icon next to a table to open it in a new tab and review that column.

The panel also lists Audiences, Claygents, Signals, Ads, workflows, and functions that use the connection. Use the **Resource type** filter to narrow the list. For more detail, see [Viewing resources that use a connection](connections-and-integration-accounts.md#viewing-resources-that-use-a-connection).
