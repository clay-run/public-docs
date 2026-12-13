---
title: Salesforce integration FAQs
description: Answering common questions about connecting and troubleshooting the
  Salesforce integration.
last_synced: 2026-04-26T01:40:34.981Z
---

# Salesforce integration FAQs

Answering common questions about connecting and troubleshooting the Salesforce integration.

This doc answers common questions about connecting and troubleshooting the Salesforce integration. For setup instructions and how to use Salesforce actions in Clay, see [this doc](https://www.clay.com/university/guide/salesforce-integration-overview).

## What permissions and scope do I need for the Salesforce enrichment?

**Required Permissions for Your Clay User**

To connect Clay to Salesforce, your Clay user needs:

1.  Access Identity Information (profile, email, address, phone)
2.  Manage User Data via APIs
3.  Perform Requests Anytime (refresh\_token, offline\_access)

An OAuth user must set up the initial connection. After that, by default, any member of your Clay workspace can use that Salesforce connection. On Enterprise plans, workspace admins and the member who added the connection can limit a Salesforce connection to specific people and groups — see [Can I give some Clay users read-only Salesforce access and others write access?](#can-i-give-some-clay-users-read-only-salesforce-access-and-others-write-access)

**Connection Scope and Permissions**

The Salesforce connection is tied to the OAuth user who sets it up:

-   **Data Pull**: Import or look up Salesforce records, limited to the fields and objects the OAuth user can access
-   **Data Push**: Create or update Salesforce records where the OAuth user has write access

For sensitive fields, you can create a permission set to restrict the OAuth user's access.

## What controls are available at the connector level versus inside individual tables?

When you connect Salesforce to Clay, access control works at two levels:

**Connector level (Salesforce controls this)**

The Salesforce user you authenticated with determines everything Clay can read or write. Clay's Salesforce actions — lookup, create, update, upsert — are all restricted to whatever that user is permitted to do in Salesforce. If the user cannot read the Opportunity object in Salesforce, Clay cannot read it either. If the user has write access to `Account.Website`, every Clay table using that connection can update that field.

Permissions are managed entirely on the Salesforce side, through that user's profile, permission sets, field-level security, org-wide defaults, sharing rules, and role hierarchy.

**Table (workbook) level (Clay controls this)**

Inside a Clay table, you configure which actions to run (such as Lookup Record, Create Record, Update Record) and which fields to read or write for each action. Field update behavior is set per table, not at the connection level. These table-level settings determine what the table _attempts_ to do — the connected Salesforce user's permissions are still the final gate on what actually succeeds.

**There is no table-level permission isolation in Clay**

You cannot restrict individual tables to specific Salesforce objects or fields. For example, there is no setting that says "only table A can update the Website field on accounts" or "only tables B and C are allowed to read contacts and opportunities." All Clay tables that use the same connection share the same Salesforce access as the connected user.

If you need different tables to have different levels of access — for example, one table that can only read and another that can write — create separate Salesforce connections authenticated as different Salesforce users, each with the appropriate Salesforce permissions. Then select the correct connection when setting up each table's actions.

For guidance on creating a Salesforce integration user with scoped access, see [Creating a restricted Salesforce user](https://university.clay.com/docs/creating-a-restricted-salesforce-user).

## Can I give some Clay users read-only Salesforce access and others write access?

Yes, by combining two controls. A Salesforce connection in Clay has no read-only or read/write setting of its own:

-   **What a Salesforce connection can read or write** is set in Salesforce, by the permissions of the Salesforce user the connection authenticates as (the signed-in user for **User Sign In**, or the **Run As** user for **Client Credentials**).
-   **Which Clay users can use a Salesforce connection** is set in Clay, by the connection's access setting in `Settings` → `Connections`. By default, every Salesforce connection is shared with `Anyone in the workspace`.

A workspace can have more than one Salesforce connection, so you can set up one Salesforce connection for read-only Clay users and another for Clay users who are allowed to write to Salesforce:

1.  **In Salesforce, set up two Salesforce users** — one whose profile or permission sets grant only **Read** on the objects and fields Clay uses, and one that also grants **Edit** (and **Create**, if Clay should create records). See [Creating a restricted Salesforce user](creating-a-restricted-salesforce-user.md).
2.  **In Clay, add a Salesforce connection for each Salesforce user** in `Settings` → `Connections`. Give each connection a clear name, such as "Salesforce – read only" and "Salesforce – read/write".
3.  **Restrict the read/write Salesforce connection (Enterprise plans).** In `Settings` → `Connections`, find the read/write Salesforce connection, choose `Specific people and groups` under access settings, add the members or user groups who are allowed to write to Salesforce, and click `Save`.
4.  **Leave the read-only Salesforce connection set to `Anyone in the workspace`**, so every member can look up and import Salesforce records.

Members who aren't on a Salesforce connection's access list don't see that connection when they set up Salesforce columns, sources, or workflows. For the full list of what restricted members can and can't do — including running existing columns that already use the connection — see [Access settings for connections](access-settings-for-connections.md).

**Connection access settings are available on Enterprise plans.** In workspaces on other plans, every Salesforce connection is shared with `Anyone in the workspace`: all members can select either Salesforce connection, and Salesforce enforces what each connection can actually read or write. If you're on an Enterprise plan and don't see access settings on your Salesforce connections, contact Clay support.

**Salesforce license cost:** You don't need a full Salesforce user license for each Clay connection. **Client Credentials** connections work with Salesforce Integration User and API-only licenses — see [What Salesforce license type is required to connect Clay?](#what-salesforce-license-type-is-required-to-connect-clay)

## How much data does Clay read from Salesforce, and can I limit it to only the records I enrich?

Clay does not read or sync your whole Salesforce org. The Salesforce integration only reads the records you point it at, so you control how many Salesforce rows Clay reads. For example, if you only enrich 15,000 accounts per day, you can scope Clay so that only those 15,000 accounts are read.

**What Clay reads from Salesforce depends on how you use the integration:**

-   **Import sources:** The **Import records from a Salesforce list**, **Import records from a Salesforce report**, and **Import records from a Salesforce SOQL query** sources read only the records returned by the list view, report, or SOQL query you select. Records outside that list view, report, or query are not read.
-   **Lookup actions:** The **Lookup record** and **Lookup records via SOQL** actions run a separate query for each Clay row that runs, using that row's search values. Salesforce reads from lookups scale with the number of rows you run, not with the total number of records in your Salesforce org. The **Lookup record** action returns at most 5 matching records per row.
-   **Connected user permissions:** Every read is made with the connected Salesforce user's credentials, so Clay can only read the objects, fields, and records that user can access in Salesforce.

**How to limit the number of Salesforce records Clay reads:**

1.  Filter the Salesforce list view or report you import so it only includes the records you want to enrich, or write a SOQL query with a `WHERE` clause and a `LIMIT` clause (for example, `SELECT Id, Name, Website FROM Account WHERE Enrich_Today__c = true LIMIT 15000`). The import sources don't have a separate "row limit" setting — the list view, report, or query is how you scope the import.
2.  Add [run conditions](https://university.clay.com/docs/conditional-runs) to Lookup columns so they only run on rows that need them.

**Import limits:** The SOQL source imports up to 50,000 records per import, and the report source imports up to 2,000 rows. See [Why did my Salesforce report import only bring in 2,000 rows when my report has more?](#why-did-my-salesforce-report-import-only-bring-in-2000-rows-when-my-report-has-more) for details.

**Re-syncs:** By default, Salesforce imports re-sync every 24 hours, and each re-sync reads the records currently in your list view, report, or query. To change this, see [What are the default sync settings for CRM integrations?](#what-are-the-default-sync-settings-for-crm-integrations)

**Writing to Salesforce:** Connecting Salesforce or importing records into a Clay table never writes to Salesforce. Clay tables only write to Salesforce when you add a **Create record**, **Update record**, **Create or update object** (upsert), or **Convert lead** action, and those actions only send the fields you map. [Clay Audiences](audiences.md) has its own optional Salesforce export, which is configured separately in Audiences settings.

## What Salesforce license type is required to connect Clay?

The license requirement depends on which connection method you use:

-   **User Sign In (OAuth):** Requires a **full Salesforce user license**. Salesforce Integration User licenses and API-only licenses cannot complete the browser-based OAuth approval flow that User Sign In requires. Attempting to connect with one of these license types results in an `OAUTH_APPROVAL_ERROR_GENERIC` error.
-   **Client Credentials:** Works with **Salesforce Integration User licenses and API-only licenses**. Because Client Credentials connects server-to-server without a browser login, it is not subject to the same OAuth flow restriction.

If your org uses a dedicated integration or service account with an API-only or Integration User license, use the **Client Credentials** method. For setup instructions, see [Connecting to Salesforce](https://university.clay.com/docs/salesforce-integration-overview).

## When should I use Client Credentials instead of User Sign In?

Use **Client Credentials** when you want a Salesforce connection that is stable and not tied to any individual employee. Two reasons most commonly drive this choice:

**Employee turnover.** A User Sign In connection stores an OAuth refresh token tied to the specific Salesforce user who authenticated. When that person leaves the company and their Salesforce account is deactivated, Salesforce revokes their tokens — and the Clay connection stops working. Client Credentials authenticates using a Connected App's consumer key and consumer secret, not a personal token. Because the app's credentials are independent of any individual, the connection remains active even when employees leave.

**License cost.** User Sign In requires a full Salesforce user license. Client Credentials works with Salesforce Integration User licenses and API-only licenses, which are typically less expensive. This lets you dedicate a purpose-built service account to Clay without consuming a paid Sales seat.

If both concerns apply — you want resilience to employee turnover and prefer a lower-cost license — Client Credentials is the recommended approach. For setup instructions, see [Connecting to Salesforce](https://university.clay.com/docs/salesforce-integration-overview).

## How do I switch from User Sign In to Client Credentials?

You can switch an existing User Sign In connection to Client Credentials in place using **Reconnect** — you do not need to add a new connection or update individual Clay tables. All tables, columns, and workflows that reference the connection automatically use the updated credentials on their next run.

**Your existing Clay tables will not be disrupted**, as long as the Salesforce user configured as the "Run As" user in your Salesforce External Client App has the same object and field permissions as the user currently connected via User Sign In.

**Optional — see which resources use this connection before switching.** Navigate to `Settings` → `Connections` → `Salesforce`, click `…` next to the connection, and select **View resources**. A panel lists every workbook, table, function, Claygent, Audience, Signal, and Ad that references this connection — useful to confirm the scope before changing credentials.

**Step 1: Set up Client Credentials in Salesforce.** Your Salesforce admin needs to create an External Client App and configure it for Client Credentials. See [Client Credentials setup instructions](salesforce-integration-overview.md#client-credentials-integration-user) in the Salesforce integration overview for the full steps.

**Step 2: Reconnect the existing connection in Clay.**

1.  In the home sidebar, click `Settings` → `Connections`.
2.  Select `Salesforce` and find the User Sign In connection you want to switch.
3.  Click `…` next to it and choose **Reconnect**.
4.  In the reconnect modal, select **Client Credentials**.
5.  Fill in your **My Domain URL**, **Consumer key**, and **Consumer secret** from your External Client App.
6.  Click `Authenticate` to save.

The connection updates in place — every Clay table and column that referenced the original User Sign In connection will automatically use the new Client Credentials on its next run. No table-by-table update is needed.

## How do I verify which Salesforce user is associated with my connection?

Once you've tested a Salesforce connection, Clay saves the result and displays the connected SFDC user and Salesforce org directly in the connections list — so you can see which account each connection belongs to at a glance without re-testing.

To populate the connections list display (or to re-verify a connection):

1.  In the home sidebar, click `Settings` → `Connections`.
2.  Select `Salesforce`.
3.  Find the connection you want to verify and click the `…` menu next to it.
4.  Select `Test Connection`.

The test confirms the connection is valid and shows the SFDC user's email address and the Salesforce org it is attributed to. Clay saves this information to the connection, and it appears in the connections list going forward. If you see the wrong user, reconnect using the correct Salesforce account.

## How do I change or delete the default Salesforce connection?

**Changing the default:** Setting a connection as default is a **workspace admin–only** action — non-admin workspace members do not see the **Set as default** option in the `…` menu. To update the default, ask a workspace admin to change it in `Settings` → `Connections`, or have an admin update your user role. For details on connection management permissions, see [Connections and integration accounts](./connections-and-integration-accounts.md).

**Deleting the default connection:** You can delete a connection that is currently set as default. When you do, Clay automatically reassigns the default to the next available Salesforce connection. If no other connection exists, the default is cleared. Note that deleting any connection requires you to be either the person who originally added it or a workspace admin — you cannot delete a connection added by someone else unless you are an admin.

**What changing the default affects:** Setting a new default applies only to Salesforce columns you create after making the change. Existing columns and workflows continue to use the connection they were originally configured with — changing the default does not update them. To have all existing columns switch to a different Salesforce account, use **Reconnect** on the connection those columns already reference: this updates the credentials in place, so every column referencing that connection picks up the new account on its next run. See [Connections and integration accounts](./connections-and-integration-accounts.md) for the full reconnect walkthrough.

## Why is a Salesforce object (such as Account) not appearing in Clay?

The objects available in Clay are determined entirely by the permissions of the Salesforce user whose credentials were used to authenticate the integration. Clay queries Salesforce's API for the full list of accessible objects — it does not maintain its own allowlist or blocklist. If an object like Account is missing from the dropdown, it means the connected Salesforce user does not have access to it in Salesforce.

**Things to check on the Salesforce side:**

-   **Object-level permissions:** Does the connected user's profile or permission set include **Read** access to the Account object? In Salesforce, go to `Setup` → `Profiles` (or `Permission Sets`) → find the user's profile → `Object Settings` → `Account` → confirm `Read` is enabled.
-   **Org-wide sharing defaults:** Are there sharing rules that restrict Account visibility for this user? Go to `Setup` → `Sharing Settings` and check the organization-wide default for Accounts.
-   **API access per object:** Some Salesforce orgs restrict which objects are accessible via the API. Confirm the Account object is API-accessible for the connected user.
-   **Permission set license (Salesforce Integration User license only):** If the connected user has a **Salesforce Integration** user license (a lower-cost, API-only license designed for system integrations), standard object permissions must be granted through a permission set whose **License** field is set to **Salesforce API Integration** — not the default **Salesforce** license type. A permission set using the **Salesforce** license will appear to be assigned successfully in Salesforce Setup, but its object permissions do not take effect for Salesforce Integration license holders, leaving standard objects like Account, Contact, and Lead absent from Clay's dropdown even after the assignment. To resolve this: go to `Setup` → `Users` → open the integration user → under **Permission Set License Assignments**, confirm **Salesforce API Integration** is listed (add it if it is not). Then create a new permission set with **License** set to **Salesforce API Integration**, grant **Read** (and **Edit** if needed) on the required objects under **Object Settings**, and assign that permission set to the integration user. After saving in Salesforce, click **Refresh fields** in Clay.

Once your Salesforce admin grants the necessary permissions, the updated access will be reflected in Clay automatically. You can verify by logging into Salesforce as the connected user and confirming Account records are visible there.

For guidance on setting up an integration user with the right object access, see [Creating a restricted Salesforce user](https://university.clay.com/docs/creating-a-restricted-salesforce-user).

## How do I get a field I just created in Salesforce to appear in Clay?

The answer depends on where you want to use the new field in Clay.

**In a Create Record or Update Record enrichment (Clay table)**

Open the action column, scroll to the **Map fields** section, and click **Refresh**. This re-fetches the object's field definitions live from Salesforce. Once the field list updates, click **+ Add field** to find and add your new field.

**In a Lookup Record enrichment (Clay table)**

Open the Lookup Record column and click **Refresh fields** in the **Object Field(s)** section. This re-fetches the field list from Salesforce and adds any newly created fields to the selector.

**In Audiences (Salesforce sync field mapping)**

Open the Salesforce source settings in Audiences — Clay fetches the available field list live from Salesforce each time you open the settings panel, so no reconnect or refresh is needed. Add your new field to the import mapping, then save. When you save, Clay fills in the new field on records already in your audience from each record's most recently synced copy. Records whose value in Salesforce was set or changed after Clay last synced them get the value when they're next modified in Salesforce or at the weekly full sync — see [I added a new Salesforce field to my mapping but some records are missing data for it](audiences.md#i-added-a-new-salesforce-field-to-my-mapping-but-some-records-are-missing-data-for-it).

**If the new field still doesn't appear after refreshing**

The most likely cause is Field-Level Security (FLS) — the Salesforce user connected to Clay does not have Read access to the new field. Salesforce's describe API only returns fields the connected user can read, so any field blocked by FLS is absent from Clay's pickers regardless of when it was created. Ask your Salesforce admin to grant **Read** access (and **Edit** access if you plan to write data back) to the field via **Setup** → **Profiles** (or **Permission Sets**) → the user's profile → **Object Settings** → **Field Permissions**. After the permission is updated, reopen the column or the Audiences mapping settings and the field will appear.

For more detail on field-level security and Clay, see [Why are some Salesforce fields missing from the Map fields panel?](#why-are-some-salesforce-fields-missing-from-the-map-fields-panel-in-the-update-record-or-create-record-action) and [Why are some Salesforce fields missing from the Object Field(s) selector?](#why-are-some-salesforce-fields-missing-from-the-object-fields-selector-in-the-lookup-record-action)

## Why is a Salesforce field not appearing in the Lookup Record field picker?

If a specific field is visible in Salesforce but missing from Clay's Lookup Record dropdown, the most common reason is the field's **data type**. Clay populates the Lookup Record field picker by calling Salesforce's `describeSObject` API and filtering to fields that are both string-typed (text, picklist, email, URL, etc.) and marked as **filterable** by Salesforce — meaning they can be used in a SOQL `WHERE` clause.

Fields that Salesforce marks as non-filterable — most notably **Long Text Area**, **Rich Text Area**, and **Encrypted Text** fields — do not appear in the Lookup Record dropdown. This is a Salesforce restriction: these field types cannot be used as filter criteria in queries, so Clay cannot use them to look up records.

**Permissions are not the issue** if the field is visible to your Salesforce users but still absent from the Clay dropdown. Field-type filtering is applied on top of access checks.

**Workaround**

To use a Long Text Area (or other non-filterable) field as a lookup key in Clay, store a copy of the value in a filterable field type:

1.  In Salesforce, create a new **Text** field on the same object.
2.  Populate the new Text field with the same value using a Salesforce Flow or a formula field.
3.  In Clay, use the new Text field as your Lookup Record match field.

Once the value is in a filterable Text field, it will appear in the Clay Lookup Record dropdown and can be used as a match key.

## Why are some Salesforce fields missing from the Object Field(s) selector in the Lookup Record action?

**Object Field(s)** lists the Salesforce fields you can match on. For each field you select, map a Clay column or enter a value in the corresponding **[field name] to search for** input.

The lookup returns all fields on each matching record that the connected Salesforce user can read. Open a result cell and add the returned field you need as a column.

Clay populates the Object Field(s) list by calling Salesforce's object describe API with the connected Salesforce user's credentials. Salesforce's describe API respects field-level security (FLS): fields that the connected user does not have **Read** access to are not returned, so they never appear as selectable options in Clay. The picker also applies [field-type and filterability restrictions](#why-is-a-salesforce-field-not-appearing-in-the-lookup-record-field-picker).

**How to fix it:**

1. **Update field-level security in Salesforce.** Ask a Salesforce admin to go to `Setup` → `Profiles` (or `Permission Sets`) → find the profile or permission set assigned to the connected Salesforce user → `Object Settings` → select the relevant object (for example, `Contact`) → `Field Permissions`. Enable **Read** access for each field that should appear in Clay.
2. **Refresh the field list in Clay.** After the permission change is saved, open the Lookup Record column in your Clay table and click **Refresh fields**. This re-fetches the object's field definitions from Salesforce and adds the newly accessible fields to the Object Field(s) selector.
**To confirm which Salesforce user your connection is authenticated as**, go to `Settings` → `Connections` → `Salesforce`, click `…` next to your connection, and select `Test Connection`. Clay displays that user's email address — confirm the user has the correct FLS permissions for the fields you need.

## Why are some Salesforce fields missing from the Map fields panel in the Update Record or Create Record action?

If a Salesforce field exists in your org but doesn't appear when you click **+ Add field** in the **Map fields** panel of an Update Record or Create Record action, the most common cause is **field-level security (FLS)**.

Clay populates the Map fields picker by calling Salesforce's object describe API with the connected Salesforce user's credentials. Salesforce's describe API respects FLS: fields that the connected user does not have **Edit** access to (for Update Record) or **Create** access to (for Create Record) are excluded from the response and never appear as options in Clay. Unlike the Object Field(s) selector in the Lookup Record action — which only requires **Read** access — the Map fields panel for write actions requires the appropriate write permission on each field.

**How to fix it:**

1. **Update field-level security in Salesforce.** Ask a Salesforce admin to go to `Setup` → `Profiles` (or `Permission Sets`) → find the profile or permission set assigned to the connected Salesforce user → `Object Settings` → select the relevant object (for example, `Lead`) → `Field Permissions`. Enable **Read** and **Edit** access for each field that should appear in the Map fields panel.
2. **Refresh the field list in Clay.** After the permission change is saved, open the Update Record or Create Record column in your Clay table, scroll to the **Map fields** section, and click **Refresh**. This re-fetches the object's field definitions from Salesforce and adds the newly accessible fields to the picker. The same refresh is also needed when fields were recently created in your Salesforce org — Clay works from a cached copy of field definitions and does not pick up new fields automatically.

**To confirm which Salesforce user your connection is authenticated as**, go to `Settings` → `Connections` → `Salesforce`, click `…` next to your connection, and select `Test Connection`. Clay displays that user's email address — confirm the user has the correct FLS permissions for the fields you need.

## Why does Clay show my Salesforce checkbox field as a text field, and how do I update it?

In the **Map fields** section of the Salesforce **Create record**, **Update record**, and **Create or update object** (upsert) actions, Salesforce checkbox fields are shown with a text ("T") icon instead of a checkbox. This is how Clay displays Salesforce checkbox fields — it doesn't mean your field is set up incorrectly in Salesforce.

What matters is the value you send to the Salesforce checkbox field:

-   **Typing `TRUE` (or `true`) directly into the Map fields box doesn't work.** Anything typed directly into a Map fields box is sent to Salesforce as text, and Salesforce rejects text for a checkbox field, so the row errors.
-   **Mapping a column that holds a true/false value works.** Clay sends a true/false value from a column (for example, a formula column) to Salesforce as a checkbox value, which Salesforce accepts.

**To update a Salesforce checkbox field from Clay:**

1.  Add a formula column to your table that returns true or false. For example, if a text column called `Not_At_Company__c` holds the text `TRUE`, use the formula `{{Not_At_Company__c}} === "TRUE"`. The formula returns `true` for rows where the column says `TRUE` and `false` for every other row.
2.  Open your **Update record** (or **Create record**) column, clear any text typed into the checkbox field's box in **Map fields**, type `/`, and select the new formula column.
3.  Save, run a single row as a test, and confirm the checkbox is checked on that record in Salesforce.

**Converting a text column to a Checkbox column:** if you change a text column's type to **Checkbox** instead of using a formula, Clay only recognizes the exact text `true` or `True` as checked and `false` or `False` as unchecked. Other values, such as `TRUE` in all caps, `yes`, or `1`, can't be converted. If your column holds values like `TRUE`, use the formula column approach above.

## How do I access address fields (street, city, state) from a Salesforce Lookup Record?

When a **Lookup Record** action returns a Salesforce Account or Contact, the result includes Salesforce's compound address fields as nested objects in Clay's cell details panel. These appear as **Billing Address** and **Shipping Address**, each containing individual sub-fields: Street, City, State, Postal Code, Country, State Code, Country Code, Latitude, Longitude, and Geocode Accuracy.

**To find and use these sub-fields:**

1.  Click into any cell in your Lookup Record column to open the cell details panel on the right.
2.  Type `address` in the search bar at the top of the panel. **Billing Address** and **Shipping Address** appear as expandable objects.
3.  To pull a specific sub-field into its own column, add a **formula column** to the right of the Lookup Record column. In the formula input, type `/` to open the column picker, select your Lookup Record column, then drill down to the sub-field you need — for example, `Billing Address > Street`.
4.  To combine sub-fields into a single address string, use a formula column and describe the logic in plain language — for example: *return the billing street, city, state, and postal code joined with commas; fall back to the shipping address fields when billing is empty*.

**If Salesforce has no address for a row:**
Add a Claygent column and prompt it to find the company's street address from the company domain or name. Use a [conditional run](conditional-runs.md) to run Claygent only on rows where the Lookup Record returned an empty billing and shipping street.

**Note:** Clay's native location data — from **Find Companies** or location enrichment fields — returns city, state, and country only. It does not include a street address. For street-level data, the Salesforce Lookup Record address sub-fields are the primary source when your records are already in Salesforce.

## Why does the Lookup Record action return a maximum of 5 results?

The standard **Lookup Record** action returns a maximum of 5 records per run. This is by design — it is optimized for finding a single matching record and returns up to 5 results when multiple matches exist. The 5 records are returned in no guaranteed order (Salesforce's default retrieval order, not sorted by date or any other field), so you may not see the most recent records even when the related object has more than 5.

If you need to retrieve all related records — or control how many are returned and in what order — use the **Lookup Records via SOQL** action instead. With SOQL you set the record count via your own `LIMIT` clause and can sort results with `ORDER BY`.

**All contacts linked to an account:**

```sql
SELECT Id, FirstName, LastName, Email, Title
FROM Contact
WHERE AccountId = '/Account ID'
```

**Most recent opportunities for an account (newest close date first):**

```sql
SELECT Id, Name, StageName, Amount, CloseDate
FROM Opportunity
WHERE AccountId = '/Account ID'
ORDER BY CloseDate DESC
LIMIT 200
```

Replace `/Account ID` with the relevant column from your Clay table using the `/` picker in the query editor. The `ORDER BY CloseDate DESC` clause in the Opportunity query returns the most recently closed opportunities first; adjust `LIMIT` to set how many you want back. You can use an AI assistant to help write the query — for example: "write a SOQL query to return the 10 most recent opportunities for a given Salesforce account ID, sorted by close date descending." For SOQL syntax reference, see [Salesforce SOQL](salesforce-soql.md).

## How do I update all Salesforce records returned when a lookup finds multiple matches?

The **Update Record** action updates only one Salesforce record per row — it accepts a single Record ID and cannot iterate through a list of IDs returned by a Lookup Record column. To update every record the lookup found, you need to expand that list into individual rows first using **Send Table Data**, then run **Update Record** in the new table.

**Step-by-step:**

1. **Keep your Lookup Record column** in the source table. It returns a list of matching records (for example, multiple accounts that share the same domain).
2. **Add a Send Table Data column** in the same table. In the column setup:
   - Set the method to **Send row for each item in a list**.
   - Select your Lookup Record column as the list source, then click the `records` → arrow to target the list of matched records.
   - Map the Salesforce Record ID and any enrichment fields you want to carry over (such as domain, funding, revenue, or location).
   - Set the destination to a new empty table. Test with an empty table first to verify the row expansion before updating Salesforce.
3. **In the new table, add an Update Record column:**
   - Set **Record ID** to the Salesforce Account ID column sent from the source table.
   - In **Map fields**, map the fields you want to update (such as funding, revenue, or location).

Each matched record now has its own row in the new table, and the Update Record column updates each Salesforce record individually.

**Note:** The standard Lookup Record action returns up to 5 matching records. If you expect more than 5 matches, use **Lookup Records via SOQL** with a custom query instead — see [Why does the Lookup Record action return a maximum of 5 results?](#why-does-the-lookup-record-action-return-a-maximum-of-5-results) for details.

## Why does the Lookup Record action return "Error: Bad Request"?

The standard **Lookup record** action uses `FIELDS(ALL)` to fetch every field from the matched Salesforce record. If the object's schema contains more than 15 fields that reference related objects — such as owner, parent account, engagement manager, or other relationship fields — Salesforce rejects the query with a 400 error, which appears in Clay as **"Error: Bad Request"**.

This is a Salesforce constraint: a single SOQL query can reference at most 15 cross-object fields. The error occurs regardless of which field you are searching on, and before any matching logic runs.

**Fix:** Switch to the **Lookup records via SOQL** action and explicitly select only the fields you need:

```sql
SELECT Id, Name, Website
FROM Account
WHERE Name LIKE '%/Company Name%'
LIMIT 5
```

By requesting only the fields you actually use, the query stays under the 15-reference limit and the error goes away. For tips on writing SOQL queries in Clay, see the [Lookup records via SOQL](salesforce-integration-overview.md) section of the Salesforce integration overview.

**If you selected "Activity History" as the Salesforce Object:** This error has a different cause. Activity History is not a directly queryable object in Salesforce — it is a read-only rollup of Tasks and Events, accessible only as a child relationship on a parent record. Salesforce rejects any query that uses `ActivityHistory` directly in a SOQL `FROM` clause, which is what the Lookup Record action does. No field selection or configuration change will fix this. Query **Task** and **Event** directly using the **Lookup records via SOQL** action instead. See [How do I look up activity records (Tasks or Events) for a Salesforce contact?](#how-do-i-look-up-activity-records-tasks-or-events-for-a-salesforce-contact) for step-by-step SOQL examples.

## Why is my Lookup Records via SOQL action returning "Invalid SOQL Query" for some rows?

If only certain rows fail with **"Invalid SOQL Query. Please check your query syntax and try again."** while others succeed, the most likely cause is **special characters in the input value** for those rows. Two characters that commonly appear in company names and break SOQL string literals are:

-   **Apostrophes (`'`)** — a company name like `Peterson's Nuts` contains an apostrophe that Salesforce interprets as the end of the string literal, making the rest of the query invalid.
-   **Pipe characters (`|`)** — these can cause Clay's query substitution to produce a malformed SOQL string.

**Fix:** Add a formula column that cleans the input value before passing it to the SOQL query, then use that cleaned column in your query instead of the raw column. For example:

```javascript
#{{Company Name}}.replace(/'/g, "\\'").replace(/\|/g, "")
```

Only rows with those characters in the matched column will fail — rows with clean values run normally.

## How do I look up activity records (Tasks or Events) for a Salesforce contact?

If you select **Activity History** as the Salesforce Object in a standard **Lookup Record** column, the action returns **"Error: Bad Request"** on every row. Activity History is not a directly queryable object in Salesforce — it is a read-only rollup of Tasks and Events that Salesforce exposes only as a child relationship on Contact, Lead, Account, and other records. No field selection or configuration change in the Lookup Record action will fix this.

To look up activity records, query the **Task** or **Event** object directly using the **Lookup records via SOQL** action and filter on the `WhoId` field, which links each Task or Event to its associated contact or lead.

**For Tasks (calls, to-dos, logged emails):**

```sql
SELECT Id, Subject, ActivityDate, Status, Description
FROM Task
WHERE WhoId = '/Salesforce Contact ID'
```

**For Events (meetings, appointments):**

```sql
SELECT Id, Subject, ActivityDate, StartDateTime, EndDateTime, Description
FROM Event
WHERE WhoId = '/Salesforce Contact ID'
```

Replace `/Salesforce Contact ID` with the contact's or lead's Salesforce ID column from your Clay table, inserted using the `/` picker in the query editor. `WhoId` accepts both contact IDs (starting with `003`) and lead IDs (starting with `00Q`) — do not use the **Related To ID** field, which links to accounts and opportunities, not to contacts or leads.

**Tips:**

-   **Select only the fields you need.** Fetching fewer fields keeps queries fast and avoids hitting Salesforce's response-size limits.
-   **Add a `LIMIT` clause** to control how many activity records are returned per contact row (for example, `LIMIT 10`).
-   **Sort by most recent first** using `ORDER BY ActivityDate DESC` so the newest activities appear at the top of the result.
-   **Run two separate SOQL columns** if you need both Tasks and Events — one column querying `Task` and one querying `Event` — then use a formula column to combine or compare the results.

For SOQL syntax reference, see Salesforce's [SOQL documentation](https://developer.salesforce.com/docs/atlas.en-us.soql_sosl.meta/soql_sosl/sforce_api_calls_soql.htm) or the [Lookup records via SOQL](salesforce-integration-overview.md) section of the Salesforce integration overview.

## Why does a Salesforce Lookup return "no records found" when searching by phone number?

If the column holding phone numbers is set to **Number** type, Clay alters the value before passing it to Salesforce. A phone number in plain E.164 format — for example, `+12345678900` — stored in a Number column loses its leading `+`, becoming `12345678900`. If Salesforce stores the number as `+12345678900`, the lookup finds no match. Phone numbers that contain spaces or dashes (for example, `+1 234-567-8900`) produce a coercion error in the cell rather than a silently altered value.

**To fix:** Click the phone number column header, hover over the current data type, and switch it to **Text**. Text columns preserve the exact phone number string — including the leading `+` and any separators — so the value Clay sends to Salesforce matches what Salesforce has stored.

## Why does Lookup Record return "no records found" when searching by LinkedIn URL or website domain, even though the record exists in Salesforce?

URL format differences between the value in your Clay table and the value stored in Salesforce — such as a `www.` prefix, a trailing slash, or `http://` versus `https://` — are enough for the lookup to return "No records found," even when the URLs point to the same page.

**Why this happens:** When **Exact match?** is turned off (the default), Clay queries Salesforce using `field LIKE '%value%'`. This means the Clay search value must be a **substring** of the Salesforce field value — not the other way around. A `www.` prefix makes the Clay value longer than the Salesforce stored value, so it cannot be contained within it:

- Clay has `https://www.linkedin.com/company/acme`, Salesforce has `https://linkedin.com/company/acme` → **no match** (Clay value is longer and is not a substring of the Salesforce value)
- Clay has `https://linkedin.com/company/acme`, Salesforce has `https://www.linkedin.com/company/acme` → **match** (Clay value is shorter and is contained within the Salesforce value)

The same asymmetry applies to trailing slashes (`linkedin.com/company/acme/` vs `linkedin.com/company/acme`) and protocol differences (`http://` vs `https://`).

**To fix:** Add a formula column that normalizes the URL to a consistent format, then use that cleaned column as the search input instead of the raw URL column. To strip a `www.` prefix and remove a trailing slash:

```javascript
#{{LinkedIn URL}}?.replace(/^(https?:\/\/)www\./, "$1")?.replace(/\/$/, "")
```

This converts `https://www.linkedin.com/company/acme/` to `https://linkedin.com/company/acme` regardless of what prefix or trailing slash was present, so the value Clay sends matches what Salesforce has stored.

If your Salesforce org stores LinkedIn URLs or website domains in inconsistent formats across records, use the **Lookup records via SOQL** action with a `LIKE` query that wraps the core URL path in `%` wildcards — this matches any prefix or suffix. See the [Lookup records via SOQL](salesforce-integration-overview.md) section of the Salesforce integration overview for details.

## Why does my Salesforce Lookup return "no records found" for a record that was just created?

When Clay runs a lookup column as soon as a new row arrives, the Salesforce record may not yet be visible via the API. Salesforce automations — such as LeanData routing rules or other workflow triggers that convert a Lead into an Account and Contact upon creation — can introduce a delay of seconds to several minutes before the newly created record appears in Salesforce search results.

**To fix:** Open the lookup column, scroll to **Run settings**, switch **Delay run** from **Run immediately** to **Run after delay**, and enter a delay in seconds — for example, `60` seconds if your Salesforce automations typically complete within a minute (up to 600 seconds / 10 minutes). This defers the lookup until after Salesforce has finished creating the record. Setting a delay does not consume an extra credit — the lookup is charged normally when it actually runs.

Because the propagation delay from your Salesforce automations may not be fixed, some rows may still come back empty even with a delay. To re-run those stragglers: right-click the lookup column header → **Run column** → **Run N empty or out-of-date rows**. This re-runs only the rows that returned empty or errored results without re-checking rows that already matched.

**Avoid using a row-age run condition for this pattern.** A conditional formula that checks how long ago a row arrived will cause cells to show **"Run condition not met"** if the condition is not satisfied at run time — those cells do not retry automatically. Use Delay run instead; it defers the run without requiring condition re-evaluation.

## Why doesn't my Salesforce report show up in the List View dropdown?

Salesforce reports and Salesforce list views are separate things in Clay, and each one has its own import source. The **List View** dropdown only lists Salesforce list views for the Salesforce object you selected — Salesforce reports never appear there. If you're looking for a report in the **List View** dropdown, you'll only see list views (such as "My Accounts" or "All Accounts"), which can include old list views you created long ago.

This applies to both places that use a **List View** dropdown:

-   The **Import from CRM** flow (the "Start with CRM data" screen), which asks for **Salesforce Object** and **List View** only. The Import from CRM flow does not offer Salesforce reports.
-   The **Import records from a Salesforce list** source.

**To import a Salesforce report into Clay:**

1.  In a workbook, click `+ Add` (or create a new table) and search for `Salesforce report`.
2.  Select **Import records from a Salesforce report**.
3.  Select your Salesforce account.
4.  Choose your report from the **Report to Run** dropdown.
5.  Optionally, pick **Uniqueness Fields** to prevent duplicate rows when the report re-syncs, then click `Submit`.

**If your report is missing from the Report to Run dropdown:**

-   **Report format:** The Report to Run dropdown only shows **Tabular** and **Matrix** reports. Summary and Joined reports are hidden. See [Why is my Salesforce report data not populating in Clay?](#why-is-my-salesforce-report-data-not-populating-in-clay) for how to change the format.
-   **Connected user's access:** The dropdown lists the reports that the Salesforce user behind your selected Salesforce account can see. If you created the report under your own Salesforce login but Clay is connected as a different user (for example, an API or integration user), save the report in a folder that user can access, or select a Salesforce account connected as a user who can see the report.
-   **Large orgs:** The Report to Run dropdown shows up to 2,000 reports, sorted by most recently run, then most recently modified. If your org has more than 2,000 reports, run your report in Salesforce so it moves to the top of the list, then reopen the dropdown in Clay.

The same connected-user rule applies to the **List View** dropdown: it lists the list views the connected Salesforce user can see for the selected object.

## Why is my Salesforce report data not populating in Clay?

The most likely cause is the report's format. Clay's **Import records from a Salesforce report** source only supports **Tabular** and **Matrix** report formats. Reports in **Summary** or **Joined** format are not supported and will return an error when Clay tries to run them.

Clay's report picker automatically filters to show only Tabular and Matrix reports, so if a report is missing from the picker, it is likely in an unsupported format.

**To fix:** In Salesforce, open the report, click **Edit**, then change the report format to **Tabular** (a flat list without row groupings) or **Matrix** (rows and columns both grouped). Save the report, then re-run your Clay source.

For an overview of Salesforce report formats, see Salesforce's [Report Formats documentation](https://trailhead.salesforce.com/content/learn/modules/lex_implementation_reports_dashboards/lex_implementation_reports_dashboards_report_formats).

## Why does Clay show "The connected Salesforce user's profile doesn't have access to the Report object via the API"?

This error appears in the **Import records from a Salesforce report** source when Salesforce determines that the connected user's profile does not have API access to the Report object. Clay calls Salesforce's Analytics API to fetch and run the report — if Salesforce rejects the request with a Report access error, Clay surfaces: *"The connected Salesforce user's profile doesn't have access to the Report object via the API. Ask your Salesforce admin to enable API access to Reports on this profile."*

**To resolve this**, ask your Salesforce admin to enable Report API access for the integration user:

1.  In Salesforce, go to `Setup` → `Profiles` (or `Permission Sets`) and open the profile or permission set assigned to the connected user.
2.  Under **System Permissions**, enable **Run Reports** and **View Reports in Public Folders**.
3.  Make sure the specific report's folder is shared with the integration user — reports stored in private folders are inaccessible to other users via the API.
4.  Back in Clay, open the **Import records from a Salesforce report** source and click **Refresh fields** to re-fetch the available report list.

**If you are using a Salesforce Integration User license:** a standard permission set will not apply system permissions to this license type. You need a permission set whose **License** is set to **Salesforce API Integration** in order for the Report permissions to take effect. See [Why is a Salesforce object not appearing in Clay?](#why-is-a-salesforce-object-such-as-account-not-appearing-in-clay) for the full setup steps.

## Why did my Salesforce report import only bring in 2,000 rows when my report has more?

This is expected behavior. The Salesforce Analytics API caps the number of records returned when running a report at **2,000 rows**. Clay's **Import records from a Salesforce report** source fetches a single page of results from this API — if your report contains more than 2,000 records, only the first 2,000 are imported into Clay. This is a Salesforce API restriction, not a Clay bug.

**To import more than 2,000 records from Salesforce, use one of these alternatives:**

- **Salesforce List source (recommended):** Create a Salesforce list view that matches your report criteria and use Clay's **Import records from a Salesforce list** source instead. SOQL-compatible list views support up to 50,000 records per import — list views that are not SOQL-compatible are still capped at 2,000 rows. See the [Salesforce integration overview](salesforce-integration-overview.md) for setup steps.
- **Salesforce SOQL source:** Write a custom SOQL query that pulls the exact records you need. The SOQL source also supports up to 50,000 records per import and gives you full control over filtering and field selection. See [Salesforce SOQL](salesforce-soql.md) for details.

## Why does my Salesforce report import fail with "The action function output exceeded the size limit" even when the report has fewer than 2,000 rows?

The error "The action function output exceeded the size limit" is a data size error, not a row count error. Clay's **Import records from a Salesforce report** source fetches all report results in a single pull. If the total payload from that pull exceeds approximately 5 MB, the run fails — regardless of whether the report is under the Salesforce 2,000-row API cap.

How large the payload is depends on how many rows the report returns **and** how wide each row is. Reports that include long text fields — such as Account Description, Qualification Summary, or large URL fields — generate a much larger payload per row than reports with only short fields. A report with 1,500–1,800 rows containing several long text fields can exceed the 5 MB limit, while the same report at fewer rows or with narrower columns succeeds.

**The 2,000-row Salesforce API cap and the 5 MB size limit are separate.** You can hit the size limit well before reaching 2,000 rows if your report includes wide or text-heavy columns.

**To fix this:**

1. **Remove unused long text columns from the Salesforce report.** In Salesforce, edit the report and remove any columns you do not actually use in Clay — especially long text fields like Account Description and Qualification Summary. This is the quickest fix and gives you significant headroom on the same report.

2. **Switch to a Salesforce List or SOQL source.** The **Import records from a Salesforce list** (using a Salesforce list view) and **Import records from a Salesforce SOQL query** sources pull records in batches instead of all at once. They are not subject to the single-pull size limit and can handle up to 50,000 records. You can keep the same daily schedule after switching. See the [Salesforce integration overview](salesforce-integration-overview.md) for setup steps, or [Salesforce SOQL](salesforce-soql.md) for query-based imports.

Even after switching sources, removing long text columns you do not use in Clay keeps each batch smaller and reduces the chance of hitting any per-row size limits.

## Why did my scheduled "Import records from a Salesforce list" stop running?

The most common cause is that the source reached the 50,000 total records processed limit. Each "Import records from a Salesforce list" source tracks the cumulative number of records it has ever pulled over its entire lifetime — not the number of rows currently visible in the table. Once that running total reaches 50,000, scheduled refreshes stop importing new records, even if the table appears to have space.

**Why auto-delete does not prevent this.** If auto-delete is enabled and you see the banner "Auto-delete is on with a source that isn't compatible," the source's processed-record counter is still accumulating even as deleted rows are cleared from the table. Deleting rows from the table — whether by auto-delete or manually — does not reset the source's processed count. The table may show far fewer than 50,000 visible rows while the source has already reached the 50,000 lifetime limit.

**Options to continue importing records:**

- **Audiences with Workflows (for ongoing processing).** Import your Salesforce records into a Clay Audience and connect a [workflow](https://university.clay.com/docs/workflows) to the segment. Audiences are not subject to the 50,000-record source limit. For details, see [Audiences](audiences.md).
- **Webhook source.** If you can configure Salesforce to push record changes to Clay via a webhook — for example, using a Salesforce Flow that triggers a callout when a record is saved — webhook sources do not accumulate toward the 50,000-record limit when auto-delete is enabled. This works well for event-driven workflows where Salesforce fires updates as they happen.
- **Create a new source.** Deleting the existing source and adding a new "Import records from a Salesforce list" source on the same table resets the processed-record counter to zero, giving you a fresh 50,000 records. This is a short-term workaround — the new source will eventually reach the limit again as it processes records.

For a full explanation of which source types are compatible with auto-delete's continuous passthrough mode, see [Auto-delete in tables](auto-delete.md).

## Why does importing Salesforce records into Clay only show a limited number of fields?

This is expected behavior. When you use the **Import records from a Salesforce list** source, Clay imports exactly the fields that are configured as columns in your selected Salesforce list view — not all fields on the Salesforce object. A default list view in Salesforce (such as "All Contacts" or "All Accounts") typically includes only a small set of system fields — for example, Name, Owner, Created Date, and the record ID — so only those fields appear in your Clay table after the import.

**The fastest way to get all fields: add a Lookup Record enrichment**

The Salesforce **Lookup Record** action, when given the Salesforce Object ID of a record, returns the full record — all fields the connected Salesforce user has Read access to — regardless of what columns were in the list view. Because the record ID is always included in a list view import, you can use it as the lookup key without any additional setup:

1. In your Clay table, click **Add enrichment** and search for **Salesforce Lookup record**.
2. Set **Salesforce Object** to match the object type you imported (for example, **Contact** or **Account**).
3. Under **Object Field(s)**, select **Salesforce Object ID**.
4. Under **Salesforce Object ID to search for**, select the `Id` column from your Clay table.
5. Save and run the column. Click into any cell in the Lookup Record column to see and extract individual fields.

Make sure the Lookup Record column uses the **same Salesforce connection** as your import source. If they point to different accounts, the lookup returns "No records found" even when the record exists in Salesforce.

**If the Lookup Record column also shows only a limited number of fields**

The connected Salesforce user may not have Read access to those fields. Salesforce field-level security (FLS) controls which fields the integration user can read — fields without Read permission are not returned by the lookup regardless of whether they exist in Salesforce. See [Why are some Salesforce fields missing from the Object Field(s) selector in the Lookup Record action?](#why-are-some-salesforce-fields-missing-from-the-object-fields-selector-in-the-lookup-record-action) for instructions on granting the necessary permissions.

**For future imports: add the missing fields to your Salesforce list view**

Include the fields you need in the Salesforce list view before setting up the source. For fields stored on a related object (such as Account Name on a Contact record), create a formula field on the Contact object that copies the related value, then add that formula field to the list view. See [Fields not in your Salesforce list view](salesforce-integration-overview.md#source-import-records-from-a-salesforce-list) in the Salesforce integration overview for details.

## How do I route form submissions from a webhook table to Salesforce?

Send form submissions as JSON to a [Monitor webhook](webhook-integration-guide.md#creating-a-table-with-webhook). In the table, map the fields you need, add enrichment columns, then add a Salesforce **Create Record**, **Update Record**, or **Create or Update Record** action. Reference the enrichment results in the Salesforce action so it waits for the data it needs. Enable Auto-run for the table and the relevant columns.

The time from form submission to Salesforce write depends on the enrichment steps. If the write fails, open the Salesforce cell’s error details and check the connected user’s permissions, the object’s required fields, and Salesforce duplicate rules. To monitor recurring column errors, see [Table alerts](table-alerts.md).

## Will Clay create duplicate records in Salesforce?

Clay does not create duplicate records by default. However, you can allow duplicates by enabling the "Duplicate Rule Override" in the Create Record enrichment.

To avoid creating duplicates from your Clay table, first look up an object to check if it exists, then create it only if it doesn't. Here's how to set that up:

1.  Add a **Lookup record** (or **Lookup records via SOQL**) column to find the existing record in Salesforce using a unique identifier such as email address or record ID.
2.  Add a **Create record** column for the object you want to create.
3.  In the **Create record** column settings, open **Run settings** and add a conditional run. Set the condition to check that the ID field returned by your lookup column is empty. Clay will only run Create record on rows where no existing match was found — rows that don't meet the condition are skipped and consume no credits.

For full details on writing run conditions, see [Conditional runs](https://university.clay.com/docs/conditional-runs).

[Learn more about Salesforce's duplicate rules here.](https://help.salesforce.com/s/articleView?id=sales.duplicate_rules_map_of_reference.htm&type=5)

## Why am I seeing a `DUPLICATES_DETECTED` error when creating records in Salesforce?

This error means Salesforce has an active duplicate rule that detected an existing record matching the one Clay tried to create. The rule fired during the Create Record action and returned an error rather than letting the save proceed.

There are three ways to handle this:

**Option 1: Enable Duplicate Rule Override in Clay**

If your Salesforce duplicate rule is configured to "allow save" (it warns about duplicates rather than hard-blocking them), you can tell Clay to proceed with the save anyway. In your **Create Record** column settings, enable the **Duplicate Rule Override** toggle. Clay will then bypass the duplicate warning and create the record even when Salesforce detects a match.

**Option 2: Look up first, then update instead of create**

Rather than creating a record that already exists, look it up and update it instead:

1.  Add a **Lookup record** column before your Create Record column. Search by a unique identifier such as email address.
2.  In your **Create record** column, open **Run settings** and add a conditional run that fires only when the lookup returns no result (the ID field is empty). This means only genuinely new records get created.
3.  Add an **Update record** column with a conditional run that fires only when the lookup returns a result (the ID field is not empty). Set **Record ID** to the ID returned by your lookup column.

This way, new records are created and existing records are updated — without either action running into a duplicate conflict.

**Option 3: Adjust the Salesforce duplicate rule**

On the Salesforce side, modify the duplicate rule to exclude records coming from Clay's integration user. For example, add a condition such as "Current User not equal to \[the Salesforce user Clay authenticates as\]". This prevents the rule from firing when Clay creates records, while still protecting your org from duplicates created by other users.

For details on Clay's Create Record settings, see [Salesforce integration](https://university.clay.com/docs/salesforce-integration-overview). For more on Salesforce duplicate rules, see [Salesforce's documentation](https://help.salesforce.com/s/articleView?id=sales.duplicate_rules_map_of_reference.htm&type=5).

## Why am I seeing a `DUPLICATES_DETECTED` error when updating records in Salesforce?

This error means Salesforce has an active duplicate rule that is blocking the update because the record being modified matches an existing record in your org.

Unlike the **Create Record** action — which has a **Duplicate Rule Override** toggle that can bypass duplicate warnings when the rule is set to allow saves — the **Update Record** action does not have a duplicate bypass option. When a Salesforce duplicate rule fires on an update and is configured to block (rather than warn), Clay surfaces the error and the update does not proceed.

There are three ways to resolve this:

**Option 1: Merge or remove the duplicate in Salesforce**

Look up the conflicting account in Salesforce (the error message typically includes the conflicting record ID) to identify which records are in conflict. Merge or clean up the duplicates in Salesforce to consolidate them into a single surviving record, then re-run the Update Record action.

**Option 2: Exclude Clay's integration user from the duplicate rule**

In Salesforce, modify the duplicate rule to exclude the Salesforce user that Clay authenticates as. For example, add a condition such as "Current User not equal to \[the Salesforce user Clay authenticates as\]". This lets Clay update records without triggering the rule, while still protecting your org from duplicates created by other users.

**Option 3: Loosen the rule so it warns instead of blocks on edits**

Adjust the duplicate rule in Salesforce so that it warns about duplicates rather than hard-blocking updates. When the rule is set to warn (rather than block), updates proceed even when a potential match is detected.

For more on Salesforce duplicate rules, see [Salesforce's documentation](https://help.salesforce.com/s/articleView?id=sales.duplicate_rules_map_of_reference.htm&type=5).

## Why is Clay returning an "entity is deleted" error when updating a Salesforce record that still exists?

This error typically occurs after Salesforce accounts have been merged. When Salesforce merges two accounts, the losing duplicate is soft-deleted — its record ID becomes invalid, and all of its data is folded into the surviving record, which has a different ID. If Clay imported the losing account's ID before the merge, it continues using that old ID when running the Update Record action. Because that ID now points to a deleted record, Salesforce returns an "entity is deleted" error even though the account's data still exists on the surviving record.

**To fix this:**

1.  Add a **Lookup Record** column before your Update Record column. Set the Salesforce object to **Account** (or whichever object you are updating) and search by a field that remains stable across the merge — such as Account Name or domain. Enable **Exact match** to avoid partial matches.
2.  In your **Update Record** column, change the **Record ID** input to reference the `Id` field returned by the Lookup Record column instead of the originally imported ID.
3.  Re-run the Update Record action. Clay will now send requests using the surviving record's current Salesforce ID.

To refresh IDs across multiple affected rows at once, click the Lookup Record column header and select **Run column → Run empty or out-of-date rows** before re-running your Update Record action.
## What does a `duplicateResult` in my Create Record error details mean?

If your Create Record action fails and the error details show a JSON object containing `duplicateResult` — with fields such as `duplicateRule`, `allowSave`, and `errorMessage: "Use one of these records?"` — Salesforce's duplicate rule detected an existing record matching the one Clay tried to create. Clay surfaces this as an error containing the raw Salesforce response.

The `allowSave: true` value inside `duplicateResult` does **not** mean the record was saved. It means the duplicate rule is configured to warn rather than hard-block — Salesforce will allow the save, but only if the API client explicitly requests an override. Because Clay does not send that override by default, the create fails.

To create the record anyway, enable the **Duplicate Rule Override** toggle in your Create Record column settings. Clay will then include the override instruction in the Salesforce API request, bypassing the duplicate warning. For additional options — including updating the existing record instead of creating a new one, or adjusting the Salesforce rule itself — see [Why am I seeing a `DUPLICATES_DETECTED` error when creating records in Salesforce?](#why-am-i-seeing-a-duplicates_detected-error-when-creating-records-in-salesforce) above.

## Why am I seeing a `MALFORMED_ID` error when creating or updating a Salesforce record?

The `MALFORMED_ID` error means Salesforce received a value it cannot interpret as a valid record ID for a reference (lookup) field — such as **OwnerId**, **AccountId**, **ContactId**, or **CampaignId**. Reference fields require the actual Salesforce record ID (an 18-character alphanumeric string, for example `005Pk000008CnYDIA0`), not a display name or label. Passing a person's name — for example, `Matt Bagshaw` — to the **OwnerId** field causes Salesforce to return a `MALFORMED_ID` error, which Clay surfaces as-is.

Clay does not transform field values before sending them to Salesforce — whatever value is in your Clay column is passed directly to the Salesforce API.

**To fix this**, add a **Lookup Record** step before your Create or Update Record action to retrieve the actual Salesforce ID:

1.  **Add a Lookup Record column.** Set the Salesforce object to the type that corresponds to the reference field — for example, **User** for **OwnerId**, **Account** for **AccountId**, or **Contact** for **ContactId**.
2.  **Search by the identifier you have.** Use the person's name, email address, or another field available in your Clay table. Enable **Exact match** to avoid partial-name collisions.
3.  **Map the returned ID into the reference field.** In your **Create Record** or **Update Record** column's **Map fields** section, reference the `Id` field from your Lookup Record result and map it to the reference field (for example, **Owner ID**).

The same fix applies to any reference field that returns a `MALFORMED_ID` error — not just **OwnerId**.

## Why am I seeing an `INVALID_CROSS_REFERENCE_KEY` error when updating a Salesforce record?

This error comes from Salesforce, not Clay. When Clay's **Update Record** action sends an update request to Salesforce, Salesforce returns `INVALID_CROSS_REFERENCE_KEY` if it cannot resolve the record ID in the **Record ID** field to a record the connected user can write to. Clay passes the Salesforce error message through to the cell without modification.

Three things cause this:

1.  **The ID belongs to a different object type.** Salesforce record IDs carry a three-character prefix that identifies the object — `003` for Contact, `00Q` for Lead, `001` for Account. If a row's **Record ID** column contains an ID whose prefix doesn't match the object you're updating — for example, a Lead ID (`00Q...`) supplied to a Contact **Update Record** action — Salesforce rejects the update with `INVALID_CROSS_REFERENCE_KEY`.

2.  **The record was deleted or merged in Salesforce after the ID was pulled into Clay.** If the Salesforce record no longer exists or was merged into another record, the stored ID is stale and Salesforce cannot find it.

3.  **The connected Salesforce integration user lacks write access to that specific record.** Record-level restrictions — such as org-wide sharing defaults, sharing rules, or record ownership settings — can make a record invisible or read-only for the integration user. When the record is inaccessible to the connected user, Salesforce returns `INVALID_CROSS_REFERENCE_KEY` rather than a standard access error.

**To diagnose which cause applies:**

1.  Click into an erroring row in Clay to see the exact ID that was used as the **Record ID**.
2.  Look up that ID directly in Salesforce (navigate to `https://[your-org].salesforce.com/[ID]`):
    -   If Salesforce shows "We couldn't find the record," the record was deleted or merged — the ID is stale (cause 2).
    -   If Salesforce opens the record but it's the wrong object type, an ID prefix mismatch is the cause (cause 1). Check that the column you mapped as **Record ID** only contains IDs for the object type you're updating.
    -   If Salesforce opens the correct record and the record exists, the issue is a permissions restriction on the integration user for that specific record (cause 3).

**Fixes by cause:**

-   **Wrong object type (cause 1):** Verify the column you're using as **Record ID** only contains IDs for the object type your **Update Record** action targets. Use a formula column to check the prefix before the action runs — for example, `LEFT({{Record ID}}, 3) = "003"` to confirm Contact IDs.
-   **Stale ID — deleted or merged record (cause 2):** Add a **Lookup Record** step to find the current record (or confirm it no longer exists) and refresh the ID in your Clay table before updating.
-   **Permissions restriction (cause 3):** Ask your Salesforce admin to confirm the integration user has write access to the affected records through their profile, permission sets, sharing rules, or record ownership settings. See [Creating a restricted Salesforce user](creating-a-restricted-salesforce-user.md) for guidance on setting up integration user permissions.

## Why am I seeing "Make sure you include an upsert key. No value is mapped to the ... field." in the Salesforce Create or update record action?

The Salesforce **Create or update record** (upsert) action returns `Make sure you include an upsert key. No value is mapped to the <field> field.` when the field chosen as the **Upsert Field** has no value mapped in the action's fields. The `<field>` part of the message is whatever was set as the **Upsert Field**.

The **Upsert Field** must be the name of a Salesforce **external ID field** on the object. Clay matches existing records on that field's value. In the **Upsert Field** dropdown, Clay lists only fields marked as external IDs in Salesforce. The standard Salesforce record `Id` is not one of them. If a Salesforce record ID such as `003N200001O12nrIAB` appears in the error, the **Upsert Field** was pointed at a record ID value instead of a field name. For example, the **Upsert Field** may be mapped to a "Salesforce Record ID" column or function input.

**If you already have the Salesforce record ID** (for example, from a **Lookup record** step or a function input), use the **Update record** action instead of **Create or update record**:

1.  Add a Salesforce **Update record** action (or swap your **Create or update record** step for one).
2.  Set **Salesforce Object** to the object you're writing to, for example **Contact**.
3.  Map **Record ID** to the column or input that holds the Salesforce record ID.
4.  In **Map fields**, add every field you want to write and map each one to its Clay column, for example **Email** to your work email column and **MobilePhone** to your mobile number column. Salesforce receives only the fields you map. A field that isn't mapped, such as a mobile number you enriched but never added in **Map fields**, is never sent.
5.  If the step is inside a function, publish the function so the change takes effect.

**Update record** only updates existing records. If Salesforce can't find the record ID, the row fails with an error and no new record is created.

**If you need to create records that don't exist yet**, keep **Create or update record** and set **Upsert Field** to an external ID field on the object. Make sure that same field is mapped to a column with a value on every row. If the object has no external ID fields, Clay shows `No external id fields found for <object>`. In that case, either ask your Salesforce admin to add an external ID field, or use **Lookup record** followed by conditional **Create record** and **Update record** columns, as described in [Why am I seeing a `DUPLICATES_DETECTED` error when creating records in Salesforce?](#why-am-i-seeing-a-duplicates_detected-error-when-creating-records-in-salesforce)

## When creating a Salesforce contact, do I need to map Account Name in addition to Account ID?

No. Mapping the **Account ID** field in the **Map fields** panel is sufficient to associate the new contact with an account. The Account Name you see displayed in Salesforce is not a separate field to create — Salesforce derives it from the Account ID relationship and shows it as a label in the record form. Because Account Name is a read-only derived field, it does not appear as an option in Clay's **Map fields** panel and cannot be mapped directly.

To set the correct Account ID, you need the Salesforce Account record's ID — not its name. How you get that ID depends on whether the Account already exists in Salesforce:

-   **Account already exists:** Add a **Lookup Record** column, set the Salesforce object to **Account**, and search by company name, domain, or another identifier. The returned `Id` field is the Account ID to map.
-   **Account does not exist yet:** Add a **Create Record** column, set the Salesforce object to **Account**, and map your company name and any other required Account fields. This step returns a new Account ID you can then pass through to the Contact step.

In both cases, map the returned Account ID to the **Account ID** field in your **Create Record** or **Update Record** column for the Contact — never to a text "Account Name" field. Salesforce displays the account name automatically once the Account ID is linked. For a step-by-step example of the lookup approach, see [Why am I seeing a `MALFORMED_ID` error when creating or updating a Salesforce record?](#why-am-i-seeing-a-malformed_id-error-when-creating-or-updating-a-salesforce-record).

## How do I link new contacts to the correct Salesforce account when prospecting?

When your prospecting function creates new Salesforce contacts, Salesforce requires the contact's `AccountId` — the Salesforce record ID of the account the person belongs to. The account name, company domain, or any other identifier will not satisfy this requirement. How you resolve that ID depends on whether you're prospecting under a single account or across many.

**Scenario 1: Single-account prospecting**

If all new contacts belong to the same account, pass the Salesforce Account ID directly as a fixed input. Map that value to `AccountId` in the **Map fields** section of your **Create Record** step — no per-row lookup is needed.

**Scenario 2: Multi-account prospecting**

When new contacts span multiple accounts — for example, prospecting contacts across companies already in your book of business — add a **Lookup Record** step to resolve each person's account before creating the contact:

1. **Look up the Salesforce Account by company domain.** Add a **Lookup Record** column, set the Salesforce object to **Account**, and search by company website or domain. The action returns all fields from the matched account — including `Id`, `Name`, and `ParentId`.
2. **Map the Account ID.** In the **Create Record** step for the contact, add `AccountId` in **Map fields** and map the `Id` returned by the Account Lookup column. The company name or domain alone will not link the contact — Salesforce requires the actual record ID.
3. **Map the contact's email.** Add `Email` in **Map fields** and map the work email from your enrichment waterfall. Many Salesforce orgs have custom validation rules that require both `AccountId` and `Email` before a contact can be created.
4. **Add a run condition.** Gate the Create Record step so it only fires when both `AccountId` and `Email` are resolved. Open the column's **Run settings** → **Only run if**, and enter a condition such as:

   `/Account Lookup is not empty AND /Work Email is not empty`

   Replace the column names with your actual column names. Rows where either field is missing are skipped — no Salesforce record is attempted and no credits are consumed for those rows.

5. **Route unmatched rows for review.** Rows where the Account Lookup returned no match, or where no email was found after enrichment, should be flagged for manual review rather than retried — retrying won't help if the account isn't in Salesforce or no email exists for that person.

**Parent-child account hierarchies**

If your Salesforce org uses parent-child accounts (for example, subsidiaries reporting to a parent company), set `AccountId` to the **child account** — the account that represents the person's actual employer in your hierarchy. You do not need to map `ParentId` on the contact itself. Salesforce maintains the relationship to the parent automatically through the child account's own `ParentId` field.

## Will enabling Salesforce "Contacts to Multiple Accounts" affect my Clay integration?

No. Enabling Contacts to Multiple Accounts in Salesforce won't break your existing Clay Salesforce workflows. Each Salesforce contact still has one primary account, stored in the contact's `AccountId` field. Clay's Salesforce actions (**Create record**, **Update record**, **Look up record**, and **Look up records with SOQL**) keep reading and writing `AccountId` the same way they did before.

Salesforce keeps a contact's additional account links in a separate object called **Account Contact Relationship** (API name `AccountContactRelation`). Keep these points in mind when you use Clay with Contacts to Multiple Accounts:

-   **Clay imports only the primary account.** Clay's Salesforce table sources and Clay Audiences don't import Account Contact Relationship records. In Clay, each contact is linked only to its primary account (`AccountId`), so any account-based segments, filters, or routing you build in Clay use that primary account.
-   **To add extra account links from Clay**, add a **Create record** column, set the Salesforce object to **Account Contact Relationship**, and map `AccountId` and `ContactId`. The **Create record** object picker lists every object your connected Salesforce user can access.
-   **To pull every account a contact is linked to**, add a **Look up records with SOQL** column and query the Account Contact Relationship object, for example:

    `SELECT AccountId FROM AccountContactRelation WHERE ContactId = '/Contact ID'`

    Replace `/Contact ID` with the column from your Clay table that holds the Salesforce Contact ID, using the `/` picker in the query editor.
-   **Your connected Salesforce user needs access to Account Contact Relationship.** Clay's Salesforce actions run with the permissions of the connected Salesforce user, such as your integration user. If that user's profile or permission set can't read or create Account Contact Relationship records, the object won't appear in Clay or Salesforce will reject the request.

Test the setup in a Salesforce sandbox before you roll it out in production. For more on connecting a sandbox, see [Is there a way I can test Salesforce enrichments?](#is-there-a-way-i-can-test-salesforce-enrichments).

## Why does Clay show "✅ Record created" but the record doesn't appear in Salesforce?

When Clay's Create Record action receives a valid record ID back from Salesforce, it marks the action as successful and displays **"✅ Record created"** with a link to the new record. Clay does not perform a follow-up check to verify the record still exists in Salesforce — so if Salesforce discards or removes the record after the initial creation response, the cell still shows success with the original URL.

If you click the URL from a successfully created cell and see **"We couldn't find the record you're trying to access"** in Salesforce, the record was created but then became inaccessible. The most common causes, in rough order of likelihood:

**1. A Salesforce automation removed the record after creation**

Clay creates the record and receives a valid Salesforce ID back — but a workflow rule, Flow, trigger, or Process Builder on the object fires on record creation and deletes or converts the record right after. Check your Salesforce automations on the object for anything that runs on creation.

**2. Required fields weren't mapped**

Salesforce may allow a record to be created in an incomplete state and then discard it if required relationship fields are missing. For Tasks specifically, the `WhoId` (the associated contact or lead) and `WhatId` (the associated account or opportunity) fields are commonly required. Confirm all required fields — including lookup relationship fields — are mapped in your **Create Record** column's **Map fields** section.

If you have a name but not the Salesforce ID for a relationship field, add a **Lookup Record** column before your Create Record step to retrieve the ID first. For a step-by-step example, see [Why am I seeing a `MALFORMED_ID` error when creating or updating a Salesforce record?](#why-am-i-seeing-a-malformed_id-error-when-creating-or-updating-a-salesforce-record).

**3. A field type mismatch**

If a mapped value doesn't match the expected Salesforce field type — for example, text sent where a boolean or lookup ID is expected — the record can fail validation after creation. Review your **Map fields** configuration for type alignment. For checkbox fields, see [Why does Clay show my Salesforce checkbox field as a text field, and how do I update it?](#why-does-clay-show-my-salesforce-checkbox-field-as-a-text-field-and-how-do-i-update-it)

**4. Duplicate rules on the object**

If your Salesforce org has duplicate rules configured on the object (or related objects), those rules may be blocking or discarding the record post-creation.

**5. Integration user has write but not read access**

If the Salesforce user connected to Clay has write access but not read access to the object, the record is created successfully but appears "not found" when accessed. Confirm the integration user has full read/write access to the object in Salesforce Setup.

**To narrow it down:**

-   Search your **Salesforce Recycle Bin** — if the record was auto-deleted by an automation, it may still be recoverable there.
-   In Salesforce Setup, review active **Flows** and **triggers** on the object to see if any run on record creation.

## How do I prevent Clay from updating a Salesforce field when a specific condition is met on that record?

Add a **conditional run** to your Update Record column to skip records that match a given condition — for example, to leave accounts whose Account Status is "Active" untouched.

**Step 1: Make sure the field you want to check is in your Clay table**

A run condition on an Update Record column evaluates values already present in your Clay table — it cannot read Salesforce field values directly at run time. If the field you want to gate on (such as Account Status) is not already a column in your table, add a **Lookup record** column to pull it in:

1.  In the Lookup record column settings, select the Salesforce object (for example, Account) and match on **Salesforce Object ID** using your record ID column.
2.  Run the column, open a result cell, and add the field you want to check as a column.

If your table already imports the field from a Salesforce list source, skip this step — the value is already in your table.

**Step 2: Add a run condition to your Update Record column**

1.  Open your **Update Record** column settings and click **Run settings → Only run if**.
2.  Set a condition that excludes the records you don't want updated — for example, to skip accounts whose Account Status is "Active":

    `/Account Status is not "Active"`

    *(Replace "Account Status" with the name of your column, and "Active" with the exact picklist value used in your Salesforce org.)*

3.  Click **Generate formula**, verify the preview shows the correct rows as "Will run" vs. "Run condition not met," then save.

Rows where Account Status equals "Active" show **"Run condition not met"** in the Update Record cell — Clay skips those rows, the Salesforce fields are left unchanged, and no credits are consumed for those rows.

**Alternatively, omit specific fields from the field mapping**

If you only want to protect a specific Salesforce field rather than skip the entire update, don't include that field in the **Map fields** section of your Update Record column. Fields not added to Map fields are left unchanged in Salesforce, regardless of the value in your Clay table.

**What the "Ignore blank values" toggle does — and doesn't do**

The **Ignore blank values** toggle on Update Record addresses a narrower scenario: when enabled (the default for new Update Record columns), blank Clay cells are omitted from the update payload, so they don't clear existing Salesforce field values. It does not prevent a populated Clay value from overwriting a populated Salesforce field. For that, use a conditional run as described above.

**Applying this consistently across multiple tables**

Clay doesn't have a workspace-wide setting to automatically apply a run condition to all Update Record columns — each column must be configured individually. The most practical approach for teams: configure your Update Record column with the condition in place, then use that table as the starting point when creating new projects — the column configuration, including the run condition, carries over when you duplicate the table.

For guaranteed enforcement at the CRM level — so that the rule applies regardless of how individual Clay tables are configured — create a Salesforce user dedicated to Clay with field-level security that restricts editing the relevant fields on the records you want to protect. See [Creating a restricted Salesforce user](creating-a-restricted-salesforce-user.md) for setup instructions.

## How do I prevent Salesforce records from being created or updated when there is no valid email?

Use conditional runs on your **Create Record** and **Update Record** action columns to gate them on a passing email validation result. Rows where email validation fails are skipped automatically and do not consume credits.

Here's how to set it up:

1.  Ensure your table has an email validation enrichment column (for example, Clay's built-in **Validate Email** enrichment or a third-party email validator). This column produces a status or result value for each row.
2.  On your **Create Record** column, open **Run settings** and add a conditional run. Set the condition to only run when the email validation column indicates a valid email — for example, `/Email Validation Status is "valid"` or `/Validate Email is not empty`, depending on what your validation enrichment outputs.
3.  Repeat the same conditional run configuration on any **Update Record** columns that should also be skipped when email validation fails.

Rows where the condition is not met show **"Run condition not met"** in the column cell — no Salesforce record is created or updated, and no credits are consumed for those rows.

For full details on writing run conditions, see [Conditional runs](https://university.clay.com/docs/conditional-runs).

## Does Salesforce enforce its required fields when Clay creates a record?

Yes. Clay does not validate required fields before sending data to Salesforce — all fields in the **Map fields** panel are optional from Clay's perspective. Salesforce enforces required fields at the API level: if a required field is missing from your mapping, Salesforce rejects the record creation and Clay displays the error from Salesforce (for example, `REQUIRED_FIELD_MISSING: Last Name`).

To avoid this, map all required fields for your Salesforce object in the **Map fields** section of your **Create Record** column. Which fields Salesforce marks as required depends on your org's configuration — check the object's field settings in Salesforce Setup, or look for the asterisk (\*) next to field labels in Salesforce's record creation form. Common required fields for the Contact object include **Last Name** and, depending on your org, **Account ID** (required when contacts must be associated with an account).

To skip rows where a required field is blank — rather than letting Salesforce reject them — add a run condition to your **Create Record** column. See [How do I prevent contacts from being pushed to Salesforce when required fields are blank?](#how-do-i-prevent-contacts-from-being-pushed-to-salesforce-when-required-fields-like-account-name-or-title-are-blank) for instructions.

## How do I prevent contacts from being pushed to Salesforce when required fields like Account Name or Title are blank?

Gate your Salesforce write so only complete records reach Salesforce. There are two approaches:

**Option 1: Add an "Only run if" condition on the Salesforce action column (all plans)**

Add a run condition to your **Create Record** or **Update Record** action column so it fires only when all required fields are populated.

1.  Open the column settings for your Salesforce **Create Record** or **Update Record** column.
2.  Click **Run settings** → **Only run if**.
3.  In the formula field, enter a condition that checks all required fields. For example, to require both Account Name and Title:

    `/Account Name is not empty AND /Title is not empty`

4.  Click **Generate formula**, verify the preview, then save.

Rows where any required field is blank are skipped and shown as **"Run condition not met"** — no Salesforce record is created or updated, and no credits are consumed for those rows. Repeat this configuration on every Salesforce action column that should respect the same requirement.

For full details on writing run conditions, including combining multiple conditions with AND and OR, see [Conditional runs](https://university.clay.com/docs/conditional-runs).

**Option 2: Filter your Audiences segment before syncing (Growth and Enterprise plans)**

If you're using [Clay Audiences](audiences.md), create a segment filtered to only complete records and sync that segment to Salesforce — records missing required fields are excluded from the sync entirely.

1.  In Audiences, open or create a segment under **People** or **Companies**.
2.  Add a filter for each required field — for example, **Account Name → is not empty** — then add a second filter for **Title → is not empty**. Multiple top-level filters are joined with AND, so only records where all required fields are populated will match.
3.  Sync this filtered segment to Salesforce. Records that don't match the filters stay in Audiences but are never written to Salesforce.

This gives you a single place to manage field-completeness rules across your workspace, rather than maintaining run conditions in each table. Note that syncing an Audiences segment to Salesforce requires a **Growth or Enterprise** plan.

## How do I update a Salesforce field only if it's blank, without a separate Update record column for every field?

You can make the Salesforce **Update record** action write to a field only when that field is empty in Salesforce — and you can do it for many fields (for example, 10 mapped fields) with one **Update record** column instead of one column per field.

**Why a run condition alone isn't enough:** An **Only run if** run condition applies to the whole **Update record** column. There is no per-field run condition: when the condition is met, every field mapped in that column is updated, and when it isn't, none are. That's why it can look like you need a separate **Update record** column, each with its own run condition, for every field you write back.

**To fill only the blank Salesforce fields with one lookup, one formula, and one Update record column:**

1.  **Get the current Salesforce values into your table.** If your rows came from a Salesforce import source, those fields are already columns. Otherwise, add a single **Lookup record** column for the object. One Lookup record column returns the whole Salesforce record, so you don't need a separate lookup for each field.
2.  **Add a formula column that returns the new value only when the Salesforce field is empty.** For one field, describe it like this: *if /Salesforce Industry is empty, return /Enriched Industry, otherwise return blank*. To cover several fields with one formula, have the formula check each Salesforce field and return all the new values together as one object with a key per field (for example, `industry` and `employees`). Each key holds the new value when that Salesforce field is empty and is blank otherwise.
3.  **Map each Salesforce field to the formula output in a single Update record column.** In **Map fields**, map each Salesforce field to its value from the formula — for a combined formula, reference the matching key, for example `{{Fill blank fields}}?.industry`. You can also click into a formula cell and use **Add as column** on a key to turn it into its own column, then map that column. Map the formula output, not the raw enrichment column.
4.  **Keep Ignore blank values turned on.** In the **Update record** settings, **Ignore blank values** is on by default. With it on, blank values from Clay are not sent to Salesforce, so any field that already has a value in Salesforce is left unchanged.
5.  **Test on a single row first.** Run the **Update record** column on one row, check the record in Salesforce to confirm each value landed in the right field, then run the rest of the table.

Each row then fills in only the Salesforce fields that are empty and leaves populated fields as they are, all in one update.

**Tip:** Columns from a Salesforce import source hold the values from when the records were imported. If the records may have changed in Salesforce since then, run the **Lookup record** column just before the **Update record** column so your formula checks the current Salesforce values.

**Should I use one Update record column per field instead of the formula setup?** Both setups fill in only the blank Salesforce fields, and both evaluate each field independently. They take a similar number of columns to build when you write one formula per field. The difference is how many writes Clay sends to Salesforce:

-   **One Update record column per field (simplest for a handful of fields):** Add a separate **Update record** column for each field, map only that field, and give each column its own **Only run if** condition that checks both values — for example, `/Salesforce Website is empty AND /Enriched Website is not empty`. Each **Update record** column sends its own updates to Salesforce, so 10 per-field columns send up to 10 separate updates for each row.
-   **One Update record column for all fields (better for many fields or large tables):** Use the formula and **Ignore blank values** setup above, with no run condition on the **Update record** column. Clay sends all the fields mapped in one **Update record** column in the same request, so each row is written to Salesforce once, no matter how many fields you map.

The same difference applies when **Run in batches** is on, because each **Update record** column sends its own batches. For example, writing 1,000 rows in batches of 200 takes 5 Salesforce API calls with one **Update record** column, and 50 Salesforce API calls with 10 per-field **Update record** columns. For a few "fill if blank" fields, per-field columns are fine. For 10 fields on a large table, use a single **Update record** column. See [Batch processing](salesforce-integration-overview.md#batch-processing) for how batching works.

For more on writing run conditions, see [Conditional runs](https://university.clay.com/docs/conditional-runs).

## How do I add leads or contacts to a Salesforce campaign and update the status of existing campaign members?

A Campaign Member in Salesforce represents the relationship between a lead or contact and a campaign. Each Campaign Member record is tied to either a `LeadId` or a `ContactId` — not both at once. Because leads or contacts might already be members of the campaign, you need a conditional workflow that handles both cases — adding new members and updating the status of existing ones.

**Recommended workflow:**

1.  **Lookup records via SOQL** — Check whether the lead or contact is already a campaign member. Using SOQL lets you filter on both the person ID and `CampaignId` at once.

    *For contacts:*
    ```sql
    SELECT Id, Status FROM CampaignMember WHERE ContactId = '/Contact ID' AND CampaignId = '/Campaign ID' LIMIT 1
    ```

    *For leads:*
    ```sql
    SELECT Id, Status FROM CampaignMember WHERE LeadId = '/Lead ID' AND CampaignId = '/Campaign ID' LIMIT 1
    ```

    *If your table contains a mix of leads and contacts, create a formula column (call it something like "Person ID") that returns the Contact ID when populated and falls back to the Lead ID otherwise. Then use an OR query to handle both in a single lookup:*
    ```sql
    SELECT Id, CampaignId, LeadId, ContactId, Status
    FROM CampaignMember
    WHERE CampaignId = '/Campaign ID'
    AND (LeadId = '/Person ID' OR ContactId = '/Person ID')
    LIMIT 1
    ```

    Replace the `/Column Name` placeholders with your Clay columns using the `/` picker in the query editor. This returns the Campaign Member's `Id` and current `Status` if they are already in the campaign, or nothing if they are not.

2.  **Create record (conditional)** — If the lookup returns no result, the person is not yet in the campaign. Add a **Create record** column, set the Salesforce object to `CampaignMember`, and supply `ContactId` (or `LeadId`), `CampaignId`, and the initial `Status`. In **Run settings**, add a conditional run that fires only when the ID field from your SOQL lookup is empty.

3.  **Update record (conditional)** — If the lookup returns a result, the person is already in the campaign and needs their status changed. Add an **Update record** column, set the Salesforce object to `CampaignMember`, set **Record ID** to the `Id` from your SOQL lookup column, and supply the new `Status` value. In **Run settings**, add a conditional run that fires only when the ID field from your SOQL lookup is **not** empty.

This three-step pattern ensures new leads and contacts are added to the campaign and existing members have their status updated — without creating duplicate Campaign Member records.

**Note:** The valid `Status` values for Campaign Members are configured per campaign in Salesforce. Check your Salesforce org's Campaign Member Status settings to confirm the exact values before writing them from Clay.

For details on writing conditional runs, see [Conditional runs](https://university.clay.com/docs/conditional-runs). For SOQL tips and syntax, see the [Lookup records via SOQL](https://university.clay.com/docs/salesforce-integration-overview) action in the Salesforce integration overview.

## Why does my Campaign Member creation fail with a `DUPLICATE_VALUE` error for some rows?

This error means the contact or lead is already a member of that Salesforce campaign. While a contact can belong to multiple campaigns simultaneously, they cannot be added to the same campaign twice — Salesforce enforces this and rejects the creation with a `DUPLICATE_VALUE` error. This is expected Salesforce behavior, not a Clay issue.

The most common cause is that your **Create Record** column (set to the `CampaignMember` object) runs for every row in your table — including rows for contacts who were already in that campaign before your workflow ran.

**Option 1 — Gate on contact creation (simpler)**

If your table creates new contacts or leads in Salesforce before adding them to a campaign, add a run condition to your Campaign Member Create Record column so it only fires when the contact creation step succeeded. Brand-new contacts cannot already be campaign members, so the error won't occur.

In your Campaign Member **Create Record** column, open **Run settings** and add a conditional run. Set the condition to check that your contact creation column returned a result — for example, `/Create Contact is not empty`, replacing `Create Contact` with the actual name of your contact creation column. For details on writing run conditions, see [Conditional runs](conditional-runs.md).

**Option 2 — Look up campaign membership first (more precise)**

Add a **Lookup Record** or **Lookup records via SOQL** column to check whether the contact is already a member of the target campaign. Set a run condition on your Campaign Member Create Record column to only fire when that lookup returns no result. This approach works regardless of whether the contact was just created or already existed in Salesforce.

For step-by-step instructions and SOQL query examples, see [How do I add leads or contacts to a Salesforce campaign and update the status of existing campaign members?](#how-do-i-add-leads-or-contacts-to-a-salesforce-campaign-and-update-the-status-of-existing-campaign-members). That workflow also covers how to update the status of existing campaign members in the same pass.

## What are the default sync settings for CRM integrations?

By default, Clay syncs Salesforce imports every 24 hours. When new records or updates occur, this triggers action runs that enrich and export the updated fields.

**How do I turn on or off autoupdate?**

Auto-update can be controlled at two levels:

-   **Table level:** Click your table name in the top bar and select `Disable` or `Enable auto-update`. You can also access run settings via the ⚙️ icon in the bottom-right corner of the table.
-   **Column level:** Open an enrichment column, scroll to **Run settings** at the bottom of the column editor, and toggle **Auto-update** on or off. Column-level auto-update only applies when table-level auto-update is enabled.

## How can I reduce the Salesforce CPU utilization caused by Clay's queries?

The queries you see from Clay come from two sources: **Lookup Record columns** reading data from Salesforce on your behalf, and **scheduled imports** (such as a Lead import). Here are five adjustments that reduce the query load on your org:

1.  **Enable Exact match in your Lookup Record columns (biggest win).** By default, the **Lookup Record** action searches Salesforce using a wildcard query (`field LIKE '%value%'`), which performs a full-table scan — the primary driver of high CPU spikes. Enabling **Exact match** switches the query to an indexed equality lookup (`field = 'value'`), which is far lighter. For the biggest reduction, also match on an indexed field such as record ID, email, or an external ID. To enable: open the Lookup Record column, scroll to the search-field settings, and turn on **Exact match**.

2.  **Request only the fields you need.** The standard **Lookup Record** action fetches every field from the matched record using `FIELDS(ALL)`. Replacing it with a **Lookup records via SOQL** column lets you write a `SELECT` statement with only the specific fields you use and add a `LIMIT` clause, making each query much lighter. See the [Lookup records via SOQL](salesforce-integration-overview.md) section of the Salesforce integration overview for setup details.

3.  **Query fewer rows, less often.** Add [run conditions](https://university.clay.com/docs/conditional-runs) to your Lookup columns so they only fire on rows that actually need them. Turn off **auto-update** on columns that don't require continuous refresh (open the column → **Run settings** → toggle **Auto-update** off). Keep your object import on its default daily schedule rather than a more frequent one.

4.  **Stagger when rows run.** In a column's **Run settings**, set **Delay run** to **Run after delay** and enter a delay in seconds. This spreads queries out over time instead of firing them all at once, smoothing out CPU spikes on your org.

5.  **Narrow your import.** If you import records via a Salesforce list view, filter that list view so Clay scans fewer records each sync.

**Note:** The **Run in batches** setting is not available on the standard **Lookup Record** or **Lookup records via SOQL** columns, so it cannot be used to throttle these read queries. The adjustments above are the levers for reducing read-query load. If you're looking up records by their Salesforce record ID or an External ID field, the **Look up record by ID (batch-enabled)** action does support **Run in batches**. See [How does Clay handle Salesforce API limits, and what happens if a run hits them?](#how-does-clay-handle-salesforce-api-limits-and-what-happens-if-a-run-hits-them)

On the Salesforce side, asking your admin to add custom indexes on the fields Clay filters against will also help those queries run more efficiently.

## How does Clay handle Salesforce API limits, and what happens if a run hits them?

Your Salesforce org's API limits, including the daily API request limit and the concurrent request limit, are set by Salesforce based on your Salesforce edition and licenses. Clay doesn't set or change them. This section covers how Clay's Salesforce table actions use your org's Salesforce API limits, how many Salesforce API calls each action makes, and what happens when a run hits a Salesforce limit.

**How to see your Salesforce API usage:** If you use Clay Audiences, the **API usage** card on your Salesforce source settings page in Audiences shows **Calls used** against your org's daily API request limit for the **Last 24 hours**. The card shows API usage for your whole Salesforce org, not just Clay. See [What does the API usage percentage on my Salesforce settings page mean?](audiences.md#what-does-the-api-usage-percentage-on-my-salesforce-settings-page-mean-is-that-all-clays-usage) Your Salesforce admin can also see your org's API limits and usage in Salesforce under **Setup → System Overview → API Usage**.

**Concurrent Salesforce requests:** Clay sends at most **20** Salesforce requests at a time per connected Salesforce account. Every Salesforce column and action that uses the same connected Salesforce account shares this limit of 20, so a large table run can't send more than 20 requests to Salesforce at once. Clay keeps this limit below Salesforce's own concurrent request limit so your other Salesforce integrations still have room to run.

**Daily Salesforce API limit:** Salesforce actions in Clay tables don't slow down as your org gets close to its daily API request limit. They keep running until Salesforce returns a rate-limit error (see below). Salesforce syncs in Audiences work differently: they pause automatically once your org has used 90% of its daily API request limit, then resume on their own. See [Why is my Salesforce sync paused because of API limits?](audiences.md#why-is-my-salesforce-sync-paused-because-of-api-limits-is-there-a-workaround)

**How many Salesforce API calls each action makes:** The following table shows how many Salesforce API calls each Clay Salesforce action makes, and which actions support **Run in batches**.

| Action | Salesforce API calls | Run in batches |
| --- | --- | --- |
| **Look up records with SOQL** (Lookup records via SOQL) | One SOQL query per row (1 row = 1 API call). Returns only the first page of results from Salesforce. Works the same way in a table, in an Audiences segment enrichment, and in a workflow. | Not available |
| **Look up record by ID (batch-enabled)** | One call per row, or one call for up to 200 rows when **Run in batches** is on. Matches on the Salesforce record ID or an External ID field and returns one record per row. Works with any Salesforce object, including CampaignMember. | Available |
| **Create record**, **Update record**, **Create or update record** | One call per row, or one call for up to 200 rows when **Run in batches** is on. | Available |

**Batch size for Run in batches:** **Run in batches** is off by default on the Salesforce actions that support it. To turn it on:

1.  Open the Salesforce action column and go to **Run settings**.
2.  Turn on **Run in batches**.
3.  Optionally, set **Number of rows per batch** to any number from 1 to 200. The default is 200.

**What happens when a run hits a Salesforce rate limit or the daily API limit:**

-   **Create record, Update record, Create or update record, and Look up records with SOQL:** Each affected cell fails with **"Rate Limited, Please try again"**. These cells don't retry automatically.
-   **Create record, Update record, and Create or update record with Run in batches on:** The whole batch fails together, and the cells show the error message returned by Salesforce. Batches don't retry automatically.
-   **Look up record by ID (batch-enabled):** When Salesforce returns a rate-limit error, Clay retries the cell automatically after about 5 seconds, up to 5 times, before the cell fails.
-   **Import records from a Salesforce SOQL query source:** The import stops with **"Rate limited by Salesforce API. Please wait and try again later."** Records imported before the error stay in your table.

To re-run failed cells once your Salesforce API quota frees up, right-click the column header → **Run column** → **Run N empty or out-of-date rows**. This re-runs only the rows that returned empty or errored results.

**SOQL import limit:** The **Import records from a Salesforce SOQL query** source imports up to 50,000 records per import. This limit is the same on every Clay plan, including Enterprise. To work with more Salesforce records than that, import them into Audiences. See [Why did my scheduled "Import records from a Salesforce list" stop running?](#why-did-my-scheduled-import-records-from-a-salesforce-list-stop-running)

## Why does enriching a Salesforce timestamp field cause records to keep re-running?

Salesforce system-managed fields such as `LastModifiedDate` and `SystemModstamp` are automatically updated by Salesforce on every record write — including writes triggered by Clay. If you reference one of these fields as an input in an enrichment that also writes back to Salesforce, you can inadvertently create an ongoing loop: Clay updates a record → Salesforce refreshes `LastModifiedDate` → Clay detects the change and re-runs the enrichment → cycle continues.

The same risk applies to any custom "last enriched" timestamp field that Clay itself populates. If that field is also used as a trigger or input for the same enrichment, the enrichment will keep re-running after every update.

**Workaround:** Instead of sending a Salesforce system-managed timestamp back to Salesforce, create a **formula column** in Clay that generates a timestamp based on a stable field — for example, a formula that returns the current date whenever the record's `Id` field is present. Use this formula column as the value you write back to Salesforce, rather than reading `LastModifiedDate` directly.

For general guidance on identifying and stopping automation loops, see [Infinite loops](infinite-loops.md).

## Is there a way I can test Salesforce enrichments?

Yes, you can test Salesforce enrichments by connecting Clay to your Salesforce sandbox org and using that connection when configuring enrichments or sources. This lets you test your Clay workflows with non-production data before running them against your live Salesforce instance.

To connect to a Salesforce sandbox:

1.  Go to `Settings` → `Connections`.
2.  Click `Add connection` and search for `Salesforce`.
3.  Under `User Sign In`, click `Sign in with Salesforce sandbox` and complete the OAuth sign-in flow.

Once connected, select your sandbox connection when adding any Salesforce enrichment or source in your Clay tables. When you're ready to go live, switch the account selected in each Salesforce action column from your sandbox connection to your production Salesforce connection.

**Keeping Salesforce sandbox test data out of Audiences:** Using your Salesforce sandbox connection in Salesforce actions in your Clay tables (such as Lookup record, Create record, or Update record) does not import anything into Clay Audiences and does not change which Salesforce account Audiences syncs from. Audiences only imports records from the one Salesforce account connected as its Salesforce source. To test Salesforce workflows in your sandbox without syncing sandbox test data into your production audiences, use the sandbox connection only in your Clay tables and connect your production Salesforce org as the Audiences Salesforce source.

If you do connect your Salesforce sandbox as the Audiences Salesforce source, keep the following in mind:

-   **Switching Audiences from sandbox to production means rebuilding your imports.** Audiences uses one connected Salesforce account at a time, and an existing Audiences Salesforce import can't be moved to a different Salesforce org. To move to production, disconnect the sandbox from Audiences, then set up your imports and field mappings again on the production account — see [How do I switch the Salesforce account connected to Audiences?](audiences.md#how-do-i-switch-the-salesforce-account-connected-to-audiences-for-example-from-a-sandbox-to-production).
-   **Sandbox records stay in Audiences after you disconnect.** People, companies, and other records imported from the sandbox remain in Audiences, marked as unsynced, until you archive them — see [How do I remove records from an audience?](audiences.md#how-do-i-remove-records-from-an-audience).

**Can Clay be connected to a Salesforce sandbox and Salesforce production at the same time?** Yes, for Clay tables. Your Salesforce sandbox connection and your Salesforce production connection are separate connections in `Settings` → `Connections`, and both can be active in the same workspace at the same time. A common testing setup is one table that pulls sandbox data using the sandbox connection, and a separate table that pulls production data using the production connection. Choose the connection for each Salesforce action or source from its account dropdown. Two things to keep in mind:

-   **Audiences uses only one Salesforce connection.** Audiences supports one Salesforce connection per workspace, so Audiences can sync with either your sandbox org or your production org, not both. See [Can I connect multiple Salesforce accounts to Audiences?](audiences.md#can-i-connect-multiple-salesforce-accounts-to-audiences).
-   **You can restrict who uses the production connection.** On Enterprise plans, use [Access settings for connections](access-settings-for-connections.md) to set your production Salesforce connection to `Specific people and groups`, so only the members who need it can build columns or workflows with it.

## Can I reverse my Salesforce enrichment?

No, once you update or create an object in Salesforce from Clay, you cannot undo these actions.

Please check with your Salesforce admin before making any changes to your Salesforce CRM.

## Can Clay delete records from Salesforce?

No. Clay does not support deleting records from Salesforce — there is no native delete action available in standard Clay tables or Clay Audiences.

Clay's supported write actions to Salesforce are:

-   **Create** new records
-   **Update** existing records
-   **Upsert** (create or update based on an external ID)
-   **Convert** leads

If you need to delete records from Salesforce, that action must be performed directly in Salesforce. Clay can help you identify the records to remove — for example, by enriching your data and exporting a list as a CSV — but the deletion itself must happen in Salesforce.

## Do we need to create a custom Salesforce object to integrate Salesforce data?

No, one of Clay's benefits is that you can update any object and any field in Salesforce.

## Can I connect to a second Salesforce org or instance in Clay?

Yes, for Clay table actions (Lookup Record, Create Record, Update Record, etc.), you can add as many Salesforce connections as you need — including connections to entirely different Salesforce orgs. Each connection is independent and authenticated separately. To add a second connection:

1.  In Clay, go to `Settings` → `Connections`.
2.  Click `Add connection`, search for `Salesforce`, and complete the authentication flow for the second org.
3.  When setting up a Salesforce action column in any table, select which connection to use from the account dropdown.

**Note on Audiences:** Audiences uses only one connected Salesforce account at a time. To change which Salesforce account Audiences uses, disconnect the current one from Audiences and connect the new one — see [How do I switch the Salesforce account connected to Audiences?](audiences.md#how-do-i-switch-the-salesforce-account-connected-to-audiences-for-example-from-a-sandbox-to-production). If you also use the Audiences Salesforce source, adding a second connection in Clay's Connections settings does not affect which Salesforce org Audiences syncs — Audiences keeps its own reference to the originally connected account. See [Can I connect multiple Salesforce accounts to Audiences?](audiences.md#can-i-connect-multiple-salesforce-accounts-to-audiences) for the full details and workarounds.

**Connected app approval for the second org:** Each Salesforce org is an independent environment, and Clay's connected app must be approved separately in each org before users in that org can authenticate. If a user from the second org cannot sign in, the org's Salesforce admin may need to install and approve Clay's connected app there. See [Do I need to install Clay's Connected App in my Salesforce org?](#do-i-need-to-install-clays-connected-app-in-my-salesforce-org) for the step-by-step setup.

## Can I use a Salesforce API-only or Integration User license with Clay?

It depends on which connection method you use.

-   **User Sign In (OAuth):** No. API-only and Integration User licenses cannot complete the browser-based OAuth flow. Attempting to connect with one of these licenses via User Sign In produces an `OAUTH_APPROVAL_ERROR_GENERIC` error.
-   **Client Credentials:** Yes. Client Credentials connects server-to-server without a browser login and is compatible with API-only and Integration User licenses. See the [Salesforce integration](https://university.clay.com/docs/salesforce-integration-overview) doc for setup instructions.

## Why am I seeing an "OAUTH\_APPROVAL\_ERROR\_GENERIC" error when connecting Salesforce?

This error typically occurs when:

-   **Integration User License limitation:** The user attempting the connection has a Salesforce Integration User License or API Only license, which cannot complete UI-based OAuth approval flows.
-   **Connected app not pre-approved:** Your org requires pre-installation of connected apps. If Clay's connected app isn't pre-approved, Salesforce will block the OAuth approval.
-   **SSO enforcement:** When "Is Single Sign-On Enabled" is set on the user or an IdP-redirect flow is forced, Salesforce may not present the OAuth approval screen.

**How to fix:**

1.  **API-only or Integration User license:** Switch to [Client Credentials](https://university.clay.com/docs/salesforce-integration-overview) — it works with these license types and requires no browser login. If you must use User Sign In, switch to a full Salesforce user license (not Integration User) with a profile or permission set that includes API Enabled and Connected App Access.
2.  If your org enforces SSO, temporarily allow direct username/password login for this user, or create a non-SSO service account for authorization.
3.  In `Setup` → `Connected Apps OAuth Usage`, verify the Clay app is listed and not blocked. If your org uses App Access Control, pre-install or whitelist the app first.

If the Salesforce error page or URL also says `missing required code challenge`, the fixes above won't resolve it — see [Why am I seeing "missing required code challenge" when connecting Salesforce with User Sign In?](#why-am-i-seeing-missing-required-code-challenge-when-connecting-salesforce-with-user-sign-in).

## Why am I seeing "missing required code challenge" when connecting Salesforce with User Sign In?

Salesforce returns `invalid_request: missing required code challenge` when your Salesforce org requires PKCE (Proof Key for Code Exchange — an extra OAuth security check) for browser sign-ins and the sign-in request doesn't include a PKCE code challenge. Clay's **User Sign In** connection method doesn't send a PKCE code challenge. When your Salesforce org requires PKCE, Salesforce rejects the User Sign In request before the approval screen, and the Clay connection or reconnect fails with a general connection error. The Salesforce error page may also show `OAUTH_APPROVAL_ERROR_GENERIC`.

Because Salesforce rejects the request for the missing code challenge, the fixes for other `OAUTH_APPROVAL_ERROR_GENERIC` causes — using a full Salesforce user license, pre-approving Clay's connected app, adjusting SSO, or granting "Approve uninstalled connected apps" — don't resolve this error.

**How to fix:** Connect Salesforce with **Client Credentials** instead of User Sign In. Client Credentials gets a token server-to-server using your external client app's consumer key and consumer secret, with no browser sign-in step, so Salesforce's PKCE requirement doesn't apply. You don't need to turn off PKCE or weaken other OAuth security settings in Salesforce.

1.  **Set up Client Credentials in Salesforce.** Your Salesforce admin creates an External Client App with the Client Credentials flow enabled. See [Client Credentials setup instructions](salesforce-integration-overview.md#client-credentials-integration-user) in the Salesforce integration overview.
2.  **Reconnect the existing connection in Clay.** In the home sidebar, click `Settings` → `Connections` → `Salesforce`, click `…` next to the connection, and choose **Reconnect**. Select **Client Credentials**, enter your **My Domain URL**, **Consumer key**, and **Consumer secret**, then click `Authenticate`. If you don't have a Salesforce connection yet, click `Add connection` instead.

**Reconnect your Salesforce connection — don't delete it.** Reconnect updates the credentials on the same Salesforce connection, so every table, column, and source that uses it keeps working on its next run. Deleting the connection and adding a new one doesn't move anything over: tables, columns, and sources that referenced the deleted connection stay pointed at it and may stop working until you repoint each one to the new connection. For the full walkthrough, see [How do I switch from User Sign In to Client Credentials?](#how-do-i-switch-from-user-sign-in-to-client-credentials).

## Do I need to install Clay's Connected App in my Salesforce org?

Yes. Since Salesforce's August 2025 security policy update, all Connected Apps — including Clay's — must be pre-installed in your org before users can authenticate. If Clay is not installed, Salesforce blocks the OAuth flow with an `OAUTH_APPROVAL_ERROR_GENERIC` error.

Clay's Connected App does not appear in the Salesforce AppExchange. It becomes available in your org only after a user with the "Approve Uninstalled Connected Apps" permission makes their first connection attempt. Salesforce System Administrators have this permission by default; custom profiles do not receive it automatically.

**To install Clay's Connected App:**

1.  **Register Clay in your org.** Have a Salesforce System Administrator attempt the Clay → Salesforce connection from Clay's `Settings` → `Connections`. Even if the connection fails, this attempt registers Clay in your org's Connected Apps OAuth Usage list. If you are using a custom profile (not a System Administrator), ensure the connecting user has the "Approve Uninstalled Connected Apps" permission — add it via a Permission Set in Salesforce Setup.
2.  **Install the app.** In Salesforce, go to `Setup` → `Apps` → `Connected Apps` → `Connected Apps OAuth Usage`. Find Clay in the list and click `Install`. Confirm when prompted.
3.  **Configure app policies.** After installation, `Manage App Policies` becomes available. Set `Permitted Users` to one of:
    -   `All users may self-authorize` — any Salesforce user can connect to Clay.
    -   `Admin approved users are pre-authorized` — only users explicitly granted access through Permission Sets or Profiles can connect. This is the more restrictive option, common in Enterprise security setups.
4.  **Reconnect Clay.** Return to Clay and complete the Salesforce connection — it should succeed without the OAuth error.

**Note for Salesforce sandboxes:** Each sandbox refresh assigns a new Org ID. Repeat these installation steps after any sandbox refresh.

## Why doesn't the Clay connected app appear under "Connected Apps OAuth Usage"?

A connected app only appears after a successful OAuth authorization. If it's missing, one of these is typically true:

-   The user's profile lacks the "Approve uninstalled connected apps" permission (required when the app isn't pre-installed).
-   Org policies block uninstalled connected apps entirely (via App Access Control).
-   SSO or login flows prevent the OAuth approval prompt.
-   IP restrictions, login-hour restrictions, or Transaction Security Policies block the OAuth request.

**How to fix:**

1.  Add "Approve uninstalled connected apps" to the user's profile or permission set.
2.  Try authorizing with a System Administrator user first—this lifts the "uninstalled" status and populates Connected Apps OAuth Usage.
3.  Once it appears, configure Connected App Policies (e.g., Permitted Users, IP Relaxation, Profile Assignments).

## What callback URL does Clay use for Salesforce?

When configuring a Salesforce Connected App or External Client App for Clay's **User Sign In** connection, enter this URL in the **Callback URL** field:

-   [https://api.clay.com/v3/app-accounts/oauth/salesforce/callback](https://api.clay.com/v3/app-accounts/oauth/salesforce/callback)

## What OAuth scopes does Clay require for Salesforce?

Configure your Salesforce Connected App or External Client App to grant the following scopes for Clay's **User Sign In** connection:

-   `api`
-   `refresh_token`
-   `id`
-   `openid`
-   `profile`

## Do I need to adjust IP or session restrictions in Salesforce to connect Clay?

Sometimes. Salesforce session-level or connected-app-level restrictions can interrupt OAuth flows or token exchanges.

**Common blockers:**

-   "Lock sessions to IP address" in Session Settings.
-   Strict HTTPS and network policies that reject redirects from Clay's servers.
-   Very short session timeouts that expire during the OAuth handshake.
-   Permitted IP ranges on the user's profile that exclude the browser or integration IP.
-   Connected App Policies requiring logins from fixed IP ranges.

**Recommendations:**

In `Setup` → `Session Settings`:

-   Disable "Lock sessions to IP address".
-   Use a reasonable session timeout to allow OAuth redirects.

In `Setup` → `Manage Connected Apps` → `Clay`:

-   Set `IP Relaxation` to "Relax IP Restrictions" — this is the simplest option if your org's security policy allows it.
-   Set `Permitted Users` to "All users may self-authorize" unless your org requires admin approval.

**If your org requires strict IP restrictions:** All Salesforce connections in Clay automatically route through Clay's fixed egress IP addresses — no extra configuration is needed in Clay. Rather than relaxing IP restrictions, you can add Clay's static IPs to your Salesforce allowlist instead. Contact Clay support to request the current IP list, then add each address in Salesforce under `Setup` → `Network Access` → `New`. For full setup instructions, see [IP allowlisting](salesforce-integration-overview.md#ip-allowlisting) in the Salesforce integration overview.

## Why did the owner on my Salesforce record change when Clay updated a field?

If a Lead, Contact, or Account owner changes unexpectedly after Clay updates a field (for example, filling in a phone number), Salesforce assignment rules are likely the cause.

Assignment rules in Salesforce fire on every record save — not just when a record is created. When Clay updates a record, Salesforce treats it as a save and re-runs any active assignment rules, which can re-assign the owner.

**To prevent this**, open the settings for your **Update Record** column and enable the **Disable auto-assignment rules** option. This tells Salesforce to skip assignment rules when Clay saves the record.

**Note:** If your Update Record column was created before this option was added, the toggle may be off. Check your column settings if you are seeing unexpected owner changes after Clay updates a record.

## Why is the owner on a new Salesforce lead or contact set to the Clay integration user?

When Clay creates a record using the **Create Record** action, Salesforce sets the new record's owner to the Salesforce user Clay is authenticated as — typically the Clay integration user — because Clay does not set an Owner ID by default.

If your Salesforce org has assignment rules that specifically fire on records owned by integration users (a common pattern for automated lead routing), those rules can trigger at creation time and re-assign the record to a queue or different owner.

**To control the owner at creation time**, add the **Owner ID** field in the **Map fields** section of your **Create Record** column and set it to the Salesforce User ID of the intended owner. If your Clay table has the owner's name rather than their Salesforce User ID, add a **Lookup Record** column (set the Salesforce object to **User** and search by name) to retrieve the ID first — see [Why am I seeing a `MALFORMED_ID` error when creating or updating a Salesforce record?](#why-am-i-seeing-a-malformed_id-error-when-creating-or-updating-a-salesforce-record) for the step-by-step workflow. When the record is created with the correct owner already set, assignment rules that specifically target integration-user-owned records will not match.

**Note:** Unlike the **Update Record** action — which has a **Disable auto-assignment rules** toggle for leads, cases, and accounts — the **Create Record** action does not have a built-in option to suppress assignment rules entirely. If your org has assignment rules that fire on all new records regardless of owner, you can use a two-step approach: run **Create Record** to create the lead (Salesforce fires assignment rules at this point), then run **Update Record** on the same row with **Disable auto-assignment rules** enabled and **Owner ID** mapped to the intended owner. This reassigns the record to the correct owner without triggering assignment rules a second time. If you need to prevent assignment rules from firing at all during record creation, you will need to adjust those rules on the Salesforce side.

## Why am I seeing an `INACTIVE_OWNER_OR_USER` error when creating records in Salesforce?

This error means Salesforce tried to assign the new record to a deactivated user. Clay's **Create Record** action does not set an Owner ID by default — when no owner is explicitly mapped, Salesforce applies its own ownership logic, which can include inheriting the Account owner as the Contact owner, running assignment rules, or triggering owner-routing flows. If that logic points to a deactivated user, Salesforce rejects the record creation with `INACTIVE_OWNER_OR_USER`.

Because the assignment happens on the Salesforce side, some rows may succeed (for accounts whose owner is active) while others fail (for accounts whose owner has been deactivated).

**Clay-side workaround: explicitly map an Owner ID**

You can bypass Salesforce's automatic owner assignment by mapping the **Owner ID** field in your **Create Record** column to a valid, active Salesforce User ID:

1.  In your **Create Record** column, click **+ Add field** in the **Map fields** section and select **Owner ID**.
2.  Map it to a Clay column containing valid Salesforce User IDs, or type a static User ID directly.
3.  If your Clay table has the owner's name rather than their Salesforce User ID, add a **Lookup Record** column (set the Salesforce object to **User** and search by name or email) to retrieve the ID first. See [Why am I seeing a `MALFORMED_ID` error when creating or updating a Salesforce record?](#why-am-i-seeing-a-malformed_id-error-when-creating-or-updating-a-salesforce-record) for the step-by-step lookup workflow.

When the Owner ID is explicitly set to an active user, Salesforce does not fall back to its default assignment logic for that field.

**Salesforce-side fixes**

If you prefer to resolve the issue on the Salesforce side, ask your Salesforce admin to:

-   **Reactivate the user.** If the deactivated user should still own the records, reactivate their account in Salesforce.
-   **Reassign the Account to an active user.** If new contacts are inheriting their owner from a deactivated Account owner, reassigning the Account to an active user — and bulk-updating the existing contacts on that Account — allows new contacts to be created without the error.
-   **Review assignment rules and owner-routing flows.** Check which assignment rule, Flow, or routing automation is pointing records at the deactivated user and update it to route to active users only.

## Why am I seeing a "Retried but failed: Failed to lock row" error when updating Salesforce records?

This error means Salesforce returned an `UNABLE_TO_LOCK_ROW` response — it could not get exclusive write access to a record because another process was writing to it (or a related record) at the same time.

**Why it happens with Clay**

Clay runs enrichment rows in parallel. When a **Create record**, **Update record**, or **Upsert object** action fires on many rows at once, multiple API calls reach Salesforce simultaneously. If those rows write to records that share a common parent — for example, contacts all mapped to the same placeholder Account — Salesforce locks that parent Account record on each update. When many rows try to lock it simultaneously, some are blocked and the error occurs.

A frequent amplifier is **Declarative Lookup Rollup Summaries (DLRS)** — a Salesforce automation that recalculates a rollup value on a parent record whenever any child record is saved. DLRS holds a write lock on the parent while the rollup runs, which causes concurrent saves on sibling child records to fail with `UNABLE_TO_LOCK_ROW`.

Manual retries succeed because running one cell at a time eliminates the simultaneous lock competition.

**Workarounds**

-   **Enable "Run in batches":** In the action column's **Run settings**, enable **Run in batches**. This sends up to 200 records per Salesforce Composite API call instead of one call per row. Each record in a batch is processed independently, so a row-lock failure on one record doesn't fail the others in the same batch. Batching doesn't lower the number of simultaneous requests: Clay runs up to 20 Salesforce requests at once per connection in both modes.
-   **Add a run delay:** In the action column's **Run settings**, set **Delay run** to **Run after delay** and enter a delay in seconds. This staggers when each row fires, giving Salesforce time for in-flight automations (such as DLRS rollups) to finish before the next write arrives.
-   **Map records to real parent objects:** If many rows share the same placeholder Account (or other shared parent), map them to their actual parent records instead. Each write then locks a different record, eliminating the collision.
-   **Ask your Salesforce admin to review automations:** If your org uses DLRS or other triggers on shared parent records, your admin can investigate switching those rollups to scheduled mode — this decouples the rollup write from the original save and eliminates the lock contention entirely.

**Note:** `UNABLE_TO_LOCK_ROW` is a Salesforce-side limitation, not a Clay bug. Clay automatically retries when this error occurs, but surfaces "Retried but failed: Failed to lock row" after exhausting its retry budget.

## Why do records created or updated by Clay show my name (or another user's name) in Salesforce's Created By or Last Modified By field?

Salesforce's `CreatedBy` and `LastModifiedBy` audit fields always reflect the **Salesforce user whose credentials authenticated the API request**. Clay does not have a mechanism to override this — it passes the connection's access token with each API request, and Salesforce sets those fields accordingly.

**For the User Sign In connection method:** Clay authenticates as whichever Salesforce user was active in the browser when you completed the OAuth setup. If you were logged into your personal Salesforce account at that moment, all records Clay writes will show your personal name in those fields — even if you have a dedicated "integration user" configured in Salesforce. The integration user's name will only appear in `CreatedBy` and `LastModifiedBy` if the Clay connection was actually authenticated *as* that integration user.

**To fix this**, reconnect Clay using the integration user's credentials. See [How do I connect to Salesforce as a specific user](#how-do-i-connect-to-salesforce-as-a-specific-user-such-as-an-integration-user-using-user-sign-in) below for steps.

**For the Client Credentials connection method:** `CreatedBy` and `LastModifiedBy` reflect the Salesforce execution user configured in the Connected App's **Run As** field during setup — not whoever configured the Clay connection. This is one reason Client Credentials is often preferred for dedicated integration accounts — the audit fields consistently show the configured execution user regardless of who set up the Clay connection.

**To check which Salesforce user your connection is currently authenticated as**, go to `Settings` → `Connections` → `Salesforce`, click `…` next to your connection, and select `Test Connection`. Clay will display the email address of the authenticated user.

## How do I connect to Salesforce as a specific user (such as an integration user) using User Sign In?

When you connect via **User Sign In**, Clay opens an OAuth popup that authenticates using whatever Salesforce session is active in your browser at that moment. If you are already signed in to Salesforce as your personal account, Clay will connect as you — not as the intended integration user.

To connect as a specific Salesforce user:

1.  Open an incognito or private browser window (this gives you a fresh session with no existing Salesforce login).
2.  Log into Salesforce as the user you want Clay to connect as (for example, a dedicated service account).
3.  From that same window, open Clay and go to `Settings` → `Connections`.
4.  Click `Add connection` (or `Reconnect` on an existing Salesforce connection) and complete the OAuth sign-in flow. Clay will authenticate as whoever is logged into Salesforce in that window.
5.  Optionally, rename the connection (for example, "SFDC Integration User") so it is easy to identify later.

Make sure the connecting user has **API Enabled** and the correct object and field permissions for everything you plan to read or write in Clay. For guidance on setting up a service account with the right access, see [Creating a restricted Salesforce user](https://university.clay.com/docs/creating-a-restricted-salesforce-user).

**Note:** If your Salesforce org uses an Integration User license or API-only license, the User Sign In OAuth flow may not work. If your org enforces SSO (such as Okta, Azure AD, or Google Workspace), incognito may not resolve the issue either — SSO authenticates at the identity provider level, not the browser session level, so your personal account can be picked up automatically even in a fresh private window. In either case, use **Client Credentials** ([setup instructions](https://university.clay.com/docs/salesforce-integration-overview)) instead — it connects server-to-server with no browser login, so SSO cannot intercept it.

## Why can't I set a Salesforce connection as the default, or change which connection is the default?

Setting or changing the default Salesforce connection is restricted to **workspace admins**. Non-admin workspace members do not see the **Set as default** option in the connection menu.

If you need to change the default connection, ask a workspace admin to:

1.  Go to `Settings` → `Connections` and select `Salesforce`.
2.  Find the connection you want to make the default.
3.  Click the `…` menu next to it and select `Set as default`.

To change your own role to admin, ask an existing workspace admin to update it in `Settings` → `Team`.

## How do I install the Clay Salesforce package to get the Launch Enrichment button on records?

The Clay Salesforce managed package adds a **Launch Enrichment** button to Lead, Contact, and Account records in Salesforce. Clicking the button sends that record to Clay for enrichment and writes the results back to Salesforce automatically. Available on **Enterprise plans**.

**Step 1: Install the package**

In Salesforce, navigate to the Clay package installation URL and install it. When prompted, install for **Admins Only** (recommended). Contact your Clay account team or Clay support for the installation link.

**Step 2: Assign permission sets** (if you installed for Admins Only)

After installation, assign the appropriate permission sets to each Salesforce user who needs to use the package:

-   **Enrichment Menu Usage** — allows users to click the Launch Enrichment button and trigger existing workflows.
-   **Enrichment Menu Management** — allows users to create and configure new enrichment workflows.

Users who only need to click the button need **Enrichment Menu Usage**. Users who set up or manage enrichment workflows need **Enrichment Menu Management**.

**Step 3: Create a Clay table with a webhook source**

In Clay, create a new table using **Import data from Webhook** as the source. Keep the webhook URL — you'll need it in the next step.

**Step 4: Configure an Enrichment Menu in Salesforce**

In Salesforce, open the App Launcher and search for **Enrichment Menus**. Create a new Enrichment Menu record with the following fields:

-   **Enrichment Menu Name** — an internal name for this menu record in Salesforce.
-   **Clay Table URL** — the webhook URL from the Clay table you created in Step 3.
-   **User Label** — the action name that Salesforce users will see when they click the button (for example, "Enrich Contact").
-   **Supported Objects** — the Salesforce object types where the button will appear (Accounts, Contacts, Leads, or a combination).

**Step 5: Add the Launch Enrichment button to page layouts**

1.  In Salesforce, click the gear icon (⚙️) and select **Set up for current app**.
2.  Go to **Object Manager** and select the object type you configured (Account, Contact, or Lead).
3.  Select **Page Layouts** and open the layout you want to update.
4.  Drag the **Launch Enrichment** button into the **Salesforce Mobile and Lightning Actions** section.
5.  Save the layout.

The **Launch Enrichment** button now appears on records of that object type. When a Salesforce user clicks it, the record is sent to your Clay webhook table for enrichment, and results are written back to Salesforce.

## Can I install the Clay Salesforce package in a Salesforce sandbox?

Yes. You can install the Clay Salesforce managed package in a Salesforce sandbox org as well as in production. The Clay Salesforce package is available on **Enterprise plans**, and a Salesforce admin needs to run the install.

The Clay package installation link you get from your Clay account team or Clay support usually points to Salesforce's production login (`login.salesforce.com`). If you open that link while you're signed in to a sandbox, the install won't land in your sandbox. To install the Clay Salesforce package in a sandbox:

1.  Take the installation link and replace `login.salesforce.com` with `test.salesforce.com`. Keep the rest of the link, including the `p0=` package ID, exactly the same. If you're not sure you have the right link, ask Clay support for the sandbox installation link.
2.  Open the edited link and sign in with your **sandbox** credentials.
3.  Confirm you're in the correct sandbox org, then click **Install**.
4.  Continue with Step 2 onward in [How do I install the Clay Salesforce package to get the Launch Enrichment button on records?](#how-do-i-install-the-clay-salesforce-package-to-get-the-launch-enrichment-button-on-records) (permission sets, webhook table, Enrichment Menu, and page layouts) inside the sandbox.

**If your sandbox uses a custom domain:** if the `test.salesforce.com` link doesn't open your sandbox, swap in your sandbox's own My Domain URL (for example, `yourcompany--sandboxname.sandbox.my.salesforce.com`) in place of `test.salesforce.com`, again keeping the `p0=` package ID the same.

If the sandbox installation still fails, send Clay support the exact error message Salesforce shows.

## Why aren't enrichment notifications being sent after I use the Launch Enrichment button in Salesforce?

When using the Clay Salesforce package, the **Launch Enrichment** button on a Lead, Contact, or Account record sends that record to Clay for enrichment and writes the results back to Salesforce. For Salesforce users to receive a notification ("Your record has been enriched by Clay") after the enrichment completes, the **Get Enrichment Notifications** toggle must be enabled on the corresponding workflow.

**To enable enrichment notifications:**

1.  In Salesforce, use the App Launcher to search for **Enrichment Menus** and open the menu record for the object type the Launch Enrichment button lives on — Account, Contact, or Lead.
2.  Under **Optional (Edit Existing Workflow)**, select the specific workflow tied to that button.
3.  Confirm that **Get Enrichment Notifications** is toggled **Active** (blue with a checkmark). If it is inactive, toggle it on.
4.  Save your changes.

Once the toggle is active, Salesforce users will receive a notification in their Salesforce notification center after each successful enrichment run triggered by that button.

**Enrichment notifications only fire on successful enrichments.** There is currently no built-in way to receive a notification when an enrichment fails or when an update or upsert action fails in Salesforce. Failures do not produce a notification — they fail silently from the Salesforce user's perspective. If you need visibility into failures, check the enrichment results directly in Clay.
