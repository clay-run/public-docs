---
title: Webhooks in Clay
description: Real-time data updates enabling application integrations and
  automated workflows.
last_synced: 2026-11-19T07:30:15.548Z
---

# Webhooks in Clay

Real-time data updates enabling application integrations and automated workflows.

Webhooks enable Clay to automatically receive data from other applications through HTTP POST requests in JSON format whenever specific events occur.

Your table updates instantly with new data, eliminating manual entry. This feature is particularly valuable for real-time updates, such as when adding new leads or modifying records based on external triggers.

**Plan availability:** Webhooks are available on **Growth** and **Enterprise** plans.

## **Creating a table with webhook**

1.  In a workbook, click `+ Add` at the bottom.
2.  Search for `Webhooks` and click `Monitor webhook`.
3.  Copy the URL/cURL.
    -   **URL:** Paste this URL into the application sending data to Clay. This URL is where your data will be sent.
    -   **cURL:** Paste the cURL command into your command line to send data directly to Clay.
4.  To add an optional token, click **Add auth token** and confirm with **Create**. Send the token in the `x-clay-webhook-auth` header on each request to this URL. Each token applies to one webhook source.
    -   Copy the token when Clay displays it. To replace a token later, use **Refresh auth token** in this source’s settings and update your sender. Creating, refreshing, or deleting a token can take up to 60 seconds to take effect.
