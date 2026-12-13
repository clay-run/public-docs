---
title: Web intent
description: Collect visitor information including pages visited, time spent,
  and traffic sources. Includes workflow for sending emails to identified visitors.
last_synced: 2026-04-26T01:40:54.567Z
---

# Web intent

Collect visitor information including pages visited, time spent, and traffic sources.

Clay’s web intent signal collects visitor information from your website, including pages visited, time spent, and traffic sources.

This tracking provides insights into how visitors engage with your content and helps you identify high-intent accounts at the optimal moment.

**Plan availability:** Web intent is available on Growth and Enterprise plans.

## Using web intent in Clay

### **Creating the connection**

1.  Click on your account name → `Settings` → `Web intent`.
2.  Click `Add connection` and enter a unique name in **Website name**.
3.  In **Web intent setup**, select an installation method. For a direct install or Google Tag Manager, copy the code from **JavaScript Snippet**.
    -   **Directly installing a tracking snippet (Recommended):**
        -   We recommend installing the tracking snippet before the closing `</body>` tag on **all pages** of your website to collect comprehensive data. Use the snippet as provided. Its loader starts the main tracking script asynchronously, so you do not need to add `async` or `defer` to the snippet.
    -   **Installing via** [**Google Tag Manager**](https://support.google.com/tagmanager/answer/6107167#CustomHTML)**:**

        -   _Note: While this method works, we recommend installing directly as ad blockers often disable Tag Manager._

        1.  Navigate to the `Tags` section in your GTM account.
        2.  Click `New` in the top-left to create a new tag.
        3.  Add a name like `Clay Visitor Tracking`.
        4.  Edit your `Tag Configuration`, and select `Custom HTML` as the tag type.
        5.  Paste the JavaScript snippet from Clay into the text box.
        6.  Below, add a new trigger, and select `All Pages`.
        7.  Finally, click `Save` for this new tag, and publish your changes.
    -   **Installing via** [**Twilio Segment**](https://segment.com/docs/connections/destinations/catalog/actions-clay/)**:**
        1.  Visit [this link](https://app.segment.com/goto-my-workspace/destinations/catalog/actions-clay) to add the Clay integration as a new destination in Segment.
        2.  Select the website data source in Segment you want to connect to Clay.
        3.  In your Clay website connection, click the **Twilio Segment** tab. Your `Connection key` is shown there automatically. If you haven't generated a `Secret key` yet, click **Create secret key** to generate one. Copy both keys and paste them into the Segment destination settings.
        4.  Enable your Clay destination and send website page views as Segment **Page** events. See [Does Clay connect natively to Segment?](#does-clay-connect-natively-to-segment) if the destination reports deliveries but visits are missing.
4.  Configure which de-anonymization providers you'd like to use. Clay provides a recommended selection or you can manually choose your own provider settings.
    -   **Note:** Pricing is based on unique IP addresses that successfully retrieve data. You'll be charged at most once per 30-day period for each visitor with the same IP address who visits your website.
5.  In **Tracking filters**, choose which countries and page paths to track.
6.  Under **Settings**, select **Enable connection**, then click **Save changes**.
7.  Choose **Web intent** from **Signals**, or in a workbook under **Create**.
8.  Under **Select website connection**, choose your connection and a **Table configuration**.
    -   **One row per company** (default) updates the company’s existing row when it returns.
    -   **New row per visit** adds a separate row for each matched session.
9.  Under **Configure intent filters**, you can filter by **Company Domain**, **Referrer domain**, **Referrer path**, UTM fields, and visit counts. To filter by page path or session duration, use the website connection’s filters.

Once the signal is set up, matched sessions create or update rows automatically. See [Is visitor tracking data shown in real-time?](#is-visitor-tracking-data-shown-in-real-time) for when rows appear.

## Sending emails to identified website visitors

Once your visitor table is populated, you can enrich those companies to find contact emails and send outbound emails directly from Clay.

**Workflow:**

1.  **Find the right contacts** — in your visitor table, add a **Find People** enrichment to pull relevant people at each visiting company.
2.  **Get their email addresses** — add an email enrichment (such as the Work Email Waterfall) to retrieve verified work emails for those contacts.
3.  **Create an email sequence** — from your enriched table, create a Clay email sequence (see the [Email sequencer](https://university.clay.com/docs/email-sequencer) doc for setup steps). Map the email column and draft your message sequence.
4.  **Launch and let it run** — new visitors matching your tracking filters will flow into the table automatically, keeping your outreach loop always-on.

## Using a third-party website visitor identification tool

If you already use a separate website visitor identification tool to track and identify your visitors, you can route that data into Clay for enrichment and outreach without setting up Clay's native tracking.

**Bring visitor data into Clay via a webhook table:**

1.  In a Clay workbook, click `+ Add`, search for `Webhooks`, and select **Monitor webhook** to create a table with a webhook source.
2.  Copy the webhook URL Clay generates.
3.  In your visitor identification tool, configure it to POST visitor data to that URL whenever a new visitor is identified.
4.  Once records arrive in your Clay table, add enrichment columns — for example, **Find People** to find contacts at visiting companies — and set up a [Clay email sequence](https://university.clay.com/docs/email-sequencer) for personalized outreach.

See [Webhooks in Clay](webhook-integration-guide.md) for plan availability, payload format requirements, and throughput limits.

**If your visitor tool doesn't support webhooks natively**, use an automation platform such as Zapier to bridge the connection: configure a trigger on new identified visitors in your tool, add a **Webhooks by Zapier** POST action pointing to your Clay webhook URL, and map the visitor data fields in JSON. See [Send Clay data to Zapier](clay-to-zapier.md) for step-by-step instructions on routing data into Clay via a Zapier webhook.

# Best practices

### Snippet placement

Install the tracking snippet before the closing `</body>` tag, not in the `<head>`. We recommend placing it in a global site template so it appears on all pages of your website.

For site-wide placement, follow your platform’s instructions:

-   [Webflow](https://help.webflow.com/hc/en-us/articles/33961357265299-Custom-code-in-head-and-body-tags) — use **Site settings → Custom code → Footer code**.
-   [Wix](https://support.wix.com/en/article/wix-editor-embedding-custom-code-on-your-site) — use **Settings → Custom Code** in your site dashboard and choose **Body – end**.
-   [Squarespace](https://support.squarespace.com/hc/en-us/articles/205815908-Customize-parts-of-your-site-with-code-injection) — use the **Footer** field in **Code Injection**, if your plan includes it.
-   [WordPress classic themes](https://developer.wordpress.org/reference/functions/wp_footer/) — ask your site maintainer to add it via the `wp_footer` hook if your theme supports it.

### URL path formatting

Use relative URL paths starting from the root domain:

-   ✅ `/pricing` or `/blog*`
-   ❌ `https://www.example.com/pricing`
-   ❌ `/pricing?utm_source=google`

Enter the pathname alone. Leave out the hostname and query string.

URL path filters use exact matching with optional `*` wildcards:

-   `/advertise` matches only the page at `/advertise` exactly — it does not match `/advertise/`, `/advertise/en`, or any sub-path.
-   `/advertise*` matches `/advertise`, `/advertise/`, `/advertise/en`, and every page whose path starts with `/advertise`.
-   `/blog/` and `/blog` are treated as different paths because the match is exact.
-   `/blog/*` matches pages under `/blog/` (e.g., `/blog/post-title`) but not `/blog` itself.

To track a section of your site and all pages within it, use `*` at the end (e.g., `/resources*`). To track a single exact page, omit the wildcard.

### Reducing credit usage

To minimize credit usage while maintaining quality results, adjust your **advanced filters** to focus on higher-intent traffic.

**Recommended settings:**

-   **Minimum session duration:** 20–30 seconds
-   **Minimum unique pages visited:** 2

These filters help narrow your results to visitors who spend more time on site and engage with multiple pages, indicating genuine interest.

**Use Waterfall instead of Best match:** `Waterfall` runs selected providers in sequence and stops at the first match. `Best match` checks the selected providers in parallel and prefers the highest-confidence result when confidence scores are available. Remember that IPs are cached for 30 days to avoid repeat costs.

### Writing website visits to Salesforce

If you want to persist website session data in Salesforce, the recommended approach is to create a **custom child object** in Salesforce rather than storing a JSON blob directly on the Account record.

**Why a child object instead of a field on Account:**

Storing the full session JSON in a single field on the Account can get hard to manage quickly — especially if the same account visits multiple times. Depending on how the write-back is configured, you risk overwriting the previous value and losing historical session data. A separate record per visit keeps the full history intact and makes Salesforce reporting much easier.

**Recommended Salesforce setup:**

1.  Create a custom object in Salesforce (e.g., `Web_Session__c`).
2.  Add a **Lookup** field on the custom object pointing to the Account.
3.  Add a **Long Text Area** field (e.g., `Raw_JSON__c`) for the full session JSON.
4.  Add dedicated fields for the values your team wants to report on — such as session date, pages visited, referrer, and duration.

**Writing from Clay:**

In your website visitor tracking table, add a Salesforce **Create Record** action targeting your custom object. Map each session's fields to the corresponding Salesforce fields. Each row in your Clay table becomes a new record in Salesforce linked to the matching Account.

This use case — creating a new per-session record in a custom Salesforce object — requires a Clay table with the Salesforce **Create Record** action. Audiences' Salesforce Export Sync is designed for syncing enriched fields and segment membership on to existing Contact and Account records, not for creating new records in custom objects.

# Troubleshooting

### Verification says "Tracking script not found"

This usually means:

-   The snippet isn't installed on all pages.
-   It's placed in the `<head>` instead of before `</body>`.
-   A Content Security Policy is blocking it.

Check your browser console for errors. Note that verification only checks if the script exists — a failed verification can still coexist with working data flow. Your Clay table is the ultimate proof of success.

To verify the script is loading at the browser level:

-   **Network tab** — search for `claydar`. Look for `init.v1.js` and `radar.min.js` with a 200 status. If they're missing, the script isn't loading.
-   **Console tab** — type `window.Claydar`. It should return an object, not `undefined`. If it returns `undefined`, the script failed to load or was blocked.
-   **Application tab** — under `Local storage` and `Cookies`, look for entries starting with `claydar_`. If present, the script is running and storing session data correctly.

For consent-gated Google Tag Manager installs, **Verify installation** can show **Tracking script not found**. The check opens the site and looks for the snippet without interacting with the consent banner. If the tag waits for consent, use [Tag Assistant](https://developers.google.com/tag-platform/security/guides/consent-debugging) in a fresh browser session to confirm the tag fires after consent. Then use the browser checks above and confirm that a completed, qualifying visit reaches your table.

### Tracking filters not working as expected

**Include filter not matching pages you expect:** URL paths use exact matching, so `/blog` only matches `/blog` exactly — not `/blog/`, `/blog/post-title`, or any sub-path. To include a section of your site and all pages under it, append a wildcard: `/blog*` matches `/blog`, `/blog/`, and every page whose path starts with `/blog`.

**Excluded page still appears in your table:** Check the wildcard and the rest of the session. An exact exclusion of `/careers` misses `/careers/` and `/careers/jobs`. Use `/careers*` for paths beginning with that prefix. A session is excluded only when every page viewed matches an exclusion. If the visitor also opens an unexcluded page such as `/pricing`, the session can still appear.

**All rows show '/' as the page path, or fewer visitors than expected:** The "URL paths to include" filter operates at the session level — a session is tracked only if at least one page the visitor viewed matches an include pattern. If your include list contains only `/`, Clay tracks sessions where the visitor hit the homepage at any point, but sessions where the visitor never visited the homepage are excluded entirely. Visitors who entered your site directly on an interior page (for example, from a search result or ad) without navigating to `/` will not appear in your table, which can make it look like everyone only visited the homepage. To track all visitor sessions regardless of entry page, remove the `/` entry from "URL paths to include" (Settings → Web intent → Tracker → Tracking filters). Leaving the field empty tracks all sessions by default.

**Receiving data but seeing no rows:** In **Settings → Web intent → Tracking filters**, check **URL paths to include**. An entry such as `https://www.example.com/demo/?utm_source=google` cannot match a page path. Replace it with `/demo/` and click **Save changes**. If the include list has only nonmatching entries, no session can pass. If any page in a session matches an include entry, the session can qualify and retains its other page views.

Filter changes apply to new data. Check wildcards in both lists.

### Content Security Policy blocking the script

If you see a CORS error in your browser's Network tab for a request to `static.claydar.com` (for example, `init.v1.js` failing with a CORS error), your site's Content Security Policy (CSP) is blocking the Web Intent script.

Update your site's CSP to allowlist the following Clay domains:

```
Content-Security-Policy:
  default-src 'self';
  script-src 'self' https://static.claydar.com https://cdn.claydar.com;
  connect-src 'self' https://api.claydar.com;
```

### Not seeing new rows in my table

Common causes:

-   **A returning company visited** — By default, Web Intent creates one row per company domain. When a company that has previously visited returns, Clay updates the existing row with new session data (including the `lastSeen` date) rather than creating a new row. If your recent visitors are companies already in your table, no new rows will appear. Check the `lastSeen` field on your existing rows to confirm recent activity.
-   The connection is disabled or was just enabled (allow 30 minutes for data to appear).
-   The snippet isn't installed on the relevant pages.\
-   Connection-level or table-level filters are too restrictive.
-   Your site hasn't had enough live traffic yet.

### Why do I see fewer rows than website visitors (for example, after an email campaign)?

It's normal for your Web intent table to show fewer rows than the number of people who clicked through to your website. Every completed visitor session goes through the following steps, and only sessions that make it through all of them become rows in your table:

1.  **The tracking snippet records the visit.** Web intent only sees visits to pages where the tracking snippet is installed. If a campaign link points to a page, subdomain, or landing-page tool that doesn't have the snippet, those visits are never recorded.
2.  **Advanced filters are checked.** Sessions shorter than your **Minimum session duration (seconds)** or with fewer pages than your **Minimum unique pages visited** are dropped. The minimum session duration defaults to 5 seconds, and minimum unique pages visited has no minimum when left blank. Dropped sessions aren't sent for company lookup and don't use credits.
3.  **Company lookup (de-anonymization) runs.** Clay tries to match the visitor's IP address to a company using your selected de-anonymization providers. Some IP addresses — such as home or mobile connections — can't be tied to a business. When no company is found, no row is created and you aren't charged.
4.  **A row is created or updated.** Matched sessions create a new row for the company, or update the existing row if that company has visited before.

**Example:** If 20 sessions are recorded, 9 last under 5 seconds and are dropped, and 6 of the remaining 11 sessions match a company, your table shows 6 rows (or fewer, if some of those companies already have a row).

**To capture more of your traffic:**

-   Confirm the tracking snippet is installed on every page of your website, including the homepage and the specific pages your campaign links to.
-   Install the snippet on any other subdomains or landing-page tools that receive traffic.
-   Review your advanced filters. Lowering the minimum session duration mostly adds short bounce visits rather than higher-intent companies.

### Web intent connection stopped or shows as disabled

If your Web Intent table has stopped receiving new rows, or you see a **"Signal is disabled"** tooltip on the workbook column header while the **Enabled** toggle in Run settings is on, the website tracking connection is likely disabled. The connection and the signal's enabled state are two separate controls.

**Why the UI looks contradictory:** Web Intent Signals have two independent settings:

-   The **Enabled** toggle (column header → **Edit signal** → **Run settings**) controls the signal's run status. When this is on and the signal is healthy, the Signals overview page shows **"Monitoring"**.
-   The **website tracking connection** controls whether Clay's tracking script is actively processing visits. This can be turned off independently of the signal's run status. When the connection is off, the workbook column header shows **"Signal is disabled"** and the panel displays **"Your website connection is disabled. No visits will be processed."**

Toggling the Enabled toggle off and back on will not fix a disabled connection — it only changes the signal's run status, not the connection's active state. You would see the status briefly flip to **"Signal is paused"** and then return to **"Signal is disabled."**

**The connection is disabled automatically when:**

-   Your workspace ran out of credits, or hit a workspace credit limit or budget.
-   The table reached the 50,000-row limit (enable passthrough tables to avoid this).

**Web intent does not turn back on by itself after credits are restored.** When your workspace runs out of credits, Clay switches the web intent connection to **Disable connection** and stops processing new visitor sessions. A plan refill or credit top-up does not re-enable the connection — you must set it back to **Enable connection** manually. Nobody on your team needs to have turned it off for this to happen.

**Clay does not send an email or in-app notification when web intent is paused for running out of credits.** If your Web intent table suddenly stops receiving new visits, check your workspace credit balance and open **Settings → Web intent** to see whether **Disable connection** is selected.

**Monthly limit for a signal works differently.** If you set a monthly limit for the signal in your web intent connection and the signal exceeds it, Clay pauses new visit sessions and shows **"Your website connection has reached the set credit limit. No visits will be processed."** This pause lifts automatically at the start of the next month (on the 1st, at 08:00 UTC) — you don't need to re-enable the connection manually.

**To re-enable the website connection:**

1.  Click your account name → **Settings** → **Web intent** and open your website connection. You can also click the signal column header (📡 icon) in your workbook and click **Edit website connection** in the right-hand panel to open the settings in a new tab.
2.  In the **Settings** section, select **Enable connection** ("Clay will automatically identify website visitors and charge credits for successful matches").
3.  Click **Save changes**.

New visits will start flowing into the table as they arrive. Data from the period while the connection was off will not be backfilled.

### Unexpected companies showing up in results

Traffic from bots, VPNs, cloud infrastructure, or ISP-owned IPs can appear as companies. Filter results by company size, industry, or minimum visit count to screen out unwanted records.

### Wrong domain showing for a company

IP de-anonymization can sometimes return a secondary or infrastructure domain instead of the primary marketing domain. If needed, use Clay enrichments by company name instead of domain to improve data quality.

### Why do company matches or visitor locations differ from other tools?

Clay matches the visitor’s IP address to a company domain using the connection’s selected providers. Another tool may use different IP data or matching rules and return a different company or no match. The visit location is based on the IP address, so a VPN or proxy can affect the location shown independently of the company’s headquarters.

### Enrich Company returns "Company Not Found" for some web intent companies

Web intent identifies visitors at the company level by de-anonymizing IP addresses, which produces a company domain. When you run **Enrich Company** using that domain as the identifier, some companies — particularly niche, small, or regional businesses — may not have data coverage in the provider's dataset. This is expected behavior, not an error.

**To improve match rates:**

-   **Switch to a LinkedIn URL as the identifier.** Enrich Company accepts a company LinkedIn URL, domain, Sales Navigator URL, or Sales Navigator Company ID — a LinkedIn URL gives higher accuracy than a domain alone. If your web intent table doesn't include a LinkedIn URL column, add an enrichment step to look one up first, then re-run Enrich Company with that URL.
-   **Use a waterfall of company enrichment providers.** Instead of running a single Enrich Company action, create a custom waterfall column (**Add column → Waterfall**) and add multiple company enrichment providers in sequence. The waterfall stops after the first provider returns a result, so you only pay for the steps that run before a match is found. See [Waterfalls](building-a-data-waterfall.md) for setup details.

Note: Some very niche or newly formed businesses may have no coverage across any provider — in that case, "Company Not Found" is the final outcome regardless of which approach you use.

### Credit spend higher than expected

`Best match` can cost more because it checks multiple providers. `Waterfall` stops at the first match. Remember that IPs are cached for 30 days to avoid repeat costs.

Other common causes: adding new pages to tracking, removing exclusions, loosening filters, or surges in site traffic.

### Can the tracking snippet cause my site to crash?

No. The script runs in the visitor's browser and loads asynchronously, so it won't affect page performance. Website issues after installation are usually due to other simultaneous changes.

# FAQ

### Does Clay connect natively to Segment?

Yes. Clay has a native destination in Segment's catalog. If you already have the Segment JavaScript tag on your site, you can route your website event data directly into Clay's web intent tracking without installing a separate Clay snippet.

To connect Segment to Clay web intent:

1.  In Segment's destination catalog, search for **Clay** (or use [this direct link](https://app.segment.com/goto-my-workspace/destinations/catalog/actions-clay)), add it, and connect the website source you want to send from.
2.  In Clay, go to **Settings → Web intent** and open your website connection. If you don't have one yet, click **Add connection** first.
3.  Click the **Twilio Segment** tab. Your `Connection key` is shown automatically. If you haven't generated a `Secret key` yet, click **Create secret key**. Copy both keys.
4.  Paste the `Connection key` and `Secret key` into the Clay destination settings in Segment, then enable the destination.

Web intent builds Segment sessions from **Page** events (for example, `analytics.page()`). Segment also offers a separate **Track** action, but delivered Track events do not create Web intent sessions. If Segment shows deliveries and Clay shows no visits, confirm your website source sends Page events and your [Clay destination](https://www.twilio.com/docs/segment/connections/destinations/catalog/actions-clay) routes them through **Page Visit**. Check for new visits after completed sessions are processed.

Segment sessions can finalize after 15 minutes without another Page event or earlier at the session’s size or age limit. Table updates also depend on processing and matching.

### Does the tracking script work on single-page apps (SPAs)?

Yes. The Claydar tracking script fires on SPA history changes using `pushState` and `replaceState`, so page views are tracked for client-side navigation in addition to full page loads. No extra configuration is needed — the same snippet that works on traditional multi-page sites automatically handles SPA routing.

### Is visitor tracking data shown in real-time?

No. Clay waits for a visitor's session to finish before processing and delivering the data. For visits collected by the Clay snippet, the session inactivity timeout is 30 minutes — after 30 minutes with no new page views, Claydar finalizes the session and passes it to the processing pipeline. This timeout is fixed and cannot be configured. Data can be delayed up to 30 minutes after a visitor's last page view.

This means **same-session personalization is not supported** — if a visitor hits your website and you immediately query your Clay table, that session's data won't be there yet. The information only becomes available after the session ends and the pipeline has processed it.

**What Web Intent is well-suited for:**

-   **Post-session outreach:** Once a completed visit appears in your table, trigger enrichment and sequencer steps to reach relevant contacts at the identified company.
-   **Return visitor workflows:** If a company has visited before, their data is already in your table. You can use the [Clay API](https://docs.clay.com) to query that table for accounts identified in past sessions and act on it.
-   **Account-level personalization for known accounts:** Use a prior session's data (already stored in your table) to personalize future visits for returning companies.

### Can I see visits from before I installed the tracking snippet?

Web intent collects new traffic after tracking is installed and the connection is enabled. It cannot backfill visits from before the installation.

### When will I start getting charged?

Charges begin after you install the tracking snippet and Clay starts receiving events. To stop tracking, disable the website connection under your workspace settings. Clay will stop processing new visitor sessions and stop charging Clay credits.

### How does pricing work?

**Cost:** Each successful IP enrichment consumes 1 action plus the applicable data credits (based on the de-anonymization provider). Results are cached for 30 days to avoid repeat costs.

To see what visitor identification spent, open **Settings → Usage → Signals** and find your web intent signal. If the signal triggers a workflow, the workflow’s **Cost** card shows spend from the workflow’s steps. It can show **0 credits** while the signal shows visitor identification spend.

### How is web intent different from topic intent?

Web intent identifies companies visiting your own site. [Topic intent](topic-intent.md) finds signals from research across providers’ networks.

### Can I track person-level information?

Clay's visitor tracking identifies unique accounts visiting your website, not individuals. Once an account is identified, you can use enrichments (like **Find People** and the Work Email Waterfall) to find specific people at those companies and get their email addresses. To send emails to those contacts, see [Sending emails to identified website visitors](#sending-emails-to-identified-website-visitors) above.

**In Audiences:** If you add a web visit filter at the contact level in Audiences, it will show all contacts associated with the visiting company — not just the specific individual who visited. This is expected: Clay's web visitor tracking identifies companies by IP address (resolving to a company domain), and the visit is attributed to the company record rather than to any individual person. When Audiences evaluates that company-level signal against contacts, it surfaces every contact linked to the visiting company. The web visit record does not contain any identifier for the specific person who made the visit.

To reach specific individuals after a company visit is detected, use **Find People** in your web intent table to search for the roles you want to target at that company, then enrich and sequence those contacts.

### Why does a company appear in my Audiences Web intent page path filter when its page path doesn't match?

This is expected. In a Companies audience, a **Web intent** filter on **Website page path** (for example, `Website page path` → `contains any of` → `pricing`, `demo`, `contact`) checks every website session in the filter's lookback window. A company matches if **any page in any session** within that window matches your filter. Not every session, or every page, has to match.

The **Website page path** column in your Audiences view shows the pages from the company's **most recent session only**. If a company visited `/pricing` in an earlier session and only `/product` in its latest session, it still appears in your segment because of the earlier `/pricing` visit, but the column shows only `/product`. The number in the column header, for example **Web intent (5d)**, is the lookback window set in your filter (here, 5 days). You can change this window in the filter.

**Combining Web intent conditions:** All conditions inside one Web intent filter (for example, **Website page path** and **Session duration**) must be true for the **same session**. For example, if a company's `/pricing` session was short and its long session was on a different page, it won't match a filter that requires `/pricing` and a minimum session duration together.

**To see every page a company visited across sessions:** You can't add columns or formulas directly in the Audiences view. Create a bulk enrichment table from the segment instead:

1.  Open the segment and click **Enrich** in the top-right corner.
2.  Click **Add enrichment table** to create a bulk enrichment table from the segment.
3.  In the bulk enrichment table, add a formula column that lists the pages each company visited across all its sessions (for example, a "Unique Visited Pages" column).

### Why do I see multiple overlapping sessions from the same company?

This is expected behavior, not a data error. Claydar tracks each visitor's session in their browser's `localStorage`, scoped to that specific browser. When two or more people at the same company browse your site simultaneously, each browser generates its own session with a distinct `sessionId` — resulting in multiple rows for the same company `domain` with overlapping timestamps.

Clay identifies visitors at the **company level only**. The `sessionId` in each row is unique to that browser session, but the payload does not include a persistent device fingerprint or stable individual-level identifier. You can confirm that multiple concurrent sessions exist from the same company by comparing `startTime` values for rows with the same `domain`, but you cannot determine from the session data alone which specific person at the company generated each session.

### How do I send emails to my website visitors?

Because Clay's visitor tracking identifies companies, not specific individuals, reaching out requires a few additional steps:

1.  In your Web Intent table, use the **Find People** enrichment to search for relevant contacts — such as decision-makers or the roles you're targeting — at each identified company.
2.  Add a **work email waterfall** column to find verified email addresses for those contacts.
3.  Add a sequencer column (Smartlead, Instantly, Outreach, or a similar tool) and set its run condition to fire when the email column is populated. This automatically enrolls new contacts into your email sequence.

This lets you reach real people at high-intent companies, even though Clay's tracking cannot identify the specific individual who visited your site.

### How many site visitors can Clay support?

Clay can support hundreds of thousands of daily visitors for even the largest enterprise customers.

### How long is visit data retained in my Web Intent table?

Visit session rows are not pruned automatically. The only retention cap is the 50,000-row table limit — once reached, the website tracking connection is automatically disabled and no new sessions are recorded until you free up space. To avoid hitting the limit, enable passthrough tables in your table settings, which routes old rows out before new ones are blocked.

### Is the visitor data consistent across different providers?

Yes, de-anonymized website data is in a consistent format across various providers.

### What data does the Web Intent payload include?

Each Web Intent session record includes the following top-level fields: `sessionId`, `domain`, `startTime`, `engagementTime`, `referrer`, `utm`, and `ipGeo`. It also contains a `websiteEvents` array where each entry represents a single page view with `url`, `path`, `title`, `domain`, `timestamp`, `totalTimeOnPage`, and `engagedTimeOnPage`.

`startTime` is always the timestamp when the session began and is always reported in UTC (ISO 8601 format).

The Web intent payload reports page views. Downloads, clicks, and form submissions do not appear as distinct events. It has no separate field for browser search history or the text a visitor enters into a form. If your site puts a search term in a page URL, such as `/search?q=pricing`, the term can appear in that page view’s `url`. The `path` field omits the query string, and referrer data contains the referring domain and path. A supplied `utm_term` can be reported separately as campaign metadata.

### What do "Total Time On Page" and "Engaged Time On Page" mean, and what are the units?

Both fields are measured in **seconds**.

-   **Total Time On Page** — the total time the user had the page open in their browser, regardless of whether they were actively viewing it.
-   **Engaged Time On Page** — the total time the user was actively engaged with the page. This timer pauses when the user switches to a different tab, so it reflects genuine attention rather than just the page sitting open in the background.

A third field, **Engagement Time**, surfaces the same value as Engaged Time On Page but at a different nesting level in the session data structure.

### How do I analyze a field like UTM Term across all sessions in the table?

Session attributes such as `UTM Term` are nested under each individual session object in the web intent data. AI columns (Claygent) run at the **row level**, so they can only access values available in that specific row — they won't automatically look across every session or every nested UTM Term field in the full table.

Two approaches work well for cross-session analysis:

-   **Use Sculptor.** Open Sculptor from the bottom-right chat in your table and describe what you want to analyze. As long as the UTM Term values are visible in the table, Sculptor can read and analyze them across all rows and help you create a new column or structure the data.
-   **Flatten nested fields into columns.** Add explicit columns pulling out each session's value (for example, Session 1 UTM Term, Session 2 UTM Term). Once those values are in dedicated top-level columns, both Sculptor and AI columns can reference them directly.

### How should I set up web intent for multiple domains?

For completely separate root domains, you can create a dedicated signal per domain. Note that using the same signal across different root domains does **not** merge a visitor's journey across those sites. Because the tracking relies on first-party cookies scoped to each domain, visitors on `company-a.com` and `company-b.com` will have separate session and visitor IDs even if they are the same person.

For subdomain tracking (for example, `shop.company.com` and `blog.company.com`): you can add a subdomain to your existing Web Intent connection — no separate connection or signal is needed. You do need to install the Claydar tracking snippet separately on each subdomain using the same code from your connection settings.

### How do I keep QA or staging traffic out of web intent?

Install the snippet only on production pages. If you share a site template or tag manager across environments, configure it to load the original snippet only on production hostnames. The connection’s URL path filters match paths, so the same path on staging and production matches the same rule.

For tests that run from a fixed office or VPN address, you can also add the individual address under **Settings → Web intent → Advanced filters → Excluded IP addresses**. Enter each address separately. Exclusions apply to future processing.

### Why does clicking "Add signal" → Web Intent in an Audiences segment take me to Settings?

This is expected. In Clay Audiences, the Web Intent signal is workspace-level: your website connection in **Settings → Web intent** applies to your whole workspace, not to an individual segment. Web Intent is available only in **Companies** audiences.

When you click `Signals` → `Add signal` → **Web Intent** in a Companies audience, Clay opens **Settings → Web intent** in a new browser tab every time, even if you already have a website connection. There is no step inside the segment to select a connection or set per-segment filters.

-   **If you don't have a website connection yet:** on the **Settings → Web intent** page, click **Add connection** and follow [Creating the connection](#creating-the-connection) above.
-   **If your website connection already exists** (for example, it shows **Receiving data** on the Settings → Web intent page): your Web Intent signal is already set up, and you don't need to add anything to the segment.

Your workspace's Web intent connection appears in the **Signals** panel (the `Signals` button in the audience header) of every Companies audience, alongside your other signals. It's listed under **Active** when the connection is enabled, and under **Inactive** when the connection is disabled in **Settings → Web intent**.

### What do I need to know about GDPR and cookie consent for web intent?

The tracking script captures IP address data, which may be considered personally identifiable information in some jurisdictions. Work with your legal and web teams to confirm that your consent and privacy setup supports your intended use. In particular, make sure your Content Security Policy and any cookie consent tooling allow the Clay tracking scripts to run — if they block the script, tracking will stop working.

### Can I exclude just the homepage?

Yes — add `/` to **URL paths to exclude** in your tracking settings. Because URL paths use exact matching, `/` matches only the root path and not every page on your site.

Keep in mind that exclude filters are session-level: a session is blocked only if every page the visitor viewed during that session matches an exclude pattern. A visitor who lands on the homepage and then browses to `/pricing` in the same session will still appear in your table, because not all pages they viewed match the `/` filter.

### What cookies and local storage items does the tracking script use?

The tracking script’s session and device keys listed below use the `claydar_` prefix. The script can use cookies when `localStorage` is unavailable.

| Key | Storage | Expires | Purpose |
|-----|---------|---------|---------| 
| `claydar_device_id` | localStorage / Cookie | 365 days | Unique device identifier across sessions |
| `claydar_session` | localStorage | 60 min of inactivity | Current session data (id, start time, engagement) |

The tracking script can also set a temporary `__sn_tld_probe` cookie with the value `1` while testing which parent domain accepts a first-party cookie. It attempts to delete the test cookie immediately after checking it. See [What do I need to know about GDPR and cookie consent for web intent?](#what-do-i-need-to-know-about-gdpr-and-cookie-consent-for-web-intent).
