---
title: Clay Ads
description: Build and sync contact and account lists to LinkedIn, Meta, Google Ads, Bing
  Ads, Reddit Ads, and Vibe.co for precise ad targeting.
last_synced: 2026-11-17T20:52:18.661Z
---

# Clay Ads

Build and sync contact and account lists to LinkedIn, Meta, Google Ads, Bing Ads, Reddit Ads, and Vibe.co for precise ad targeting.

Build and sync contact and account lists to LinkedIn, Meta, Google Ads, Bing Ads, Reddit Ads, and Vibe.co for precise ad targeting. Import your target accounts and contacts into Clay, enrich them with personal emails for better match rates, then sync to ad platforms for campaigns and exclusions.

**Key use cases:**

-   Target high-intent prospect lists synced from your CRM
-   Re-target leads based on website activity or engagement signals
-   Create exclusion lists to prevent advertising to existing customers, employees, or open opportunities
-   Advertise to executives who recently changed jobs or got promoted
-   Target leads that aren't in your CRM to expand total addressable market

## Legacy table ad syncs

Table ads (ad syncs created directly from a Clay table) are deprecated and in maintenance mode. Existing table-based ad syncs show a deprecation notice. To set up a new sync, use a segment from [Clay Audiences](https://university.clay.com/docs/audiences#syncing-audiences-to-ad-platforms). To move an existing sync, follow the [migration steps](#how-do-i-migrate-from-a-table-based-ad-sync-to-an-audience-based-sync).

### How do I sync a list I already built in a Clay table to an ad platform?

You don't need to rebuild a contact list in Audiences or pay to enrich it again. If you already built and enriched a list in a Clay table — a regular table or a legacy table ad sync — you can send those rows into Audiences and run the ad sync from a segment. Ad syncs from Audiences are available on **Growth** and **Enterprise** plans.

1.  In your Clay table, add a column and search for **Create or update Audiences record** (also referred to as `Upsert Audiences Record`). It's listed under **Send Data**, and it's also available in legacy table ad sync tables. The action only appears in workspaces with Audiences enabled.
2.  Set **Record Type** to **People**. Under **Lookup Fields**, map the column Clay should use to match each contact — for example, **Email** or the contact's professional network profile URL.
3.  Under **Fields to update**, map the table columns you want to carry over, such as work email, personal email, first name, and last name. If you already found hashed personal emails in the table, map them to **Hashed email 1**, **Hashed email 2**, and **Hashed email 3**.
4.  Run the column on all rows. The action writes the values already in your table into Audiences — it doesn't run any enrichment, so you don't pay again for email finding.
5.  In Audiences, open **All People**, filter to these contacts (for example, with the **Person source** filter set to your table's name — see [Why doesn't my Clay table appear in the Person source filter?](https://university.clay.com/docs/audiences#why-doesnt-my-clay-table-appear-in-the-person-source-filter)), and click **Create segment**.
6.  With the segment open, click **Send** → **Sync to ad platforms**, choose your ad platform, and finish the setup.

**Enhanced Matching and existing hashed emails:** When Enhanced Matching runs on an Audiences ad sync, records that already have a value in **Hashed email 1**, **Hashed email 2**, or **Hashed email 3** are skipped by default, so you aren't charged Enhanced Matching credits for contacts whose hashed emails you already found in your table.
**Note:** Legacy ad sync (table-based Ad Sync) is being deprecated. All existing table-based ad syncs now show a deprecation notice, and creating new table-based ad syncs is no longer supported. For new ad targeting workflows, create a segment in Audiences and use Ad sync instead — see [Syncing audiences to ad platforms](https://university.clay.com/docs/audiences#syncing-audiences-to-ad-platforms).

**Note:** Legacy audience-backed Ad Syncs (company and people syncs created before the Ad Syncs tab was introduced) have been migrated to the **Ads** homepage under the Ad Syncs tab. These syncs appear with a **"Legacy ad sync"** prefix in their name. Completed one-time legacy syncs are marked as done; recurring legacy syncs continue running on their existing schedule.

## **Creating and syncing ad audiences**

_Note: Personal email addresses significantly improve match rates when syncing to ad platforms. Use the `Hashed Email for Ads` waterfall to find contact email addresses._

1.  **To start, go to `Ads`** from the Clay homepage. Then click `New Ad Sync` and select a source type:
    -   **Best practice:** Sync lists from your CRM (Salesforce, HubSpot) or data warehouse for compliance
    -   Also available: CSV upload
    -   Note: When using Clay's company/people search (CPJ) as a source, data source restrictions apply by platform — only US-origin contacts are eligible for LinkedIn and Meta; CPJ data cannot be used at all for Google Ads or Bing Ads. For Google Ads and Bing Ads syncs, use your CRM or data warehouse as the source.
2.  **Choose your connected account** on LinkedIn or Meta and prepare your data before mapping:
    -   LinkedIn has character limits for certain fields. If needed, add a formula column to shorten longer job titles for better match rates.
    -   **Note:** Ad Sync tables have a more limited selection of enrichment providers and actions than regular Clay tables. For complex transformations (such as domain normalization), prepare the data upstream in a regular table first, then use that table or a Clay Audience as the source for your Ad Sync.
3.  **Map columns** for the selected platform and click `Continue`. Not every field is required, but these combinations are critical for match rates:
    -   **For contacts:** Hashed email + first name/last name (required for optimal matching)
    -   **For accounts:** Company name + company website (required for optimal matching)
    -   **Note:** When syncing a LinkedIn **Account list**, a **Company URL** field is also available in the mapping step and can improve match rates. This field does not appear for Contact list audiences — LinkedIn does not support company URL matching for contacts.
    -   **Note:** Meta and Reddit audiences support **Mobile Advertiser ID (MAID)** as an optional contact-matching field. If you have MAID data — for example, from mobile app installs — map it alongside email to give the platform an additional identifier to match on.
    -   **Note:** The **Country** field (for both contact and account syncs) expects a two-letter ISO country code, such as `US` or `GB`. In the mapping step, hover the info icon next to **Country** to see the reminder "Use an ISO country code. Country names are converted when possible." If your mapped column contains full country names (for example, `United States`), Clay converts them to ISO codes when possible before sending them to the ad platform. A country value that Clay can't convert to an ISO code isn't sent to the ad platform.
    -   **Important:** Email is the primary field ad platforms use to match contacts. If no email column is mapped, the platform will process the sync but return an audience size of 0 — even for tens of thousands of contacts. This appears as a "too small for use in campaigns" status. Verify at least one email column is mapped before sending your contact audience.
4.  **Review enrichment and sync status** in the Sync panel. Your audience starts syncing automatically after you complete field mapping.
    -   If Enhanced Matching is configured, the Sync panel shows enrichment progress while personal email addresses are being found for your contacts.
    -   If Enhanced Matching encounters an error, the Sync panel shows **Enhanced Match could not be completed.**
    -   **Sync destinations** shows a status card for each connected ad platform with details from the most recent and previous sync runs. To view the full sync history, click **Sync history** at the top of this section. The Sync history panel shows past runs grouped by date — each row displays match rate, records sent, matched count, and the change in match rate since the previous run.
    -   Your audience will be available in your ad platform's campaign manager within **48 hours** of the first sync.

Once synced, your audience updates automatically as data changes in your Clay table. Contacts and accounts are added or removed based on your criteria, keeping your ad targeting aligned with your latest data.

## **Managing ad audiences**

You can view and manage all synced audiences from the `Exports` panel in your table. This view shows:

-   Sync status and history
-   Match rates for each sync
-   Total audience size
-   Last sync timestamp

To update an audience, simply modify the data in your Clay table. The audience will automatically resync based on your configured schedule.

### **How do I filter Ad Syncs by ad platform on the Ads page?**

The **Ads** page (go to `Ads` from the Clay homepage) lists the Ad Syncs in your workspace. The **Destinations** column shows which ad platforms each Ad Sync exports to, so you can see where every audience is going without opening each sync.

To show only the Ad Syncs that export to specific ad platforms:

1.  On the **Ads** page, click the **Destination** filter above the list.
2.  Select one or more ad platforms.

The list then shows every Ad Sync that exports to at least one of the platforms you selected.

### **What does "Legacy ad sync" at the start of an Ad Sync name mean?**

Ad syncs created from Audiences company and people segments before the current Ad Sync experience (legacy audience ad syncs) have been migrated to the new Ad Sync format. Migrated Ad Syncs appear in the **Ad syncs** view of the Ads page, not the **Legacy ad syncs** view, and their names start with **Legacy ad sync** followed by the original name.

-   **One-time legacy syncs** show the **Exported** status and are read-only. See [Can I change a one-time Ad Sync to always-on?](#can-i-change-a-one-time-ad-sync-to-always-on) to start syncing that audience on a schedule.
-   **Recurring legacy syncs** show the **Active** status and keep syncing automatically every 3 days, whatever schedule the legacy sync originally had.
-   **Table ads** (Ad Sync tables built directly from a Clay table) are not affected by this migration.

## How Clay reports match rates

On each destination card, a label such as **Google match rate** identifies the platform's matching metric. **Match rate** is the label Clay uses for estimates based on how many records were sent.

| Destination | How the rate is calculated |
| --- | --- |
| LinkedIn Ads | LinkedIn reports its matched count divided by its input record count. The card also shows **Matched count** when available. |
| Google Ads | Clay uses Google's reported match rate. |
| Vibe.co Ads | Clay divides the matched reach Vibe.co reports by the number of profiles Vibe.co resolved. The card labels this **Vibe.co match rate**. |
| Meta Ads | Clay divides the midpoint of Meta's reported audience size range by the number of records sent. |
| Reddit Ads | Clay divides the midpoint of Reddit's reported audience size range by the number of records sent. |
| Bing Ads | Clay divides the larger available value for Search or Network audience size by the number of records sent. |

The card shows the denominator for Clay's estimates as **People sent** or **Companies sent**. Records filtered out before upload are excluded from that count.

While a destination is **Building**, the card shows a dash for match rate. Once a rate is available, it reflects Clay's most recent check. It can differ from the current figure in your ad platform and may change after the destination shows **Ready**.

## **Glossary**

-   **Match rate** — The percent of contacts or accounts your ad platform can match to real users. Personal emails usually improve match rates (often ~40–60%+ on Meta and up to ~95% on LinkedIn).
-   **Ad audience** — A list of contacts or accounts synced from Clay to an ad platform for use in campaigns. Audiences can be used for targeting (showing ads to people on the list) or exclusion (preventing ads from reaching people on the list).
-   **Exclusion list** — An ad audience configured to prevent a group of people from seeing your ads. Common exclusion lists include existing customers, current employees, or open pipeline opportunities — helping eliminate wasted ad spend.
-   **Hashed email** — A privacy-safe version of an email address encrypted using a one-way algorithm (SHA-256) before being sent to an ad platform. Ad platforms use hashed emails to match contacts without ever seeing the raw address. Clay's `Hashed Email for Ads` waterfall finds and hashes personal emails automatically to maximize match rates.
-   **Audience sync** — The process of sending a Clay table's contacts or accounts to an ad platform and keeping them continuously updated. When rows are added or removed from your Clay table, the synced audience updates accordingly — no manual re-exports needed.

## Meta system user token authentication

For production Clay Ads workflows syncing to Meta, we recommend using a system user token instead of OAuth. System user tokens provide indefinite access and don't require manual renewal every 60 days.

### Creating a system user token

To create a new system user token, you first need to create an app:

1.  Open your [Meta Business account](https://business.facebook.com/) and navigate to `Business Settings` > `Accounts` > `Apps`. Click `Add`.
2.  Choose `Create a new app ID`.
3.  Name your app.
4.  Select the use case as `Other`.
5.  Set the app type to `Business`.
6.  Click `Create app`.
7.  Ensure the app has `Ads Management Standard Access` permissions. You can find this setting in `App Review` > `Permissions and Features`.
8.  Navigate to `Business Settings` > `Users` > `System users` and add a new system user with `Admin` access.
9.  Use the `Add assets` button to assign both the app you created and the ad account that you want to create audiences for to the system user. Be sure to give both the app and the ad account `Full Control`, not `Partial Access`.
10.  Once the system user is created and assets are assigned, select `Generate token`.
     -   Choose the app you created to generate the token.
     -   Select the expiration policy for the token (we recommend `Never expire`).
     -   Ensure the `ads_management` permission is selected.
     -   Click `Generate token`.
11.  Copy the generated token immediately — Meta won't store it, so consider saving it in a secure password vault.
12.  In Clay, when connecting your Meta account for ad syncs, select `Use system user token` as the authentication method and paste your token.

### Why use a system user token?

-   No manual renewal — OAuth tokens expire every 60 days and require re-authentication. System user tokens can be set to never expire.
-   Production reliability — Avoid sync failures from expired tokens in automated workflows.
-   Team access — System users aren't tied to individual employee accounts, so access persists even if team members leave.

For more details on Meta system user setup, see [Meta's system user documentation](https://www.facebook.com/business/help/503306463479099).

## Google Ads OAuth authentication

Google Ads audience syncing is currently in **closed beta** — contact [Clay support](https://www.clay.com/contact) to request access.

When you connect your Google Ads account, Clay requests the following two OAuth permissions:

-   **`https://www.googleapis.com/auth/adwords`** — the standard Google Ads API scope
-   **`https://www.googleapis.com/auth/datamanager`** — Google's Data Manager API scope

**For security teams:** The `adwords` scope grants read/write access to the connected Google Ads account. It is the only scope Google's Ads API offers — Google does not provide narrower alternatives for the Ads API, even though Clay only uses the access to manage audience lists. Clay sends contact identity data (personal email or SHA-256 hashed email, phone number, first name, last name, country code, and postal code) to create, update, or remove Customer Match audience lists. The integration does not access campaign performance data, modify bids or budgets, or create or change any ads.

Access control is enforced at the Google Ads account level — the person connecting must have appropriate permissions on the ad account they link.

## **FAQs**

### **What is the difference between Ad sync and Legacy ad sync?**

**Ad sync** uses a segment from Audiences — a People list or Company list — as its source. Ad sync is available on Growth and Enterprise plans and is the recommended option for new campaigns. Your audience stays up to date automatically as contacts enter or leave the segment.

**Legacy ad sync** uses a Clay table directly as its source. This is an older workflow that is being deprecated: existing legacy syncs remain active and visible, but creating new table-based ad syncs is no longer supported. Legacy ad syncs show a deprecation notice in the Ads dashboard.

If you have an existing legacy ad sync you want to modernize, import the table into Audiences, create a People or Company list from it, then set up a new Ad sync from that segment.

### **What platforms are supported?**

Clay currently supports syncing ad audiences to **LinkedIn**, **Meta**, **Google Ads**, **Bing Ads**, **Reddit Ads**, and **Vibe.co**.

Note that data source restrictions apply depending on the platform — see [Why are some contacts excluded when I set up an ad sync?](#why-are-some-contacts-excluded-when-i-set-up-an-ad-sync) below for details.

### **Why don't I see Reddit Ads (or Bing Ads) as an option on my table ad sync?**

Reddit Ads and Bing Ads are available when you create an ad sync from an Audiences segment on the **Ads** page. The legacy Table ads panel shows a deprecation banner.

To send your contacts to Reddit Ads or Bing Ads:

1.  Go to **Ads** from the Clay homepage, click `Create`, and select **People** (not **Table**, which is marked **Deprecated** and creates a legacy Table ads sync).
2.  Pick the Audiences People segment that holds your contacts. There is no one-click migration from Table ads — you set up the new Ad Sync yourself. The "watch this video" link in the Table ads banner walks through the switch.
3.  Add **Reddit Ads** or **Bing Ads** as a destination and connect your account.

Reddit Ads and Bing Ads support People (contact-level) audiences only — they won't appear as destinations for a Companies segment.

### **Why are some contacts excluded when I set up an ad sync?**

When you create an ad sync, you may see an **Ad sync segment filters** panel showing a breakdown of your audience segment size, excluded contacts, and syncable contacts. Some contacts are automatically filtered out based on the platform you're syncing to and where their data originally came from.

**What "US Origin" means:** A contact is classified as US-origin when their country value is the United States. This classification applies specifically to contacts sourced from Clay's company and people search (CPJ data).

**Why contacts get excluded:**

-   **LinkedIn and Meta:** Contacts sourced from Clay's company/people search (CPJ) are restricted to US-origin contacts only. Non-US CPJ contacts are automatically filtered out.
-   **Google Ads and Bing Ads:** Contacts sourced from Clay's company/people search (CPJ) or any other third-party data source are excluded entirely, regardless of country. Only contacts sourced from your own CRM (Salesforce, HubSpot) or data warehouse are eligible for Google Ads and Bing Ads syncs.

These restrictions exist for compliance reasons, as third-party sourced contact data is subject to usage limitations under each ad platform's terms of service.

**Why the filters are locked:** The filters remain applied to your segment for as long as an ad sync is active. This prevents credits from being spent enriching contacts that would be excluded from the sync anyway.

For a full explanation of how Clay applies geographic and platform-level compliance rules — including what to do when you need to target non-US audiences — see [Clay Ads compliance best practices](https://university.clay.com/docs/clay-ads-compliance-best-practices).

### **Is this feature available on all plans?**

Ad Syncs from Audiences segments are available on **Growth** and **Enterprise**. Both plans support unlimited segment-based ad syncs, with one ad sync per segment.

Each record exported or synced consumes 1 action. Data credits apply for any enrichments used in the table to build the audience.

### **What are the limitations?**

The 50,000 row limit applies to ad audiences exported from tables. For larger audiences, create multiple tables and attach multiple audiences to your campaigns in the ad platform.

Audiences ad syncs send at most 300,000 records per sync to LinkedIn Ads and at most 1,000,000 records per sync to Meta Ads, Google Ads, Bing Ads, Reddit Ads, and Vibe.co. See [Why does my ad sync fail with "The segment is too large to upload"?](#why-does-my-ad-sync-fail-with-the-segment-is-too-large-to-upload).

Each audience segment supports only one ad sync, and a finished ad sync still counts — including a one-time sync that shows **Exported**. If you try to create a new ad sync from a segment that already has one, Clay opens the existing ad sync instead of creating a second one. To replace a finished one-time ad sync with one that keeps updating, delete the existing ad sync first, then create the new ad sync from the same segment. To sync the same audience to a different ad platform, duplicate the segment (select **Duplicate** from the segment's menu) and create a new ad sync from the duplicated segment.

Company (account-level) segments are supported by LinkedIn only. Meta, Google Ads, Bing Ads, Reddit Ads, and Vibe.co support People (contact-level) segments only. To run campaigns on those platforms targeting contacts at your company accounts, use **Find people from this list** on your Companies segment to build a People segment, then create an ad sync from that People segment.

### **Why don't I see Google Ads (or other platforms) as an option when creating an ad sync from my Companies segment?**

Only LinkedIn supports Company (account-level) segments. Meta, Google Ads, Bing Ads, Reddit Ads, and Vibe.co support People (contact-level) segments only — those platforms do not offer account-level targeting.

When you open the ad sync setup from a Companies segment, only the LinkedIn option appears as an available destination. To use any other platform, create an ad sync from a People segment instead.

To target contacts at your company accounts on those platforms, use **Find people from this list** on your Companies segment to build a corresponding People segment, then sync the People segment to the ad platform of your choice.

### **Can I edit the field mapping after setting up an Ad Sync?**

You can edit field mapping on an **Always-on** Ad Sync if you have permission to manage ads.

1. Open the sync from **Ads**. If it is running, click **Pause to edit**. An always-on sync that is **Paused** is already editable. If it shows **Failed**, [start from Setup](#how-do-i-restart-a-failed-ad-sync).
2. Open **Match** and update the mapped fields.
3. Click **Continue** and confirm **Enrich and sync** if Enhanced Matching is enabled. Otherwise, click **Sync**. This runs the sync with your updated mapping and resumes its schedule.

A one-time sync that shows **Exported** is read-only. To use different mapping after an export, duplicate the source segment and create a new sync from the copy. To reuse the original segment, [delete the old sync](#can-i-permanently-delete-an-ad-sync) before creating the replacement.

### **Can I pause or edit a recurring Ad Sync?**

Yes. You can pause a recurring Ad Sync and resume it later — or edit its name and schedule — without deleting and rebuilding it.

To pause or resume a sync, go to the **Ads** homepage, find your sync, and click the **⋮** (three-dot) menu next to it. Select **Pause** to stop future runs; select **Resume** when you're ready to restart. While paused, no enrichment or syncing runs. Existing audience members are not removed from the ad platform while a sync is paused.

To edit a sync's name or schedule, select **Edit** in the same **⋮** menu.

**Note:** Completed one-time syncs cannot be paused or edited. To change field mapping on an always-on sync, open it and follow the [field mapping steps](#can-i-edit-the-field-mapping-after-setting-up-an-ad-sync).

### **Can I permanently delete an Ad Sync?**

Yes. Workspace admins can permanently delete an Ad Sync from the **Ads** homepage by clicking the **⋮** (three-dot) menu next to a sync and selecting **Delete**. Deleting permanently stops all enrichment and syncing and cannot be undone — there is no way to restore a deleted Ad Sync.

Deleting an ad sync does **not** delete the underlying audience segment — your segment and its contacts remain intact. You can create a new Ad Sync from the same segment at any time.

Deleting an Ad Sync also does not delete the audiences Clay already created in your ad platforms — those audiences stay in your ad accounts but stop updating. When you create a new Ad Sync from the same segment, Clay creates a new audience in each destination on the new sync's first run. After the new Ad Sync has run, update your campaigns to target the new audience in each ad platform.

**Note:** Deleting an Audiences segment that is the source for an Ad Sync will automatically delete the associated Ad Sync as well.

### **Can I add another ad platform to an existing Ad Sync?**

Yes — you can change the destinations on an existing Ad Sync using **Pause to edit**. Open the sync and click **Pause to edit**. To add a platform, add it under **Sync destinations**. To remove a destination, click **...** on its card and choose **Remove**. Then continue to **Enrich and sync**.

**Pause to edit** is available when a sync is active, processing, or in a warning state. A **Paused** Ad Sync is already editable. For a **Failed** sync, [start from Setup](#how-do-i-restart-a-failed-ad-sync). A one-time sync that shows **Exported** is read-only. To add a destination after a one-time export, [delete the existing sync](#can-i-permanently-delete-an-ad-sync) and create a new Ad Sync from the same segment with all the destinations you want. See [Will I be charged again if I deactivate and recreate an Ad Sync?](#will-i-be-charged-again-if-i-deactivate-and-recreate-an-ad-sync) for credit implications.

**Notes:**

-   To replace the only destination on an editable Ad Sync, remove the old destination, then add the replacement under **Sync destinations**. You need at least one destination before you can continue.
-   When you remove a destination, the audience already built in that ad account stays there, but Clay stops updating it. Adding the same ad account back later creates a new audience.
-   Google Ads and Bing Ads are only available for audiences sourced from first-party data (your own CRM or data warehouse). If your audience includes contacts from Clay's company/people search data, Google Ads and Bing Ads will not be available as destination options. See [Why are some contacts excluded when I set up an ad sync?](#why-are-some-contacts-excluded-when-i-set-up-an-ad-sync) for details.

### **Can I change a one-time Ad Sync to always-on?**

No. You choose an Ad Sync's schedule (**Always-on** or **One-time**) in the **Schedule** section when you set up the sync. An always-on Ad Sync re-syncs your segment on a regular interval; the Ads page lists it as **Always-on** in the **Schedule** column. When a one-time Ad Sync finishes, its status changes to **Exported** on the Ads page (always-on syncs show **Active** instead). An exported Ad Sync is read-only: you can't change its schedule, add destinations, or edit its settings, and **Pause to edit** is not available.

To keep an audience updating on a schedule, create a new Ad Sync with **Always-on** selected and include every destination you want — including any destination the exported one-time sync already sent to, such as Meta. Because each audience segment supports only one Ad Sync, use one of these options:

1.  **Delete and recreate:** Delete the exported Ad Sync, then create a new Ad Sync from the same segment. Deletion is permanent, but it does not affect your segment or its contacts. If you used Enhanced Match, contacts that were already enriched are not enriched again — see [Will I be charged again if I deactivate and recreate an Ad Sync?](#will-i-be-charged-again-if-i-deactivate-and-recreate-an-ad-sync).
2.  **Duplicate the segment:** Keep the exported Ad Sync, select **Duplicate** from the segment's menu, then create the new always-on Ad Sync from the duplicated segment.

### **Will I be charged again if I deactivate and recreate an Ad Sync?**

If you used Enhanced Match, no additional data credits are charged for contacts that were already enriched. Clay stores the hashed email results on your audience records and automatically skips re-enriching records that already have that data when you create a new sync from the same source. Contacts that have not been enriched yet will be processed as normal.

For costs related to the export itself, see [How much does it cost to sync audiences?](#how-much-does-it-cost-to-sync-audiences).

### **How do I migrate from a table-based ad sync to an audience-based sync?**

The migration path depends on what type of ad sync you currently have:

**If your ad sync was connected to an Audiences segment (not a Table Ad):** The Clay team is migrating these syncs to the updated system automatically — no action is required. After migration, migrated syncs may appear under a **Legacy ad sync** label in the **Ads** homepage. If anything looks unexpected with a specific migrated sync, contact [Clay support](https://www.clay.com/contact).

**If your ad sync was created directly from a Clay table (a Table Ad):** You'll need to migrate manually. Creating a new ad sync creates a new audience object on the ad platform side, so you'll need to update any campaigns pointing at the old audience once the new one is live.

1.  **Bring your table records into Audiences.** In Audiences, add your Clay table as a data source to import those records into your People or Companies Audience. Alternatively, add an `Upsert Audiences Record` action column in your Clay table to push records into an existing Audience directly.
2.  **Create an audience segment.** Once the records are in your Audience, create a segment for the contacts or companies you want to target.
3.  **Create a new ad sync from the segment.** Go to **Ads** → **New Ad Sync**, select your Audiences segment as the source, choose the same connected ad account, and step through the **Setup → Match → Sync** wizard to configure field mapping and Enhanced Match.
4.  **Update your ad campaigns.** After the new audience syncs and becomes active on the ad platform (within 48 hours), update your campaigns to point to the new audience.

**Will I be charged for Enhanced Match enrichment again?** No — Clay stores Enhanced Match results on your Audience records. Contacts that were already enriched are automatically skipped when you create a new sync from the same source. See [Will I be charged again if I deactivate and recreate an Ad Sync?](#will-i-be-charged-again-if-i-deactivate-and-recreate-an-ad-sync) for details.

### **How long does it take for audiences to be created?**

After sending your audience to the professional network or Meta, it will be created within **48 hours** (typically 1-2 days). A company (account-level) Ad Sync takes longer — it can take more than three days to build. Plan accordingly when launching time-sensitive campaigns.

### **Does my LinkedIn Ads ad sync re-upload the full list on every run?**

By default, yes. Each run of a LinkedIn Ads ad sync re-uploads the full company or contact list to LinkedIn Ads, and the platform reprocesses the whole audience from that upload.

**Incremental LinkedIn Ads syncs (beta):** Clay can instead send LinkedIn only the additions and removals since the last run, so the audience doesn't have to be rebuilt from the full list each time. Incremental syncs work for both Companies and People ad syncs for LinkedIn Ads. This feature is currently in beta and is enabled per workspace — contact [Clay support](https://www.clay.com/contact) to request access.

Incremental syncing only applies to LinkedIn ad syncs created after the feature is enabled for your workspace **and** your LinkedIn Ads connection has been reconnected. Existing LinkedIn Ads ad syncs keep running as before and re-upload the full list on each run.

To move an existing LinkedIn Ads audience to incremental syncs once the feature is enabled for your workspace:

1.  Go to **Settings → Connections**, find your LinkedIn Ads connection, click the **⋯** menu next to it, and select **Reconnect**. Approve the new permissions the platform requests.
2.  Because each audience segment supports only one ad sync, select **Duplicate** from the source segment's menu.
3.  Create a new LinkedIn Ads sync from the duplicated segment. Under **Sync type**, select **Recurring** so the audience keeps updating.
4.  Allow up to **48 hours** for the new audience to be created on LinkedIn Ads. After that, each recurring run sends only the companies or contacts that were added to or removed from the segment.
5.  Once the new audience is ready in the LinkedIn's campaign manager, switch your campaigns to it, then retire the old audience. Keep the old audience attached to your campaigns until the new one is ready.

### **Why does my LinkedIn Ads ad sync say "Expected completion" is days away?**

The **Expected completion** date on a sync destination card is a fixed, conservative estimate. It is not a forecast for your specific list. Clay calculates it by adding a set processing window to the time the sync run started. The window depends on the ad platform:

| Ad platform | Expected completion shown |
| --- | --- |
| LinkedIn Ads | 120 hours (5 days) after the sync run starts |
| Meta, Google Ads, Reddit Ads, Vibe.co | 72 hours (3 days) after the sync run starts |
| Bing Ads | 144 hours (6 days) after the sync run starts |

For example, a LinkedIn Ads ad sync that starts on Nov 4 at 12:17 PM shows an **Expected completion** of Nov 9 at 12:17 PM. LinkedIn Ads usually finishes processing an audience much sooner, typically within **48 hours**, so your audience is often ready well before the date shown.

While LinkedIn Ads is processing your audience, the sync destination card shows the **Building** status, and the match rate and audience size fields on the card show "—". This is expected. The platform only reports these numbers once the audience is ready. Hovering over the info icon next to the audience size shows "The audience size will be determined once the synced audience is ready." **People sent** shows how many contacts Clay has already sent to the platform.

You don't need to do anything while an ad sync shows **Building**. Clay checks LinkedIn Ads for an update every 30 minutes and updates the status, match rate, and audience size automatically once processing finishes. If the platform still hasn't reported results for a People (contact-level) sync after 5 days, the sync shows a **Timed out** status — see [Why does my LinkedIn Ads sync show a "Timed out" status?](#why-does-my-linkedin-ads-sync-show-a-timed-out-status).

### **Why should I use personal emails instead of work emails?**

Personal emails give much higher match rates because most people sign up for Meta and Google using personal email addresses (Gmail, Yahoo, Outlook) rather than their work address. When building your audience, pass all available signals — ad platforms try to match on each signal independently, so more data typically improves your overall match rate. The general priority order is:

1.  **Personal email** — highest match rate
2.  **Phone number** — very high match rate when available
3.  **First name + Last name + Country** — supplemental
4.  **Work email** — use as a fallback

**Google Ads name matching needs a zip code.** For Google Ads, Clay sends a name-based identifier for a contact only when first name, last name, country, and zip code are all mapped and filled in for that contact. If any of the four is missing, Clay skips the name-based identifier for that contact, and Google can still match the contact on email or phone number if those are mapped.

To find personal emails for your contacts, use the `Personal Email` waterfall or the `Hashed Email for Ads` waterfall in a regular Clay table before syncing.

### **How does the `Hashed Email for Ads` waterfall work?**

The `Hashed Email for Ads` waterfall uses professional profile URL as the primary input (some providers also accept work email or other identifiers) to find and return a SHA-256 hashed personal email for each contact. The input is not what gets hashed — it is used only to identify the person and look up their personal email, which is then hashed.

If the waterfall prompts for work email as input, that is normal. One or more providers in the waterfall will use the work email to look up the contact and retrieve their personal email for hashing. Providing work email as input does not cause the work email itself to be hashed, and your match rates are not affected.

The waterfall queries multiple providers and returns a **single hashed email** per contact from the first provider that finds a result.

### **When should I use Enhanced Match vs the `Hashed Email for Ads` waterfall?**

For contacts feeding into an ongoing ad campaign, use **Enhanced Match** via the Audiences Ads sync setup. Enhanced Match automatically queries multiple data providers to find and hash personal emails, sending up to three hashed emails per contact to the ad platform — more identifiers per contact improves match rates compared to a single-email approach. Clay stores the results on your audience records between syncs, so you are not re-enriching the same contacts on every run. Enhanced Match also scales beyond the 50,000-row limit that applies to Clay tables, because it runs within Audiences directly. It is available on Growth and Enterprise plans and is configured during the Audiences → Ads sync setup — it is not available as a standalone enrichment in a Clay table.

Use the `Hashed Email for Ads` waterfall (or individual providers such as Vector or ContactLevel) in a Clay table when:

-   You need a one-off hashed email enrichment.
-   You need hashed emails outside of an Audiences Ads sync — for example, to pass to another platform or workflow — since Enhanced Match is only accessible within the Audiences Ads sync setup.

The table waterfall returns a **single hashed email** per contact from the first provider that finds a result, which provides fewer matching identifiers per contact than Enhanced Match.

### **Can I change the Enhanced Matching tier after saving it?**

The **Good match rates** or **Best match rates** tier locks when Clay saves the enrichment settings in **Match**. To switch tiers after that, create a new Ad Sync.

If you originally chose **None**, you can choose a tier later on an editable sync. For a running always-on sync, click **Pause to edit** before opening **Match**. See [which Ad Syncs are editable](#can-i-edit-the-field-mapping-after-setting-up-an-ad-sync).

### **What if my contacts don't have work emails? Can I still use the Personal Email waterfall?**

Yes. Not all providers in the Personal Email waterfall require a work email as input. Many providers — including Forager, Wiza, Limadata, ContactOut, and Aviato — can look up personal emails using only a LinkedIn profile URL, with no work email needed.

Clay's Quick Setup shows all available input fields for the waterfall (including Work Email) to simplify mapping, but each provider uses only the inputs it accepts and ignores the rest. If you map a LinkedIn URL column and leave Work Email empty, providers that accept only LinkedIn URL will still run and find results.

To see exactly what each provider requires: open the waterfall setup panel, click **Full configuration**, and expand each provider in the **Waterfall sequence** section.

### **Do audiences automatically update?**

Yes. Once synced, your audiences automatically update as data changes in your Clay table. New rows that match your criteria are added, and rows that no longer match are removed. This keeps your ad targeting aligned with your latest data without manual updates.

For always-on Ad Syncs, Clay sets the update interval automatically based on the segment type and your destinations — you can't choose a custom interval:

-   **Companies segment syncs** (account-level syncs, supported by LinkedIn Ads only) update every 7 days.
-   **People segment syncs** update every 3 days by default, or every 7 days when Bing Ads is one of your destinations.

The **Always-on** option in the Ad Sync's **Schedule** section shows the interval that applies — for example, `re-sync your segment every 7 days` for a Companies segment sync. A People segment sent to LinkedIn Ads and Meta re-syncs every 3 days, even if you add data to the segment more often.

### **Can I see which contacts matched?**

No, LinkedIn and Meta don't provide contact-level match visibility for privacy reasons. However, Clay shows aggregate match rates and total audience size after each sync.

### **How do I export the contacts in my ad sync to CSV?**

To download the contacts in an ad sync of a People segment as a CSV, open the ad sync from the **Ads** page, go to the **Sync** step, and click **Download as CSV** at the top of the **Sync destinations** section. The button appears once the ad sync has at least one destination. The CSV is named after the ad sync and contains the fields mapped for the ad sync's destinations, including hashed emails when Enhanced Matching is set up — not every field in your Audience.

The **People** (or **Companies**) list shown next to the Setup, Match, and Sync steps is a read-only preview of the segment you're syncing. To download the source segment's records with other fields, or if you don't see **Download as CSV**, open the ad sync's source segment in Audiences and export it from there:

1. Open the ad sync from the **Ads** page and click **Setup** at the top of the page. This works for active syncs too — the Setup step opens in read-only mode.
2. In the **Segment** card, click the **⋮** (three-dot) menu and select **Open segment in new tab**. The segment opens in Audiences.
3. In the segment, click **Send** → **Export Action** → **Export to CSV**, choose your fields, and click **Start export**.
4. When the export finishes, click **Exports** in the left sidebar, click **…** on the export's row, and select **Download**.

**Export to CSV** supports segments with up to 100,000 records. Workspace Admins and Editors can start the export; Workspace Viewers can't. For larger segments, or for the full steps, see [How do I export an audience segment to CSV or Excel?](https://university.clay.com/docs/audiences#how-do-i-export-an-audience-segment-to-csv-or-excel) in Audiences.

### **Why does my match rate show 95%+ instead of an exact number?**

Clay displays **95%+** for match rates at or above 95% on LinkedIn Ads, Meta Ads, Reddit Ads, Bing Ads, and Vibe.co Ads. You can see this cap on destination cards and in **Sync history**. A platform can match multiple identifiers for one person, which can push the calculated rate above 100%. Google Ads displays its percentage without this cap.

### **Why is my matched count higher than the number of contacts I sent?**

This is expected on platforms that match on multiple identifiers per contact. Clay sends up to 3 hashed personal email addresses per contact (via Enhanced Matching) rather than a single email, giving the ad platform more identifiers to match against. The platform counts each matched identifier separately in its reporting — not each unique contact. A single contact with 3 matching hashed emails contributes 3 to the matched count, which is why the matched count can exceed your total contact count.

Your actual ad reach is based on the audience size (unique contacts), not the matched count. When this behavior is active, the Sync panel shows an info note explaining that matched count can exceed contacts sent.

### **Why is the number of people sent to the ad platform much lower than my segment size?**

The **People sent** (or **Records sent**) count on an ad sync's status card is the number of contacts Clay uploaded to the ad platform after checking their identifiers. It is not the total size of your audience segment. If your segment has 13,000 contacts but the card shows 410 people sent, most of the segment didn't have a usable value in the email field mapped for the ad sync.

Before an ad sync sends data, Clay checks every value in the email fields you mapped:

-   **A valid email address** is trimmed, lowercased, and hashed with SHA-256 by Clay before it's sent. You can map a plain email column; you don't need to hash it first.
-   **A 64-character SHA-256 hash** is sent as-is.
-   **Anything else is discarded.** This includes blank cells and placeholder text such as `true` or `false`, which can come from a CRM field imported into Audiences.

The ad sync only uses the fields you mapped. If the mapped hashed email field holds placeholder values, those contacts can't be matched by email, even if their audience record has a valid email address in a different field.

**How the match rate relates to people sent:** If the card shows a high match rate but a low **People sent** count, the rate may represent only a small part of your segment. See [How Clay reports match rates](#how-clay-reports-match-rates) for each destination's calculation.

**To send more of your segment:**

1.  **Map a field that holds real emails.** Plain email addresses work because Clay hashes them for you. Follow the [field mapping steps](#can-i-edit-the-field-mapping-after-setting-up-an-ad-sync) to update the sync or create a replacement for a read-only one-time sync.
2.  **Clear placeholder values from the audience field.** Use the **Upsert Audiences Record** action in a Clay table:
    1.  In Audiences, create a segment that contains only the affected contacts (for example, records where the hashed email field equals `true` or `false`).
    2.  Click `Enrich`, then click **Add enrichment table** to send the segment's records to a Clay table.
    3.  Add an **Upsert Audiences Record** column. Map a lookup identifier so Clay updates the existing record rather than creating a new one, such as the Audiences record ID, email, professional network profile URL, phone, or CRM record ID.
    4.  Map an empty column to the hashed email field you want to clear.
    5.  Turn **Ignore blank values** off. It's on by default, and while it's on, blank values are skipped instead of clearing the field.
    6.  Run the column on a few rows first and confirm the field is empty in Audiences, then run it on the rest of the table.

### **Why does my ad audience show "too small for use in campaigns"?**

Ad platforms enforce a minimum number of matched members before an audience can serve. LinkedIn requires at least 300 matched members; Meta requires at least 1,000 matched contacts. For LinkedIn syncs, Clay validates the matchable entry count before uploading — if fewer than 300 rows have valid identifiers, Clay stops the sync and does not upload to LinkedIn. You'll see **Audience failed to sync to Ad destination** in the Sync panel.

**For company audiences (LinkedIn only):** Email columns are not used to match company audiences — LinkedIn matches on company identifiers. A company row counts toward the 300-member minimum only if at least one of the following fields is mapped and populated: company name, company website (domain), or LinkedIn company page URL. If your segment has fewer than 300 companies with at least one valid identifier, the sync will fail even if your domain formatting is correct. To fix this, widen your segment so more companies flow into the sync, then sync again.

**For contact audiences:** The most common cause of falling below the minimum is that no email column was mapped — ad platforms match contacts by email, so without it the platform processes all sent records but matches 0.

A second factor: if Enhanced Matching is enabled, it uses a professional profile URL or Work Email column you designate to look up personal emails before syncing. If those input columns are not configured, Enhanced Matching cannot improve your match rate.

**To fix a contact audience:** [Update the field mapping](#can-i-edit-the-field-mapping-after-setting-up-an-ad-sync) and map at least one email column. If you're using Enhanced Matching, check its inputs as well. See [Why should I use personal emails instead of work emails?](#why-should-i-use-personal-emails-instead-of-work-emails) for help choosing which emails to map.

### **Why is my LinkedIn ad sync showing "Audience failed to sync to Ad destination"?**

This error means LinkedIn Ads rejected the upload because your segment produced fewer than 300 matchable entries after validation. The detailed error message shows the exact count your sync produced.

**This is a segment size issue, not a connection problem.** Reconnecting your LinkedIn Ads account or creating a new connection will not resolve it.

**To fix this, choose one of the following, then sync again:**

-   **Widen your segment** — add more contacts so the segment has at least 300 people with matchable identifiers.
-   **Map more identifier fields** — email is the primary identifier LinkedIn Ads uses to match contacts; ensuring an email column is mapped increases the number of matchable entries Clay can send.

Once you've addressed the segment size, follow the steps to [restart the failed sync](#how-do-i-restart-a-failed-ad-sync).

**Note:** This error is distinct from the "too small for use in campaigns" status. The "Audience failed to sync to Ad destination" error means the sync failed before LinkedIn Ads created the audience at all. For the related case where LinkedIn creates the audience but cannot activate it for ad serving, see [Why does my ad audience show "too small for use in campaigns"?](#why-does-my-ad-audience-show-too-small-for-use-in-campaigns).

### **Why is my LinkedIn company sync showing a 0% match rate?**

Open the LinkedIn destination on the sync and check the run status and **Companies sent**:

-   If the run is **Building** or **Timed out**, check the [run status guidance](#what-does-a-00-match-rate-or--mean-in-my-ad-syncs-sync-history) before interpreting the match rate.
-   If few or no companies were sent, review the mapped company identifiers in **Match**. Use the company's name, website or domain, and LinkedIn company page URL wherever you have them. Clay can extract the domain from a website URL.
-   If companies were sent and a **Ready** run still shows 0%, verify that the mapped websites and LinkedIn company page URLs belong to the companies you're trying to reach. Use [the field mapping steps](#can-i-edit-the-field-mapping-after-setting-up-an-ad-sync) to correct the mapping and run again.

**Companies sent** counts the companies Clay sent to LinkedIn. **Audience size** is LinkedIn's deduplicated member count for the matched companies.

### **Why does my LinkedIn Ads sync show a "Timed out" status?**

A **Timed out** status (yellow indicator on the destination's status card) means Clay successfully sent your audience data to the ad platform, but the platform did not finish processing it within Clay's polling window. The audience data was synced — the timeout reflects Clay stopping its wait on the platform's response, not a failure to send your contacts.

After each sync, Clay checks the ad platform every 30 minutes until the platform finishes processing or the polling window below ends:

-   **LinkedIn Ads, People (contact-level) syncs:** 5 days (120 hours)
-   **LinkedIn Ads, Companies (account-level) syncs:** 7 days (168 hours)
-   **Bing Ads:** 7 days (168 hours)
-   **Meta, Google Ads, Reddit Ads, and Vibe.co:** 3 days (72 hours)

For LinkedIn Ads syncs, if the platform reported a matched count above zero before the polling window ended, Clay marks the run as completed instead of Timed out.

When you see the Timed out status, Clay shows the message: **"Audience synced. No matches came back in time."** Check your campaign manager on the ad platform directly for the latest match rate and audience size — the platform may have processed the data without returning results to Clay in the expected window.

The **Timed out** status can appear on any ad platform, although LinkedIn Ads audiences are the most likely to time out because they can take several days to build. A **Failed** status (red indicator) is different: it means the ad platform returned an error or Clay hit an internal error during the sync.

### **How do I restart a failed Ad Sync?**

When an Ad Sync run fails, Clay shows a detailed error for the failed run and emails the person who created the Ad Sync.

1. Open the sync from **Ads** and review the error for the failed run under **Sync destinations**.
2. Fix the issue described in the error. For example, you may need to reconnect an ad account or update the source segment.
3. Go back to **Setup**, the first step of the sync. Make any needed changes as you go through setup, then continue through **Match** and **Sync** and confirm to start a new run.

A failed always-on sync is already editable. If **Setup** is read-only on a failed one-time sync, contact [Clay support](https://www.clay.com/contact) for help with that run.

**Debug a failed Ad Sync with the global agent:** In workspaces that have Clay's global agent (Beta), the alert for a failed Ad Sync run also shows a **Debug with agent** button. Clicking **Debug with agent** starts a new global agent conversation with the ad platform's error details, the Ad Sync ID, and the run ID already in the prompt, so you can ask what the ad platform rejected and how to fix it before you restart the sync. If you don't see the button, your workspace or role doesn't have the global agent yet. See [Clay (global agent)](https://university.clay.com/docs/global-agent) for availability.

### **What does a 0.0% match rate or "—" mean in my ad sync's Sync history?**

In an Ad Sync's **Sync history** panel, each run shows a colored status dot plus **Match rate** and **Audience size** values. A 0.0% match rate does not always mean your contacts failed to match — check the run's status dot to tell an in-progress or timed-out sync apart from a real match result:

-   **Blue dot, "—" for match rate and audience size:** the run is still building. The ad platform hasn't finished processing your audience yet, so Clay doesn't show a match rate. LinkedIn Ads audiences can stay in this state for several days.
-   **Orange dot (Timed out):** the platform didn't finish processing within Clay's polling window, so the match rate and audience size shown (including 0.0% and 0, or "—" if no data came back) may not be final. Check your campaign manager on the ad platform for the current numbers. See [Why does my LinkedIn Ads sync show a "Timed out" status?](#why-does-my-linkedin-ads-sync-show-a-timed-out-status) for the polling window on each platform.
-   **Green dot (Ready):** the sync completed and match rate and audience size are available when the platform has provided the data Clay needs to display them. A completed run can still be below the platform's minimum audience size for serving ads — see [Why does my ad audience show "too small for use in campaigns"?](#why-does-my-ad-audience-show-too-small-for-use-in-campaigns)
-   **Red dot (Failed):** the platform returned an error or the sync hit an internal error. See [how to review the error and restart the sync](#how-do-i-restart-a-failed-ad-sync).

"—" means no value is available for that run — either the run is still building or the platform never returned a value. A 0 or 0.0% value means the available data produced a zero result.

### **Why does my ad sync fail with "The segment is too large to upload"?**

An Audiences ad sync destination shows **Failed** with the message **"The segment is too large to upload. Narrow the segment before your next sync."** when the ad platform rejects Clay's upload file as too large. Other destinations on the same ad sync can still succeed. For example, a segment can sync to Meta Ads and fail on the professional network.

-   **Records sent per sync:** Clay sends at most **300,000** records per sync to LinkedIn Ads. Meta Ads, Google Ads, Bing Ads, Reddit Ads, and Vibe.co are capped at **1,000,000** records per sync.
-   **Why a LinkedIn Ads sync can fail with fewer than 300,000 contacts:** Clay sends more than one identifier for each contact (such as email addresses and first and last name), so the upload file can hold more identifiers than contacts. LinkedIn Ads can reject that file even when the segment has fewer than 300,000 contacts. For example, a segment of about 237,000 contacts can sync to Meta Ads and still fail on LinkedIn Ads.
-   **This failure isn't retried automatically.** Narrow or split the segment before the next sync.

**To fix the error, split the segment and sync each part separately:**

1.  Open the segment in Audiences and add a filter that keeps roughly half of the contacts (for example, by country or by company size). Save it as a new segment.
2.  Create a second segment with the opposite filter so it covers the remaining contacts.
3.  Create an ad sync from each segment to the same LinkedIn Ads account. Each audience segment supports only one ad sync.
4.  In LinkedIn's campaign manager, add both matched audiences to your campaign.

### **Why am I getting a 403 error when I click Continue on an ad sync?**

A 403 error when clicking **Continue** means Clay blocked the save before ever contacting the ad platform. When you click **Continue**, Clay checks whether the current user has permission to use every connection linked to the sync. If any connection is private — not shared with the workspace or with you individually — the entire save is rejected, even if you are a workspace admin.

**If you see "Failed to save ad sync":** This is a generic save error. If the error details show a 403 or identify a connection you can't access, check the connection sharing settings below.

**Being a workspace admin does not automatically grant permission to use private connections.** Admin role lets you manage connections (change who they're shared with), but it does not give you permission to use connections you don't own unless they have been explicitly shared with you.

**Option 1: Share the connection (can be done by a workspace admin or the connection's creator)**

1. Go to **Settings → Connections**.
2. Find the connection used by the ad sync (for example, your Google Ads or LinkedIn connection).
3. Under access settings, change it to **Anyone in the workspace**, or add the relevant user under **Specific people and groups**.
4. Click **Save**.
5. Return to the ad sync and click **Continue**.

**Option 2: Have the connection's creator continue the sync**

Ask the person who originally connected the ad account to open the ad sync and click **Continue** themselves.

**If the ad sync has multiple destinations (for example, Google Ads, LinkedIn, and Meta):** Clay checks every connection on the sync, not just one. If the error persists after sharing one connection, check each destination's connection in **Settings → Connections** and share any that are still private.

### **Why is my Google Ads audience sync showing a "Failed to update audience" error?**

This error typically means Google's API rejected the request. The most common cause is that **Customer Match** is not enabled on your Google Ads account. Clay creates and updates contact lists using Google's Customer Match API — if Customer Match is disabled or not yet approved for your account, the sync cannot proceed.

**To verify Customer Match is enabled:**
In your Google Ads account, go to **Tools & Settings → Audience Manager**. If Customer Match is not available there, contact your Google account manager or Google Ads support to request access before retrying the sync.

**If Customer Match is enabled and the error still appears:**
Reauthenticate your Google Ads connection in Clay: disconnect the Google Ads account in your Clay connections settings, reconnect it via OAuth, then run the sync again.

### **Why do Search and Display show a smaller audience size than my overall Google Ads match rate?**

Google reports two different measurements in your Clay Ads sync results:

-   **Match rate** — the percentage of the email hashes you sent that Google matched to any Google Account. A 30% match rate means Google identified 30% of your contacts as real Google users.
-   **Search and Display audience size** — the subset of matched contacts who are eligible to receive ads on that specific inventory type. To count toward Search or Display, a user must be opted into personalized ads on that network and meet Google's minimum campaign requirements.

This means a 30% overall match rate can coexist with a Search or Display audience size of 0 — if none of the matched contacts meet the eligibility requirements for those networks at the time of matching. This is expected behavior from Google's Customer Match API, not an indication that your sync failed.

**Search and Display often show 0 right after a Google Ads sync finishes, even when the Google Ads card shows Ready and a match rate.** Google can report the upload as complete before it calculates the Search and Display counts, so those numbers can take a day or two to appear. You don't need to re-run the sync. After each sync, Clay checks Google for updated results every 30 minutes for up to 72 hours and updates the Search and Display counts on the Google Ads card as Google reports them. The check icon next to Search or Display means Google has marked the audience as eligible for that network. An X icon means it isn't eligible.

Clay doesn't publish a typical range for Search and Display counts. They depend on how many of your matched contacts are signed in to Google and have opted into personalized ads on each network, which Google controls. These counts are always a subset of your matched contacts.

If Search and Display remain at 0 after 48 hours, check the audience status in your Google Ads account under **Tools & Settings → Audience Manager**. See [Why is my Google Ads audience sync showing a "Failed to update audience" error?](#why-is-my-google-ads-audience-sync-showing-a-failed-to-update-audience-error) if the sync itself shows an error.

### **How do I connect my LinkedIn, Meta, or Google Ads account?**

When you create your first ad audience, you'll be prompted to authenticate with LinkedIn Campaign Manager, Meta Business Manager, or your Google Ads account via OAuth. Make sure you have admin access to the ad account you want to use. Note that Google Ads syncing is currently in closed beta — contact [Clay support](https://www.clay.com/contact) to request access.

### **Why do I see "Access blocked: Your institution's admin needs to review Clay" when connecting Google Ads?**

If you see **"Access blocked: Your institution's admin needs to review Clay"** with **Error 400: access_not_configured** (or a similar "This app is blocked" page) when connecting your Google Ads account to Clay, the message comes from Google, not Clay. Your company's Google Workspace settings block third-party apps until a Google Workspace admin at your company approves them, and Clay hasn't been approved yet. This is why Google Ads can fail to connect even when your other ad platforms, such as Meta, connect without issues — the restriction only applies to apps that access your company's Google accounts.

**Where the "Request Access" request goes:** Clicking **Request Access** on Google's error page sends the request to your own company's Google Workspace admin, not to Clay. Clay support can't approve it on your behalf.

**To fix this, your Google Workspace admin needs to add Clay as a trusted app:**

1.  In the [Google Workspace Admin Panel](https://admin.google.com/), go to `Security` → `API Controls` → `App Access Control`.
2.  Click `Configure new app`.
3.  Search for `Clay` and select it from the results.
4.  Choose which org units should have access, then click `Continue`.
5.  Select `Trusted` under **Access to Google Data** and click `Continue`. Choose `Trusted`, not `Limited` — Google Ads connections can stay blocked when Clay is configured with `Limited` access, even if the Google Ads scope (`https://www.googleapis.com/auth/adwords`) is allowed.
6.  Review the summary and click `Finish`.

**Note:** Changes in Google Admin can take up to 24 hours to apply. Once your admin has approved Clay, return to Clay and connect your Google Ads account again — the Google sign-in should complete and return you to Clay. If you still see an error after that, contact [Clay support](https://www.clay.com/contact) with a screenshot of the error.
For the professional network specifically: the connecting user needs **Account Manager** access or higher on the Campaign Manager ad account. No IP whitelisting or additional network configuration is required — the connection is OAuth only.

### **Why do I see "Need admin approval" when connecting my Bing Ads account?**

When you connect Bing Ads (Microsoft Advertising) to Clay, you sign in through Microsoft. If Microsoft shows a **Need admin approval** screen saying Clay "needs permission to access resources in your organization that only an admin can grant," the block comes from Microsoft, not Clay. When you sign in with your work email, Microsoft checks your company's Microsoft Entra ID (formerly Azure AD) directory, and that directory is set to require an IT admin to approve third-party apps before employees can connect them. Your company can have an Entra ID directory even if you use Gmail rather than Outlook. Companies that use Microsoft services such as Microsoft Advertising or Azure with work emails typically have one.

A **Super Admin** role in Microsoft Advertising, or an admin role in your Clay workspace, does not count as approval. Only an admin for your company's Microsoft Entra ID directory, usually your IT team, can approve Clay.

To connect your Bing Ads account, ask your Microsoft admin to approve Clay in one of these ways:

-   **During sign-in:** Start the Bing Ads connection in Clay again. On the **Need admin approval** screen, click **Have an admin account? Sign in with that account** and have your admin sign in. Your admin reviews the permissions, checks **Consent on behalf of your organization**, and clicks **Accept**.
-   **From the Microsoft Entra admin center:** Your admin goes to [entra.microsoft.com](https://entra.microsoft.com), opens **Enterprise applications**, and searches for **Clay**. In **Permissions**, they click **Grant admin consent** and accept. In **Properties**, they make sure **Enabled for users to sign in** is set to **Yes**. If **Assignment required** is set to **Yes**, they add your account under **Users and groups**.

Once Clay is approved, connect Bing Ads in Clay again. Clay asks for your Bing Ads **developer token** (the **Bing Developer Token** field) before it opens Microsoft sign-in. You can find the token in Microsoft Advertising under developer settings. If you still see **Need admin approval** after your admin has approved Clay, contact [Clay support](https://www.clay.com/contact) and include a screenshot.

### **Why did I receive an email saying my Meta account will disconnect soon?**

This is expected behavior. Meta enforces a 60-day expiry on OAuth tokens — when you connect your Meta account to Clay using "Sign in with Facebook," the connection stays active for 60 days before it needs to be renewed. Clay sends a warning email 7 days before the connection expires, another 1 day before, and a final email once it has expired, so you can take action before any Ad Syncs are interrupted.

**Who receives the Meta connection expiry email:** the person who connected the account in Clay, the creator of each recurring Ad Sync that uses the connection and isn't paused or failed, and the creator of each scheduled or syncing ad audience that uses it. People who are no longer members of the workspace don't receive the emails. If you created an Ad Sync on a Meta connection that a teammate set up, you may receive this email even though you didn't connect the account yourself.

**To resolve this, you have two options:**

-   **Reconnect your Meta account** — go to your Meta connections in Clay and click to reconnect using "Sign in with Facebook." This resets the 60-day timer.
-   **Switch to a System User Token** — system user tokens can be configured to never expire, avoiding the need to reconnect every 60 days. This is the recommended approach for production Ad Sync workflows. See [Meta system user token authentication](#meta-system-user-token-authentication) for setup instructions.

### **Why do I see "No ad accounts found" when setting up my Meta Ads destination?**

"No ad accounts found" in the Configure ad accounts step means Clay authenticated with Meta successfully but no ad accounts were returned for the selected connection.

**Note:** If you see a red **"Failed to load Meta Ads accounts. Please try again."** error instead, that indicates an expired or invalid token — go to **Settings → Connections**, find your Meta integration, click the **…** menu next to the account, and select **Reconnect** to re-authenticate. See [Why did I receive an email saying my Meta account will disconnect soon?](#why-did-i-receive-an-email-saying-my-meta-account-will-disconnect-soon) for more detail on OAuth token expiry.

**Using a system user token:** The most common cause is that the ad account hasn't been assigned to the system user in Meta Business Manager, or was assigned with Partial Access instead of Full Control. To fix this:

1.  In Meta Business Manager, go to **Business Settings → Users → System users** and open your system user.
2.  Click **Add assets** and assign your ad account to the system user with **Full Control** — not Partial Access.
3.  Also confirm the token was generated with the `ads_management` permission selected (step 10 of [Creating a system user token](#creating-a-system-user-token)).

You don't need to generate a new system user token after updating the asset assignments in Meta. Clay loads your Meta ad accounts live from Meta each time the Configure ad accounts step opens, so close and reopen the Configure ad accounts step with the same token selected — the newly assigned ad account appears in the **Meta Ads account** dropdown.

**Using OAuth (Sign in with Facebook):** Confirm that the Meta account you authenticated with has admin access to the ad account you want to use. If you can see the account in **Manage accounts** but it doesn't appear in the dropdown, the ad account may be inactive or restricted in Meta Business Manager.

**Note:** Meta Ads connections in **Settings → Connections** always show a **View in Meta** badge — this is expected and does not indicate a problem. Meta Ads does not support automated connection health checks through the Connections page; use the steps above to diagnose and fix any issues.

### **Can I sync to multiple ad accounts?**

Yes, you can connect multiple LinkedIn or Meta ad accounts and choose which account to sync each audience to.

### **How much does it cost to sync audiences?**

Each record exported or synced to an ad platform consumes 1 action (for the export/sync work). Data credits are consumed for any enrichments you run in the table to build your audience (e.g., finding emails, enriching profiles). The export itself does not consume additional data credits.

### **How do I see how many credits an Ad Sync will use or has used?**

Clay Ads shows an estimate of an Ad Sync's Data Credit cost before you confirm the sync, and the actual Data Credits each Ad Sync has used on the **Ads** page.

**Before you confirm the sync:** When you set up an Ad Sync with Enhanced Matching, clicking **Continue** on the matching step opens the **Enrich and sync** confirmation, which shows **Estimated credits**: the Data Credits Clay expects to spend enriching contacts that aren't already enriched. Contacts that are already enriched are left out of the estimate. If some of your contacts are already enriched, a badge next to the **Enrich and sync** button shows the original estimate crossed out beside the reduced estimate, and hovering over it shows how many credits Audiences saved you. Click **Enrich and sync** to confirm. If Enhanced Matching isn't set up, the button on the matching step reads **Sync** and no estimate appears.

**After the sync runs:** The **Credit spend** column on the **Ads** page shows the Data Credits each Ad Sync has used during your current billing period. This figure may be delayed, and an Ad Sync that hasn't spent any credits shows 0.
