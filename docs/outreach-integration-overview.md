---
title: Outreach integration
description: AI-powered sales platform.
last_synced: 2026-04-26T01:40:27.028Z
---

# Outreach integration

AI-powered sales platform.

Outreach is a sales engagement platform that helps sales teams automate and optimize their outreach campaigns.

With this integration, you can create and update prospects, look up existing prospect data, add prospects to sequences, and find mailbox IDs in Outreach directly from Clay.

## Enriching data with Outreach

1.  While in a Clay table, click `Add enrichment` and search for `Outreach`.
2.  Under `Integrations`, select one of the Outreach options.
3.  In the modal, you will be asked to `Select Outreach account`.
    -   If you haven't already connected your Outreach account, click `+ Add account` and go through authentication.

### `Action` Update prospect

Use this action to update existing prospect records in Outreach.

-   **ID**
-   **Email**
-   **Basic information like name, company, title, etc. (Optional)**
-   **Address information (Optional)**
-   **Contact preferences (Optional)**
-   **Social media & websites (Optional)**
-   **Additional phone numbers (Optional)**
-   **Campaign & source information like tags, campaign name, event name, etc. (Optional)**
-   **Personal details like date of birth, gender, graduation date, etc. (Optional)**

_Note: The **Owner** field is not supported by Clay's native Outreach "Update prospect" action. To update a prospect's owner from Clay, use an [HTTP API](https://university.clay.com/docs/http-api-integration-overview) column to send a `PATCH` request to the [Outreach Prospect Relationships API](https://developers.outreach.io/api/reference/prospect/prospect-relationships). You can retrieve Outreach user IDs using the [Outreach Users API](https://developers.outreach.io/api/reference/user/paths/~1users/get)._

### `Action` Create prospect

Use this action to create new prospect records in Outreach.

**Inputs**

-   **Email** — To add multiple email addresses to a prospect, enter them comma-separated in the same field (e.g., `email1@domain.com, email2@domain.com`).
-   **Account ID (Optional)** — The Outreach account ID to associate the prospect with. When provided, the prospect is linked to the corresponding account in Outreach.
-   **Basic information like name, company, title, etc. (Optional)**
-   **Address information (Optional)**
-   **Contact preferences (Optional)**
-   **Social media & websites (Optional)**
-   **Additional phone numbers (Optional)**
-   **Campaign & source information like tags, campaign name, event name, etc. (Optional)**
-   **Personal details like date of birth, gender, graduation date, etc. (Optional)**

### Sending emails with `Create prospect`

When using this action, you may want to send emails to your new prospects. You can do this by adding email templates to your table and sending them with custom field inputs.

### `Action` Lookup prospect

Use this action to find and retrieve existing prospect data from Outreach.

**Inputs**

-   **Email (Optional)**
-   **Prospect ID (Optional)**
-   **Include Sequences (Optional)**

### `Action` Add to sequence

Use this action to add prospects to an Outreach sequence.

_Note: Sequences must be "Active" in Outreach for a lead to be successfully added._

**Inputs**

-   **Prospect ID**
-   **Sequence ID**
-   **Mailbox ID** — Outreach's internal numeric ID for the sending mailbox, not the mailbox's email address. The Mailbox ID dropdown in Clay displays each mailbox by its email address but stores the underlying numeric ID. If you need to select a mailbox dynamically based on a sender email column, use the **Lookup mailbox by email address** action first to retrieve the ID — see [Selecting a mailbox dynamically](#selecting-a-mailbox-dynamically) below.

#### Sequence or mailbox missing from the dropdown

Clay caches the **Sequence ID** and **Mailbox ID** dropdown lists in the Outreach `Add to sequence` action for each workspace and connected Outreach account, so the dropdowns open quickly after the first load. When a cached list is more than 15 minutes old, Clay still shows it and reloads it from Outreach in the background. Because of this, a sequence or mailbox you just created in Outreach may not appear in the dropdown right away.

To load the latest list from Outreach immediately, click **Refresh fields** in the header of the **Setup Inputs** section of the action settings panel. The button reads "Refreshing fields..." while it loads, and the new sequence or mailbox appears in the dropdown once it finishes.

#### Selecting a mailbox dynamically

If you have a formula column that outputs a sender email address and want to use it to control which Outreach mailbox sends the sequence, you cannot token the email address directly into the Mailbox ID field — Outreach requires the internal numeric ID, not the email address, and will return an error if you pass an email there instead.

To select a mailbox dynamically:

1.  Add a **Lookup mailbox by email address** enrichment column to your table and point its **Email address** input at your sender-email formula column.
2.  The enrichment returns the matching mailbox's internal ID when a connected mailbox is found.
3.  In your **Add to sequence** column, use **text with tokens** for the Mailbox ID field and select the ID returned by the lookup column — not the email column.
4.  Add a run condition to the **Add to sequence** column so it only runs when the lookup result is not empty. This skips rows where the sender email doesn't match any connected mailbox in your Outreach org.

_Note: The lookup only finds mailboxes that are actively connected in your Outreach org. If a sender email has no matching connected mailbox, the lookup returns an empty result for that row. Check the lookup column's results before enabling the **Add to sequence** action on the full table._

### `Action` Lookup mailbox by email address

Find the mailbox ID for a given email address in Outreach. This is most commonly used to enable dynamic mailbox selection in the **Add to sequence** action — see [Selecting a mailbox dynamically](#selecting-a-mailbox-dynamically).

**Inputs**

-   **Email address**

## OAuth scopes

When connecting your Outreach account, Clay uses optional OAuth scopes to give you fine-grained control over permissions. Learn more about [optional scopes](https://university.clay.com/docs/oauth-optional-scopes).

### Required scopes

These permissions cannot be disabled and are always requested:

-   `users.all` — Read and write all users.
-   `stages.all` — Read and write all stages.
-   `sequenceSteps.all` — Read and write all sequence steps.
-   `sequenceStates.all` — Read and write all sequence states.
-   `sequences.all` — Read and write all sequences.
-   `roles.all` — Read and write all roles.
-   `recipients.all` — Read and write all recipients.
-   `prospects.all` — Read and write all prospects.
-   `opportunityStages.all` — Read and write all opportunity stages.
-   `opportunities.all` — Read and write all opportunities.
-   `mailboxes.all` — Read and write all mailboxes.
-   `events.all` — Read and write all events.

### Optional scopes (enabled by default)

These permissions are requested by default but can be disabled:

-   `tasks.all` — Read and write all tasks.
-   [`taskDispositions.read`](http://taskDispositions.read) — Read all task dispositions.
-   [`taskPriorities.read`](http://taskPriorities.read) — Read all task priorities.
-   [`taskPurposes.read`](http://taskPurposes.read) — Read all task purposes.

### Run settings

-   `Auto-update`
-   `Only run if:` The enrichment will only run if conditions are met. ([Learn more about conditional formulas here!](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101))