5.  Optionally, add an idempotency key. Include a stable ID of 1 to 250 characters, such as an event ID or object ID, under the header key `x-clay-webhook-idempotency-key`. Repeated deliveries with the same idempotency key keep the latest payload instead of adding duplicate rows. For details, see [Use an idempotency key to stop retries from creating duplicate rows](#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows).
    -   Idempotency keys don't work on tables with auto-delete enabled.

## Limits

The following defaults apply to Monitor webhook table sources:

| Limit | Value |
|---|---|
| Throughput | 50 requests/second, burst up to 100 requests |
| Rate limit scope | Shared per workspace by default |
| Max payload size | 100 KB per request |
| Record capacity | 50,000 records per table webhook source by default |

**Throughput:** Monitor webhook sources share a default budget of 50 requests per second per workspace. When capacity is available, the workspace can accept a burst of up to 100 requests. Each POST counts as one request. When the budget is exhausted, Clay rejects the request with `429 Too Many Requests` and a `Retry-After: 1` header. On your sending system, wait at least the indicated time before retrying with exponential backoff.

**Need a higher throughput limit?** Contact Clay support about workspace-specific throughput settings.

**Payload size:** Each HTTP POST to Clay's webhook endpoint must be 100 KB or smaller.

**Record limit:** The default cap is 50,000 records currently held by each table webhook source. Deleting table rows that came from that source frees capacity. Filtering rows changes what you see in the table and keeps those records in the source.

**What happens at the limit:** Clay rejects new requests with `403 Forbidden` and the message `Record limit reached for webhook`. Set an alert on that response in your sending system’s delivery logs. To resume, delete matching rows, use a new webhook URL, or enable auto-delete on an eligible intake table. Re-send rejected payloads after you restore capacity.

**Monitor the webhook record limit:** Use the count on the webhook source card to see how many records that source currently holds. The card shows **No data yet** when the source holds no records. If you have access to [Table alerts](table-alerts.md), you can configure **Row count limit** to warn you as the table fills up. Its default threshold is 45,000 table rows. A table-wide alert measures all rows in the table, which can include records from several sources.

**Bypass the source record cap with auto-delete:** Enable [auto-delete](auto-delete.md) on the eligible table that directly receives the webhook. When the webhook feeds a single source column on that table, its existing URL can accept new payloads in passthrough mode even if the source previously reached its record limit. Export rows you want to keep before enabling it.

Eligible tables can display the warning **This table is receiving data continuously without auto-delete enabled.** It can appear at any row count. A user with permission to update the table can choose **Set up auto-delete**.

## Request body format

**One record per POST:** Each POST to a table webhook submits one record. A delivery with a previously used idempotency key can update the existing record. Clay submits an array as a single record. If you send a JSON array (`[{...}, {...}]`), the entire array becomes the data for a single row rather than one row per element.

**JSON shape:** Clay stores flat or nested JSON fields in the webhook cell. Use [field mapping](#map-webhook-fields-to-columns) to put individual fields into their own columns:

- Nested: `{"contact": {"name": "Jane", "email": "jane@example.com"}}`
- Flat: `{"contact.name": "Jane", "contact.email": "jane@example.com"}`

To turn an array field in a webhook payload into one row per item in another table, use [Send row for each item in a list](send-table-data.md#using-send-row-for-each-item-in-a-list) from the webhook table.

## Connecting middleware tools

Clay's webhook URL works with any platform that can send HTTP POST requests in JSON format — including automation and middleware tools like Workato, Make, and n8n. These are not native Clay integrations, but they connect to Clay using the same webhook and HTTP API features.

**Note:** Clay webhooks accept structured JSON payloads only. File attachments and binary data are not supported.

### Send data from a middleware tool into Clay

1. In your Clay workbook, create a table using **Monitor webhook** as the source (see [Creating a table with webhook](#creating-a-table-with-webhook)).
2. Copy the webhook URL Clay generates. If you added an authentication token, copy it too — the token is shown only once.
3. In your middleware tool, configure your flow or recipe to send an HTTP POST request with a JSON body to that Clay webhook URL, including the header `Content-Type: application/json`. In Workato, for example, use an HTTP POST step.
4. If your webhook has an authentication token, add it to the same request as a header named `x-clay-webhook-auth`.

Incoming payloads can trigger enrichment on new rows. When you add a webhook to an existing table, the **Import and run** prompt refers to enrichments that may run on newly imported rows. Adding the source alone does not re-run rows already in the table. See [Auto-run](auto-run.md) for table and column settings.

**Do I need a Clay API key to send data from Workato or another middleware tool into a Clay table?** No. Clay webhook URLs don't use a Clay API key — neither the **API key (legacy)** from `Settings` → `Account` → `API key (legacy)` nor a key created on the **API and CLI** page. The only authentication a Clay webhook uses is its optional `x-clay-webhook-auth` token. If you're trying to trigger a Clay table from a middleware tool with an API key, send the data to the table's webhook URL as described in the steps above instead.

### Can a webhook table return enriched data to a web form?

A Monitor webhook table acknowledges receipt. The response contains no enrichment results, row ID, or run status. Enrichments run asynchronously. If the form needs data before the visitor submits it, use a separate lookup in the form’s backend for that step.

For enrichment after submission, use an HTTP API column to post the results back to your system or add a [Slack Send message to channel action](slack-integration-overview.md#action-send-message-to-channel) to notify your team. Enable Auto-run for the table and the action column. Reference the upstream enrichment columns and use an [Only run if condition](conditional-runs.md#running-a-downstream-action-only-after-all-upstream-columns-have-finished) or a per-row formula to check that the required values are present. The action runs per row and can run again if its inputs change. A row with an empty or failed result may need follow-up. See [retrying a missing callback](http-api-integration-overview.md#how-do-i-recover-a-missing-callback) or [routing form submissions to Salesforce](salesforce-integration-faqs.md#how-do-i-route-form-submissions-from-a-webhook-table-to-salesforce).

To check progress without sending a notification, inspect the enrichment cells in Clay. See [Run progress](run-progress.md) for the status indicators. If your workspace has Enterprise API table sync and sync is enabled for the table, you can also read each enrichment cell’s status with a [structured table query](https://developers.clay.com/tables).

### Send enriched data from Clay to a middleware tool

1. In your middleware tool, set up a webhook trigger and copy the endpoint URL it provides.
2. In your Clay table, add an **HTTP API** enrichment column.
3. Set the method to **POST** and paste the middleware endpoint URL.
4. Configure the JSON request body to include the Clay columns you want to send.

For a complete example using Zapier, see [Send Clay data to Zapier](https://www.clay.com/university/guide/clay-to-zapier).

**Rate limits and retries for outbound calls:** For calls from Clay to another service, see [HTTP API rate limits and retries](http-api-integration-overview.md#clay-received-a-429-error-from-the-api-too-many-requests). The Monitor webhook limits on this page apply when another service posts to Clay.

**Note:** The [Monitor webhook throughput limit](#limits) applies to requests your sender makes to Clay. The HTTP API enrichment has its own outbound limit.

## Webhooks as Workflow triggers

In Clay's Workflows feature, a webhook can be used as the trigger that starts a workflow run. This behaves differently from the **Monitor webhook** table source described above.

**Response behavior — fire and forget:** When your external system POSTs to a Workflow's webhook URL, Clay immediately returns a `202 Accepted` response before the workflow begins executing. An accepted request returns this response body:

```json
{"success": true, "workflowRunId": "<id>", "message": "Webhook request accepted and queued for processing"}
```

There is no way to wait for the workflow to finish or return a custom response body to the caller. Clay enqueues the workflow run and returns the `202` immediately — the workflow executes asynchronously after that point.

**There is no way to customize the webhook response body in Workflows.** The `202` response shape, the `success` value, and the message are fixed. If your integration requires a specific response format or needs to receive workflow output synchronously, that is not supported today.

**If you need results delivered back to your system:** Build an outbound step into the workflow itself — for example, an HTTP API call or a CRM update action — to push the processed results back to your external system once the run completes.

For throughput and retry guidance for Workflow triggers, see [Webhook trigger limits](workflows.md#webhook-trigger-limits).

If the sender receives **Webhook workflow trigger is a draft** or **This webhook’s workflow isn’t published**, publish the workflow before resending. For **Webhook workflow trigger is paused** or **This webhook’s workflow is paused**, open the trigger and click **Resume**. These messages can appear with `409 Conflict` when a workflow uses a webhook connected to a table. Retry rejected deliveries from the sender after the trigger is live. See [Pausing a trigger](workflows.md#pausing-a-trigger).

### Receive results from an asynchronous provider

If your provider can POST results to a callback URL, give it your **Monitor webhook** table source URL or your published workflow’s **Webhook** trigger URL when you submit the job. The provider’s later POST adds a row to the webhook table or starts a workflow run. Include the provider’s job ID or your own record key so you can match the result to the request that started it. If your table source uses an auth token, the provider must send the `x-clay-webhook-auth` header.

## FAQs

### How can I see webhook logs?

Clay does not have a built-in webhook log UI. The two places to check webhook activity are:

- **Your webhook table in Clay:** Every payload Clay successfully receives creates a row in your webhook table immediately. The row count in the table is your record of accepted deliveries — if a row exists, Clay received and stored that payload. To see all rows, make sure no filter is active (look for a number badge on the filter icon in the table toolbar).

- **Your sending system's delivery logs:** For delivery history, retry records, or to investigate failed attempts, check the logs in the tool sending the webhook (for example, Zapier, Make, HubSpot, Salesforce, or a custom script). These systems typically maintain a delivery history where you can see each request's status code and optionally replay events that failed.

**Note:** Clay does not retry deliveries it rejects. A payload rejected with `429` or `400` won’t create a row. Use the sender’s delivery log to identify the rejected request. A `202` response means Clay queued an accepted request for processing. See [Why aren't any rows arriving in my webhook table?](#why-arent-any-rows-arriving-in-my-webhook-table) for troubleshooting.

### Why does my webhook source show a higher row count than my table?

The webhook source node in the workbook view shows the **number of records the webhook source currently holds**. This count increases with every accepted payload and decreases when you delete rows from the table, because deleting a row also deletes its webhook record. If you delete every row, the webhook source node shows **No data yet**.

The table node shows the **current number of rows** in your table.

If your webhook source displays more rows than your table view (for example, 162 vs. 92), check for **table filters**. If a filter is active on your table, only the rows matching that filter are shown in the table count. The webhook source count always reflects all stored records, regardless of any filters.

**Note:** Records Clay rejects with a `429` do not appear in either count. See [Monitor webhook limits](#limits) for pacing and retry guidance.

### My webhook is sending data successfully but new rows aren't visible in my table

If your external tool reports a successful delivery (for example, a `200 OK` response from Clay's webhook endpoint) but new rows aren't showing up in your table view, the two most common causes are an **active view filter** hiding the rows or **auto-dedupe rows** silently removing them.

**Active view filter:** Filters in Clay are display-only — they control which rows appear in the current view, but they do not block or drop incoming webhook data. Every accepted payload creates a row in your table regardless of any active filters. Rows that don't match the filter criteria are still stored; they simply don't appear in the filtered view.

**To check for an active filter:** Look at the table toolbar — when a filter is active, you'll see a number badge on the filter icon and the row count will display as **X/Y rows**, where X is the filtered count and Y is the total. Open the filter panel and click **Clear filters** to remove all active filters and see every row.

**Auto-dedupe rows:** If **Auto-dedupe rows** is enabled on the table and a webhook payload arrives with a value in the dedupe column that already exists in the table, Clay accepts the request and returns `200 OK` — but the new row is immediately removed by deduplication and never appears in the table. This is especially easy to miss because your sending tool shows a successful delivery even though no row was created.

To check whether auto-dedupe is removing your rows:

1. Open **Table settings → Edit table settings** (or click the gear icon in the top toolbar) and look at the **Deduplication** section. If **Auto-dedupe rows** is toggled on, note which column is selected as the dedupe column.
2. Check whether your incoming payloads contain a value in that column that already exists in the table.
3. To see rows that were removed by auto-dedupe, open the **History** panel (bottom-right of the table) and select **Row deduplication**.

**To fix it,** open **Table settings → Edit table settings → Deduplication** and choose one of:

- **Toggle auto-dedupe off** — every incoming webhook payload creates a new row, with no deduplication.
- **Change the dedupe column** to a field that is unique per event (such as a message ID or event timestamp), so only true duplicate records are removed.
- **Switch from Keep oldest row to Keep newest row** — when a duplicate arrives, the existing row is replaced by the new one instead of being discarded. Note that the replacement row starts empty, so any enrichment columns will re-run on it and consume credits.

**Note:** A simple test payload like `{"test": "hello"}` will always create a row even when auto-dedupe is enabled — because it contains no value in the dedupe column, and blank dedupe column values are always skipped by auto-dedupe. If your test payload creates a row but your real payload does not, auto-dedupe is the likely cause.

If you clear the filters and auto-dedupe is not the cause, see [Why aren't any rows arriving in my webhook table?](#why-arent-any-rows-arriving-in-my-webhook-table) for configuration-level troubleshooting.

A table webhook usually returns `200 OK` to acknowledge a request. If it returns `202 Accepted`, Clay queued the payload for validation and processing. Check the table or sender logs when investigating a missing row. An acknowledgement does not confirm that a row is visible or that enrichments ran.

### Why aren't any rows arriving in my webhook table?

If your webhook isn't creating rows — even on a brand-new webhook that has never received a submission — check these common causes:

1. **Missing or unsupported `Content-Type` header** — Clay's webhook endpoint accepts two JSON content types: `application/json` and `application/vnd.api+json` (the JSON:API media type used by platforms such as Outreach). Any other content type causes the request body to be silently ignored — the request is accepted but the row arrives with empty data. Make sure every request uses one of these accepted headers:

   ```
   -H "Content-Type: application/json"
   ```

   For JSON:API senders (such as Outreach), use:

   ```
   -H "Content-Type: application/vnd.api+json"
   ```

2. **Incorrect URL** — If the response reports **Invalid webhook URL**, see the [404 response guidance](#what-http-responses-does-a-monitor-webhook-return).

3. **Missing or wrong authentication token** — If the webhook source requires a token, Clay returns `401 Unauthorized` when the request omits the `x-clay-webhook-auth` header or sends the wrong token. To replace a lost token, use **Refresh auth token** in the webhook source settings and update the sending system.

4. **Record limit reached** — Check your sending system’s delivery log for a `403 Forbidden` with the message `Record limit reached for webhook`. See [Limits](#limits) for ways to resume delivery.

**Quick isolation test:** To confirm whether the issue is in your request or on Clay's side, try the simplest possible payload:

```
curl -X POST YOUR_CLAY_WEBHOOK_URL \
  -H "Content-Type: application/json" \
  -d '{"test": "hello"}'
```

If a row appears for the simple test but not for your real payload, the issue is either in your real request's formatting, headers, or auth token — or **auto-dedupe is removing rows** whose dedupe column value already exists in the table. A simple `{"test": "hello"}` payload always creates a row even when auto-dedupe is on, because blank dedupe column values are skipped. See [My webhook is sending data successfully but new rows aren't visible](#my-webhook-is-sending-data-successfully-but-new-rows-arent-visible-in-my-table) for how to diagnose and fix auto-dedupe. If no row appears on a brand-new webhook, contact support.

### What HTTP responses does a Monitor webhook return?

| Status | What it means | What to do |
| --- | --- | --- |
| `200 OK` | Clay acknowledged the payload. | Check the table for the row or enrichment results. |
| `202 Accepted` | Clay queued the payload for validation and processing. | Check the table after processing. If the row still doesn’t appear, use the [missing-row troubleshooting steps](#my-webhook-is-sending-data-successfully-but-new-rows-arent-visible-in-my-table). |
| `400 Bad Request` | **Invalid webhook data** means the body was not a JSON object or array. **Webhook data size limit exceeded** means the JSON payload exceeds the webhook’s data limit. Clay can also reject an invalid idempotency key. | Send a JSON object or array with a supported `Content-Type`. For a size error, trim unused fields. For a header error, check the [idempotency key format](#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows). |
| `401 Unauthorized` | **Missing auth token** or **Invalid auth token** means the webhook requires a token and the request omitted it or used the wrong one. | Check the `x-clay-webhook-auth` header against the token for that source. If the token was lost, refresh it in Clay and update the sender. |
| `403 Forbidden` | If the message is `Record limit reached for webhook`, the source is full. | Restore capacity before resending. See [Limits](#limits). |
| `404 Not Found` | Clay could not find a webhook source matching the URL. | Copy the full URL from the intended table’s **Monitor webhook** source settings and update the sender. If you duplicated the table, check [which webhook URL to use](#what-happens-to-my-webhook-url-if-i-duplicate-a-table). |
| `413 Payload Too Large` | The request exceeds the HTTP body size limit. | Reduce the payload size before resending. |
| `429 Too Many Requests` | **Too many requests. Wait a bit and retry.** means the webhook throughput budget is exhausted. | Wait at least as long as `Retry-After` indicates, then retry that delivery with exponential backoff. Pace traffic across senders that share the workspace limit. |
| `500 Internal Server Error` | A server failed while handling the delivery. Clay can report **Unable to process data for webhook**. | Check the failed request’s destination and see [Troubleshooting webhook failures](#troubleshooting-webhook-failures-500-and-525) before resending. |
| `525 SSL handshake failed` | Cloudflare could not establish a TLS connection to the destination’s origin. | Check which hostname returned the error and contact the team that operates it if the error persists. |

A `2xx` response acknowledges the request. Check the table to confirm what was stored and which enrichments ran.

### Troubleshooting webhook failures (500 and 525)

1. Open the sender’s delivery log and check the failed request’s hostname, status, and timestamp. If it was sent to a Clay webhook, check [Clay Status](https://status.clay.com/) for an incident. If the failed request went to an endpoint you operate, check that endpoint’s server logs. For a [Cloudflare 525](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/), check the origin’s TLS logs at the time of the request or contact the endpoint owner.
2. Check whether the event already appears in the destination table before resending. Retry only failed or missing events from the sender, after a delay. Where supported, reuse the original [idempotency key](#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows) to prevent a duplicate. On tables with auto-delete, check delivery and downstream results before retrying because webhook idempotency keys are unavailable.
3. If a Clay endpoint keeps returning 500 or 525, share the status, timestamp with time zone, and any request ID or Cloudflare Ray ID with Clay Support. Keep webhook URLs, auth tokens, and payloads out of the report.

### Can I restrict a Monitor webhook to specific IP addresses?

Monitor webhook table sources do not offer inbound IP allowlisting. To authenticate requests, enable the source’s optional `x-clay-webhook-auth` token and store it in your sending system’s secrets manager. If a token is exposed, refresh it in the source settings and update each system that sends to that URL. See [Creating a table with webhook](#creating-a-table-with-webhook).

### How can I tell which webhook source a row came from?

Clay records which webhook source sent each row at ingestion time, so you can filter the table by source without any extra setup.

**Note:** The **Webhook** filter field only appears in the filter panel if this table has at least one webhook source directly connected to it. If you open the filter panel and don't see a Webhook field, this table has no webhook source attached — rows may be arriving from another Clay table (via Send Table Data) that itself has a webhook source.

**To filter by webhook source:**

1. Open the filter panel (click the filter icon in the table toolbar).
2. Set the field to **Webhook**, the condition to **is from source**, then pick a source from the dropdown. The dropdown lists every webhook source connected to this table by name.
3. The table now shows only the rows that arrived from that source. Switch the dropdown to a different source to see its rows instead.

**To show the source on each row as a column (optional):** Include a field such as `"source": "webhook_a"` in the payload and [map it to a column](#map-webhook-fields-to-columns).

### How do I find which table a webhook URL belongs to?

There is no in-app search to look up a Clay table by its webhook URL. If you have a webhook URL from an external system and need to identify which Clay table it's connected to, start by reading the name inside the URL, then confirm the match in the table's source settings or ask support.

**Read the source name in the webhook URL:** A Clay webhook URL has the format `https://api.clay.com/v3/sources/webhook/<source-name>-<unique-id>`. The text after `/sources/webhook/` and before the unique ID at the end is the name the webhook source had when it was created, in lowercase with hyphens instead of spaces. Use that name as a clue to which table you're looking for:

- **URL starts with `/sources/webhook/pull-in-data-from-a-webhook-`:** The webhook was created with the default source name, **Pull in data from a Webhook**, and a new table created with that source gets the default name **Pull in data from a Webhook Table** unless someone renamed it. Look for tables with that name in your workspace. Because it's the default name, more than one table may have it, so check each one's URL.
- **URL contains other words:** The webhook source was given a custom name at creation. For example, `.../sources/webhook/hubspot-mql-ingest-<unique-id>` points to a webhook source created with the name "HubSpot MQL ingest". Look for a table or webhook source with that name.

The name in a webhook URL never changes after the webhook is created. If the table or webhook source was renamed later, the URL still shows the original name. The unique ID at the end of the URL is what identifies the webhook, so always confirm a match by comparing the full URL in the table's source settings, as described below.

**Check manually (small workspaces):** The webhook URL for any table is always visible in its source settings — not just when the webhook is first created. To view a table's webhook URL: open the table, hover over the webhook source column header, and click the **Edit source** icon that appears. The source settings panel opens showing the full URL. Check each of your webhook tables this way and compare the URL against the one you're looking for.

**Contact support (large workspaces):** If you have too many webhook tables to check one by one, contact Clay support with the URL — the team can look it up on your behalf.

**Tip:** To avoid this situation in the future, give each webhook a descriptive name when you create it (for example, "HubSpot MQL ingest" or "Salesforce lead flow"). The name you give the webhook source at creation appears in its webhook URL, so a clear name makes it easy to match a URL back to the right table later.

### What happens to my webhook URL if I duplicate a table?

When you duplicate a table that has a webhook source, Clay copies the table's **columns** but does not copy the webhook source itself. The duplicate starts with no source attached — it will not receive any incoming data until you add a source to it manually.

The original table's webhook URL and source continue working exactly as before — duplication does not affect them.

To start receiving data in the duplicate, add a new webhook source to it: in the duplicated table, click **+ Add source**, choose **Monitor webhook**, copy the new URL Clay generates, and update your sending system (for example, Zapier, Make, or a custom script) to POST to that new URL.

Copying a whole workbook as a template handles webhook sources differently. See [Share workbooks and tables as templates](workbook-table-sharing-guide.md).

### Does Clay prevent the same webhook record from being processed more than once?

**Not by default — unlike CRM sources, webhooks do not deduplicate by record identity unless you send an idempotency key.** Without the `X-Clay-Webhook-Idempotency-Key` header (see [Use an idempotency key to stop retries from creating duplicate rows](#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows) below), every HTTP POST creates a new row, regardless of whether identical data already exists in the table. Clay assigns each incoming payload a fresh unique identifier, so sending the same contact or event a second time will create a second row and trigger enrichments again.

This is different from CRM sources such as HubSpot and Salesforce, which track every record they have ever imported and automatically skip any record they have already seen — even if you delete the row from the table.

**To prevent the same record from being enriched multiple times,** enable [auto-dedupe](https://www.clay.com/university/guide/table-management-settings#auto-dedupe) on a column containing a unique identifier for your records (such as an email address or a CRM contact ID). When a second submission arrives with the same value in that column, auto-dedupe detects and removes the duplicate row. Use the default **Keep oldest row** option: the new duplicate is deleted before its enrichments run. With **Keep newest row**, the existing row is deleted instead, and auto-run enrichment columns run again on the new row, charging credits each time the same record is re-sent. See [Why did my deduplicated table use more credits than its row count?](table-management-settings.md#why-did-my-deduplicated-table-use-more-credits-than-its-row-count)

**Note:** Auto-dedupe may not catch duplicates when two payloads arrive within milliseconds of each other. See the [simultaneous insert limitation](https://www.clay.com/university/guide/table-management-settings#auto-dedupe) in the auto-dedupe docs for details and workarounds.

### Use an idempotency key to stop retries from creating duplicate rows

If your sending system retries the same event (for example, after a timeout or a `429` response), you can stop each retry from adding another row by sending an idempotency key. Add the optional `X-Clay-Webhook-Idempotency-Key` header to your webhook requests, with a value that is unique per event — for example, an order ID or event ID from your sending system:

```
curl -X POST YOUR_CLAY_WEBHOOK_URL \
  -H "Content-Type: application/json" \
  -H "X-Clay-Webhook-Idempotency-Key: order-123" \
  -d '{"order_id": "order-123", "email": "jane@example.com"}'
```

When a webhook source receives an idempotency key it has already received, what happens depends on where the webhook sends data:

- **Webhook tables:** Clay updates the existing row instead of adding a new one. If the new request body is identical to the one already stored, nothing changes. If the body is different, the row's webhook data is replaced with the new body, and enrichment columns set to auto-run run again on that row, which can consume credits.
- **Workflow webhook triggers:** Clay doesn't start a new workflow run for a key the trigger has already received, and the new request body isn't applied.
- **Tables with [auto-delete](https://www.clay.com/university/guide/auto-delete) turned on:** the idempotency key is ignored, and each request still creates a new row.

Requests without the `X-Clay-Webhook-Idempotency-Key` header always create a new row, one per POST. Idempotency keys are tracked per webhook source, so the same key sent to two different webhook URLs creates a row in each.

**Idempotency key format:** The key must be 1 to 250 visible ASCII characters (letters, numbers, and symbols, with no spaces). If the value is empty, contains a space or a non-ASCII character, is longer than 250 characters, or the header is sent more than once in the same request, Clay returns `400 Bad Request` with the message `X-Clay-Webhook-Idempotency-Key must be 1 to 250 visible ASCII characters` and doesn't store the payload.

### Why are my credits being consumed faster than expected?

When Auto-run is enabled on a table (the default for new tables), each new row that arrives automatically triggers your enrichment columns to run — consuming credits for every row processed. A webhook that receives data at high frequency can therefore drive rapid credit consumption: every incoming payload creates a new row, and Auto-run immediately queues and executes enrichments on that row.

**To stop or slow credit consumption from a webhook table:**

- **Disable table-level Auto-run** — Open table settings (click the `⛭` icon in the toolbar, or click the table name → **Run Settings**), then toggle **Auto-run** off. Enrichments stop running automatically; new rows from the webhook continue arriving but are not enriched until you trigger them manually. When you're ready to process the accumulated rows, re-enable Auto-run and choose **Update cells**, or run columns manually from the column header.
- **Disable Auto-run on specific columns** — In **Edit column → Run settings**, toggle Auto-run off for any enrichment column you don't want firing on every new row. This lets you keep some enrichments automated while pausing others.
- **Add a run condition** — In **Edit column → Run settings**, enable **Only run if** and set a condition (for example, `Email is not empty`). The enrichment only fires when the condition is met, skipping rows that don't qualify and saving credits on those rows.
- **Pause the webhook source itself** — Turning off Auto-run does **not** stop the webhook from receiving new rows — the webhook source and Auto-run operate independently. To stop new rows from arriving entirely, disable the webhook source in your sending system.

See [Auto-run](auto-run.md) for full details on table-level and column-level controls, and [Ways to save Clay credits](clay-credit-conservation.md) for additional cost-management strategies.

### Why did my webhook table receive fewer records than I sent?

If you sent records to a Clay webhook in bulk and some are missing, check the sender’s delivery logs for `429 Too Many Requests`. Clay does not queue requests it rejects for exceeding the [webhook rate limit](#limits). Re-send rejected records from your sending system.

**To get the missing records into your webhook table:**

1.  **Slow down the sending.** Pace requests across your workspace’s active webhook sources to stay within the [shared throughput budget](#limits).
2.  **Retry on `429`.** When Clay responds with `429`, wait at least 1 second (the response includes a `Retry-After: 1` header) and re-send that same record, increasing the wait on each retry. A `200` response means Clay accepted the record.
3.  **Avoid duplicating the records already in the table.** Unless your requests include an [idempotency key](#use-an-idempotency-key-to-stop-retries-from-creating-duplicate-rows), every webhook request creates a new row, so re-sending your full list would duplicate the rows that already arrived. Choose one of these options:
    -   Send only the records that aren't in the table yet.
    -   Turn on auto-dedupe first, then re-send the full list. Open the table name dropdown → **Edit table settings** → **Deduplication**, toggle **Auto-dedupe rows** on, and under **Dedupe via column** pick a column with a unique value per record (for example, **Domain**, an email address or a record ID). Incoming rows whose value in that column already exists in the table are deleted, and by default Clay keeps the oldest row. This setting can't be changed while the table is running. For details, see [Auto-dedupe](table-management-settings.md#auto-dedupe).

**Alternative: import a CSV.** If you'd rather not change your sending script, export the missing records and import them into the same table as a CSV. CSV imports don't go through the webhook endpoint, so the webhook rate limit doesn't apply to them.

### Can Clay replay webhook events that were acknowledged but not processed?

No — Clay does not have a built-in replay function for webhook events. Once Clay returns a `200 OK` for an incoming payload, that acknowledgment is final. There is no admin endpoint, UI control, or automatic retry that can reprocess or re-deliver those events from within Clay.

To recover events that were acknowledged by Clay but did not appear as rows in your table, you will need to **re-trigger them from your source system's delivery logs**. Most webhook senders (HubSpot, Zapier, Make, Salesforce, and others) maintain a delivery history where you can replay or resend individual events. Check your source system's documentation for how to replay past webhook deliveries.

**To prevent data loss going forward,** pace requests within Clay's [throughput limits](#limits) and ensure your source system implements retry logic with exponential backoff for `429` responses.

### Map webhook fields to columns

Open a webhook cell and hover over a field in **Cell details**. Click **Add to column** (or **Add as column**) and create a column or map the field to an existing one. Check the [overwrite behavior](#what-happens-when-i-map-a-webhook-field-to-an-existing-column--and-why-did-my-data-disappear) before choosing an existing column. You can also send a test payload and map its fields from **Edit source** → **Setup mapping** on the webhook column.

A mapped formula column reads the field from each new webhook row. If rows arrive but enrichments are idle, check table-level and column-level **Auto-run** and the enrichment’s [run conditions](conditional-runs.md). If Auto-run was paused, choose **Update cells** to process out-of-date cells when you turn it back on. See [Auto-run](auto-run.md) for the available controls.

### What happens when I map a webhook field to an existing column — and why did my data disappear?

When you click a cell in your webhook column, open **Cell details**, hover over a field, and select **Add to column → Map to an existing column**, Clay changes the destination column's formula to pull from the webhook source. What happens next depends on what was already in that column:

-   **Manually-entered data** (typed directly or imported from a CSV): Clay shows a "Data overwrite" warning before proceeding. If you confirm, all existing values in that column are permanently replaced — the column becomes formula-driven by the webhook field, and rows that didn't arrive via the webhook will show as empty.
-   **Enrichment-based data** (already driven by an enrichment formula): No overwrite occurs. Clay appends the webhook source as a fallback, so the column formula becomes `{{EnrichmentResult}} || {{WebhookField}}`. Existing enrichment-based values are preserved; the webhook fills in where the enrichment is empty.

**To keep existing data while also bringing in webhook data,** don't map to the original column. Instead:

1.  Use **Add as column** to extract the webhook field into a separate new column (for example, "Email from webhook").
2.  Add a [Merge column](https://university.clay.com/docs/table-columns-overview#merge-columns) that references both the original column and the new webhook column — it returns the first non-empty value per row, preserving your original data for older rows while populating from the webhook for new arrivals.

**Note:** Clay's Table Versioning feature can restore a table's column schema and formula configuration from a previous snapshot, but it cannot recover lost manually-entered or CSV-imported cell data values. If you confirmed the overwrite and lost that underlying data, re-import the original source and use the approach above going forward.

### A webhook field isn't showing in the "/" picker when I write a Claygent or Use AI prompt

When you type `/` in a Claygent or Use AI column prompt to reference your webhook data, Clay discovers available sub-fields by sampling rows from the top of the current table view. If a field was added to your webhook payloads after some records had already been received — for example, you started including an `emailDomain` key in your payloads a week after the first submissions arrived — that field may not appear in the `/` picker because the rows sampled (which are near the top of the view) don't contain it yet.

You can confirm this is the case if the field appears in the webhook column's **Setup mapping** panel (click the webhook column header → **Edit source** → **Setup mapping**) but not in the `/` picker when writing a prompt.

**To make the field appear in the picker:**

1.  Sort or filter the table view so that rows containing the missing field appear at the top. For example, add a filter that requires the field to have a value, or sort descending by a date column so the most recent rows (which include the new field) come first.
2.  Hard-refresh the page (Ctrl+Shift+R on Windows, Cmd+Shift+R on Mac).
3.  Open your Claygent or Use AI column, type `/`, and expand the Webhook column — the field should now be listed.

Once the field is selectable in your prompt, you can remove the temporary filter or sort to restore your original view.

**Alternative:** If you frequently need to reference a webhook sub-field in prompts across multiple columns, extract it as a standalone column. Click a cell in the webhook column, open **Cell details**, hover over the field, and select **Add as column**. The extracted column is then always available in the `/` picker without needing to sort the view first.

### My Salesforce sandbox is sending test data to my live Clay webhook table — how do I prevent this?

Clay does not distinguish between production and sandbox Salesforce orgs at the webhook level. When a Salesforce Flow in your sandbox org posts to a Clay webhook URL, it triggers your Clay table the same as a post from your production org — Clay has no built-in mechanism to detect or filter by Salesforce org type.

There are three ways to prevent sandbox test data from entering your live table:

**Option 1 — Add an `IsSandbox` condition to your Salesforce Flow (recommended):**
In Salesforce Flow Builder, add a **Decision** element before the action that posts to Clay. Set the decision rule so the Flow only proceeds to the Clay callout when `{!$Organization.IsSandbox}` equals `False`. The Flow continues to run in the sandbox, but the step that sends data to Clay is skipped — so your live Clay table only receives records from your production Salesforce org.

**Option 2 — Point your sandbox Flow to a separate Clay test table:**
Create a dedicated Clay table with its own webhook URL for sandbox testing (see [Creating a table with webhook](#creating-a-table-with-webhook)). Configure your sandbox Salesforce Flow to post to that test webhook URL instead of the production one. Your live Clay table only receives data from the production Flow; sandbox test records land in the separate test table where they don't affect your live workbook.

**Option 3 — Disable the Flow in your sandbox org when not actively testing:**
In Salesforce, deactivate the Flow in the sandbox org after each testing session. Reactivate it when you need to run tests again. This prevents any accidental sandbox submissions to your live Clay table between testing sessions.

### My Salesforce sandbox (UAT) and production orgs send to the same Clay webhook — can one Salesforce column use a different connection per row?

No. Each Salesforce column in a Clay table, whether it's a lookup or a write-back such as Create Record or Update Record, is tied to the one Salesforce connection you pick from its account dropdown. A Salesforce column can't switch its connection based on a value in the row, so a single column can't write to your sandbox org for some rows and your production org for others.

This comes up when a Salesforce button or Flow exists in both your sandbox (UAT) and production orgs and both post to the same Clay webhook URL. If you switch every Salesforce column between the sandbox and production connections each time you test, you can't keep testing in sandbox while production runs.

To handle sandbox and production rows in one Clay webhook table without reconnecting columns:

1.  **Add an environment field to the webhook payload.** Ask your Salesforce admin to include a field such as `environment: UAT` or `environment: PROD` in the payload each org sends to Clay. Every row in your Clay table then shows which Salesforce org it came from.
2.  **Keep your shared logic in one table.** Enrichments and business logic that don't touch Salesforce stay as single columns that run for every row.
3.  **Duplicate only the Salesforce columns.** Create two copies of each Salesforce lookup and write-back column. Connect one copy to your Salesforce sandbox connection and the other to your Salesforce production connection. To add a sandbox connection, see [Is there a way I can test Salesforce enrichments?](salesforce-integration-faqs.md#is-there-a-way-i-can-test-salesforce-enrichments)
4.  **Add a run condition to each copy.** Open the column's **Run settings** → **Only run if** and check the environment field. For example, the sandbox copy runs only when `environment` is `UAT`, and the production copy runs only when `environment` is `PROD`. See [Conditional runs](https://university.clay.com/docs/conditional-runs) for run condition syntax.

With this setup, each row writes only to the Salesforce org it came from, and your builders can keep testing in sandbox without changing the production columns.

**Alternative: separate webhook URLs.** You can also point the sandbox org at a second Clay table with its own webhook URL (see Option 2 in [My Salesforce sandbox is sending test data to my live Clay webhook table — how do I prevent this?](#my-salesforce-sandbox-is-sending-test-data-to-my-live-clay-webhook-table--how-do-i-prevent-this)). This means your Salesforce admin has to update the sandbox button or Flow, and you have to maintain a second table that duplicates the shared logic. Using an environment field in one table is usually the smaller change.

### How do I send data from multiple Salesforce objects to Clay using a single Named Credential?

When using Salesforce Flows to send data from multiple objects — for example, Account, Lead, and Contact — into separate Clay webhook tables, each Clay table has its own unique `x-clay-webhook-auth` token. Salesforce Named Credentials do not support multiple values for the same header name, so adding all three tokens as separate `x-clay-webhook-auth` entries under one Named Credential will break the callouts for the other tables.

**Recommended approach:** Point the Named Credential at the base domain only, and supply each table's token directly on the Flow callout:

1. Create one Named Credential with the base URL set to `https://api.clay.com` and **no** authentication headers configured on it.
2. In each Flow (Account, Lead, Contact), use an HTTP Callout action that references the shared Named Credential. On the callout action itself — not on the Named Credential — set the full Clay webhook URL as the endpoint and add the `x-clay-webhook-auth` header with that specific table's token.

Each Flow supplies its own token at runtime, so there is no header conflict. The Named Credential handles only the base domain; each Flow manages its own authentication.
