---
title: Credit spend limits FAQ
description: Answering questions about the credit spend limits feature.
last_synced: 2026-12-17T20:49:15.229Z
---

# Credit spend limits FAQ

Answering questions about the credit spend limits feature.

**Credit spend limits** let workspace admins control credit usage by setting spending caps on workbooks, tables and users. This helps teams manage budgets, prevent overspending, and allocate resources across projects and users.

**Note:** This feature is only available for Enterprise Plan.

For a monthly credit error in Claude or ChatGPT, check the [Agent users credit limit](https://university.clay.com/docs/mcp-settings#which-credit-limit-blocked-a-request).

## Who can set and manage credit limits?

**Who can create and modify credit spend limits?**

Only workspace admins can create and modify credit spend limits. While Admins and Editors can both create workbooks and tables, only Admins can control the spending limits applied to them.

**Can Editors set limits on workbooks they create?**

No. To maintain clear governance, only Admins can set credit limits. If an Editor creates a workbook and no default limits exist, the workbook will operate without spending restrictions until an Admin applies one.

**How do limits apply to Viewers?**

Since Viewers can't create workbooks, an Admin must create one on their behalf and set a spending limit for their use.

**Can I cap workbook spend by user or workspace role?**

Workbook credit limits apply to the workbook as a whole. Clay has no separate per-person or per-role cap for workbook usage. To cap several workbooks together, assign them to a shared [credit budget](credit-budgets.md). For usage billed to an individual through an AI tool, the Clay API or the Clay CLI, admins can [set a monthly credit limit in Agent users](mcp-settings.md#setting-credit-limits).

## What can have credit limits?

**What resources can have credit limits applied?**

You can apply credit limits to:

-   Workbooks (primary level)
-   Standard tables
-   Signal tables
-   Campaigns
-   Users, for their usage through MCP, the Clay API and the Clay CLI

Tables and campaigns exist within workbooks, making workbook-level limits the primary control mechanism for them. User limits are set per person, outside any workbook.

**How do I set a limit on a user?**

Admins set user limits on the `Agent users` page, in each user's `Credit limit` column. A user limit covers what that user spends through MCP, the Clay API and the Clay CLI. For step-by-step instructions, see [Setting credit limits](mcp-settings.md#setting-credit-limits).

**What about legacy tables created outside of workbooks?**

Credit limits aren't available for legacy tables created before the workbook architecture. To set a limit for a legacy table, move it into a workbook first.

## How do credit limits work?

**Can Admins set default limits for all workbooks?**

Yes. A workspace default limit applies when a new workbook is created. Setting or changing the default leaves existing workbooks' limits as they are, including workbooks without a limit. Workflows do not inherit this default.

To set a default limit, go to `Settings` → `Budgets` → `Resource limits`, click `Manage default limit`, and enter the new limit. This tab may be unavailable in your workspace. You can still set limits on individual workbooks as described below.

**How do I set a limit on a single workbook?**

Workspace admins can set a credit limit on an individual workbook: open the workbook's overview and click `Manage` next to `Workbook credit limit`. Members who aren't workspace admins can see the workbook's current limit there, but they won't see the `Manage` button.

**Can limits be increased or decreased after they're set?**

Yes. Admins can adjust workbook credit limits up or down at any time.

**How long does a credit limit last?**

Limits are designed with a monthly cadence in mind, aligning with how most enterprise customers plan their budgets and credit usage.

**Does a credit limit pay for the credits it counts?**

No. A credit limit only counts spend, and a credit budget pays for it. Each credit comes out of exactly one budget, and that same credit counts toward every credit limit that applies to it. To set up the pools that pay for credits, see [Credit budgets](credit-budgets.md).

**Does past credit usage count towards the credit limit?**

No — credit limits only apply to usage that occurs after the limit has been set. Any credits spent before the limit was configured will not count towards it.

**What happens when a billing cycle resets?**

Limits don't automatically reset or reapply when billing cycles reset. Admins maintain full control and can modify limits as needed.

**Are limits set as a percentage or fixed number of credits?**

Set the limit as a fixed number of credits. When a workspace default is configured, newly created workbooks inherit that amount.

**Do function calls count against a workbook's credit limit?**

Yes. When a workbook calls a function that consumes credits, those credits are attributed to the calling workbook and count against its credit limit. If the workbook reaches its credit limit, the function will be blocked from running.

## What happens when limits are reached?

**What happens when a workbook hits its credit limit?**

When a limit is reached:

-   All credit-consuming processes stop
-   Cells that tried to run show a **Workbook credit limit reached** error
-   Any recurring spends are canceled
-   Users are notified of canceled processes

**To resolve it**, workspace admins on Enterprise plans will see a **Manage credit limit** button directly on the error and an **Increase spend limit** button on a banner at the top of any table in the workbook. Both open the credit limit editor, where you can raise the cap or remove it entirely by toggling off **Enable workbook credit limit**. Non-admins will see the error message with a prompt to contact their workspace admin.

**Can users request a limit increase?**

Workspace admins on Enterprise plans can raise a limit directly in Clay — either by clicking **Manage credit limit** on the **Workbook credit limit reached** error or from the workbook's settings panel. Non-admin users do not have an in-product way to request an increase; they should reach out to their workspace admin directly.

**What happens if an Admin lowers a limit below what's already been spent?**

If a workbook originally had a 200-credit limit with 100 credits spent, and an Admin lowers the limit to 80 credits, users will immediately see a message that the limit has been reached. Any recurring spends will be canceled, and users will be notified.

**What happens if a source is running when the limit is hit?**

It depends on whether the source itself consumes credits:

-   **Credit-consuming sources** (e.g., list builders like Find People or Find Companies): the source stops running and will not resume until the limit is increased or credits are replenished.
-   **Standard webhook sources**: data ingestion continues uninterrupted — incoming rows still appear in your table even when the limit is reached. Only the downstream enrichment columns that consume credits will stop processing those rows.

So if you use a webhook to bring data into Clay (for example, from RB2B or another integration), new rows will keep flowing in even after the credit limit is hit. The enrichment steps on those rows won't run until credits are available again.

For an Audiences signal that stops with **Credit balance too low**, see [Signals in Clay](signals.md#why-did-my-signal-stop-with-credit-balance-too-low).

## Notifications and communication

**Who receives notifications when a workbook approaches or hits its limit?**

Notifications are sent to:

-   Workspace Admins (who can modify limits)
-   Any users explicitly added to that specific workbook

Notifications will be delivered via both email and in-product UI across various surfaces.

**Is there an automated alert for my workspace's overall credit spend?**

Yes, for Enterprise plan workspaces. Clay's [credit spike alerts](/docs/credit-usage#credit-spike-alerts) proactively notify all workspace admins by email when an unusually high burst of credit spend is detected relative to your plan's monthly allocation — for example, from a misconfigured table or an accidental full-table rerun. A 24-hour cooldown prevents repeated notifications for the same sustained spend period. Detected spikes also appear as markers on the balance and spend breakdown graphs in `Settings → Usage` so admins can see exactly when a spike occurred and investigate what drove it.

The notifications above are for workbook-level credit spend limits only — they fire when a specific workbook reaches its configured cap.

To manually monitor your monthly credit balance at any time, go to **Settings → Usage**. The Usage Dashboard shows your remaining Data Credits and your current billing period end date. For a detailed breakdown of credit consumption, see [Credit usage](/docs/credit-usage).

## Credit budgets

**What's the difference between credit spend limits and credit budgets?**

**Credit spend limits** (covered in this guide) set workbook-level spending caps — admins define a maximum credit amount for each workbook, and all tables and campaigns within it share that cap.

[Credit budgets](credit-budgets.md) are shared spending pools available on Enterprise. Admins can assign access to users and groups. Workbooks and workflows assigned to a budget draw from it.
