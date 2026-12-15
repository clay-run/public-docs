---
title: Sculptor
description: Your go-to-market co-pilot
last_synced: 2026-04-26T01:40:38.269Z
---

# Sculptor

Your go-to-market co-pilot

Sculptor helps you build, edit, and analyze Clay tables and write prompts in [Claygent Builder](claygent-builder.md). For help building workflows or finding leads from Home or Search, see [Clay’s global agent](global-agent.md#global-agent-vs-sculptor).

## Using Sculptor

1.  **Open Sculptor.** In a table, click `Chat with Sculptor`.
2.  **Describe what you want to do.** For example, ask Sculptor to rank a list of Canadian franchisors by number of locations. Name any existing columns it should use.
3.  **Review and refine the suggestions.** Reply in chat to adjust what Sculptor proposes, then review any new columns before applying them. See [Sandbox mode](#sandbox-mode) for how to publish proposed changes.

## Chat history

Sculptor saves your conversation history so you can view and continue previous sessions. Click the **chat history** button (clock icon) in the Sculptor panel to browse past conversations.

History is scoped to the surface you're currently working in:

-   **Table Sculptor** — only shows conversations from the table you are currently viewing.
-   **Claygent Builder** — only shows conversations for the Claygent you are currently viewing.

Sculptor conversations cannot be deleted or cleared — there is no control to remove individual conversations or clear the history list in bulk. They are retained so you can return to any previous session at any time.

## Best practices

-   **Go step by step.** Sculptor does best when handling a problem one element at a time.
-   **Provide context.** Sculptor performs best when you include details, examples, and framing.
-   **Check your work.** All results are inspectable—review and validate before scaling.
-   **Use Sculptor as a strategist.** Treat it like a partner to help shorten your learning curve, navigate complex systems faster, and accelerate iteration.

## Extracting values from an enrichment column

In your table, open `Chat with Sculptor` and name the enrichment column, the values you want, and the format for the new column. For example, ask: “Count the locations in the Cognism Location column and return a number,” or “List the location names from that column, separated by commas.”

Sculptor can propose a formula column to extract or count nested values. Check the results on a few rows, including a row with an empty result if you have one. If the change opens in [sandbox mode](#sandbox-mode), use `Review changes` to publish it.

## Sandbox mode

By default, when Sculptor builds new columns for your table, it automatically puts the table into [sandbox mode](https://www.clay.com/university/guide/sandbox-mode) first. This gives you a chance to review and validate the new columns before they go live—reducing unintended credit burn and giving you more control over changes.

> **Important:** To save Sculptor's proposed columns to your live table, use the **Review changes** button — do _not_ click **Exit Sandbox**. Clicking **Exit Sandbox** will discard all of Sculptor's proposed changes without publishing them.

Once Sculptor adds columns and sandbox mode is active:

1. Review the proposed columns in sandbox mode using a small set of test rows. The **All data** tab shows a **View-only** indicator while sandbox is active — this is expected and means your production table is protected while you test.
2. Click `Review changes` — visible in the tab bar above your table, to the right of the "Test data" / "All data" switcher — to see a summary of all structural column updates.
3. When ready, click `Publish and run` to apply the changes to your full table, or `Publish and don't Run` to sync the configuration without immediately running all rows.

For more on how sandbox mode works, see [Sandbox mode](https://www.clay.com/university/guide/sandbox-mode).

### Turning off sandbox mode for a Sculptor chat

Automatic sandbox mode is a per-chat setting in in-table Sculptor, and it's on by default for every new and existing chat. To have Sculptor edit your live table directly in a chat:

1.  In the Sculptor chat, click the **View conversation settings** icon in the chat header. The **Conversation settings** panel opens.
2.  Turn off **Use sandbox mode for edits**.

With the switch off, Sculptor no longer creates a sandbox copy before it changes your table in that chat — its edits apply to your live table. The setting applies only to the current chat: new chats start with **Use sandbox mode for edits** turned on again.

If your table already has an active sandbox, Sculptor keeps working in that sandbox even with the switch off, because the live table is locked while a sandbox exists. Publish or exit the sandbox first if you want Sculptor to edit the live table.

## Analyzing a table

`Analyze` mode lets you query any Clay table using natural language to uncover trends and insights. Ask questions in plain English, and Sculptor will analyze your entire table to identify patterns, outliers, and strategic insights you can export as reports.

### How to use `Analyze` mode

1.  **Open Sculptor.** From within any table, click `Chat with Sculptor` → `Analyze`.
2.  **Ask analytical questions.** For example:
    -   "What are the common characteristics of my highest-value customers?"
    -   "Which market segments have the most opportunity?"
    -   "What were the top reasons for closed-lost deals last quarter?"
    -   "What's my data enrichment match rate by provider?"
3.  Review the analysis. Sculptor will query your table and present insights with visualizations and explanations.
4.  Export your findings to Notion or as a PDF.

## Use cases and examples

The following table covers common Sculptor use cases and key notes for each.

| Use case | Notes and caveats |
| --- | --- |
| List building | Enrich or prioritize a prospect list in your table. To source a new list, use [Find leads](global-agent.md#global-agent-capabilities). |
| Data enrichment | Once your table is set up, Sculptor excels at recommending the right enrichments and generating Claygent prompts tailored to your workflow. |
| Building co-pilot | A great first pass before turning to GTME, EGS, or Support. Sculptor can troubleshoot errors, analyze patterns in your data, and even conduct research directly within your table. |

| Team / Function | Challenge | Potential Sculptor Solution |
| --- | --- | --- |
| Enterprise Sales Enablement | Estimate the total addressable market for Canadian franchisors. | Identify multi-location businesses, rank by growth, and flag high-intent accounts. |
| Marketing Operations | Research competitors to inform outreach. | Add research columns and summarize findings. |
| Revenue Operations | Find stakeholders in target cities within our ICP. | Rank local companies and surface decision-makers. |

## Sculptor limitations

While Sculptor is powerful, there are a few things to keep in mind:

-   **Weekly conversation limits apply** — See [Weekly Sculptor conversation limits](#weekly-sculptor-conversation-limits) for the table and Claygent Builder limits.
-   **Daily limits apply when testing actions and code via Claude** — When using Sculptor through the [Clay connector in Claude](https://university.clay.com/docs/using-clay-in-claude), you can test-run Clay actions directly up to **25 times per day** per user, and test-run code snippets up to **10 times per day** per user. Limits reset after 24 hours. If you hit a limit, you'll see a message like "You can only test-run Clay actions directly 25 times a day — add the action to a workflow node or table column and run it there instead." Production workflow runs are not affected by these limits.
-   **Supported sources are limited** — Sculptor can only generate sources using companies, people, jobs, Google Maps, CSV imports, or web search. If you want to use a different source, you'll need to manually create it before using Sculptor.
-   **No direct CRM integration (yet)** — Connections must be set up manually for now.
-   **Natural language search finds new prospects, not existing data** — When you describe your ideal customer profile in plain English in Find leads, Clay searches its proprietary database to surface net-new companies and people. This natural language search does not filter or build segments within your existing Audiences or CRM data — it is a prospecting tool for finding new contacts, not a query tool for searching records you already have.
-   **Cross-table operations are limited** — Advanced linking and workflows are still in development.
-   **Column modifications use sandbox mode by default** — Sculptor adds new columns to existing tables via [sandbox mode](#sandbox-mode) rather than writing directly to your live table. You'll need to review and publish those changes using the **Review changes** button. To skip sandbox mode in a chat, turn off **Use sandbox mode for edits** in **Conversation settings** — see [Turning off sandbox mode for a Sculptor chat](#turning-off-sandbox-mode-for-a-sculptor-chat).
-   **Sculptor can edit AI columns and formula columns, but not action/enrichment or basic columns.** If you ask Sculptor to update an existing AI column or formula column, it can edit it in place. However, action/enrichment columns (including Claygent action columns) and basic columns cannot be edited after creation — in those cases, Sculptor creates a new column with the requested changes instead. The new column appears to the right of your current columns — **scroll right** in your table to find it as a pending suggestion. To update an action/enrichment or basic column directly, click into that column and edit it yourself.
-   **Feature gaps** — Signals tables aren't currently supported.
-   **Data boundaries apply** — Only processes data you provide or data from supported sources and enrichments.

## Troubleshooting

### Suggested column card doesn't appear

When Sculptor proposes a new column but the suggestion card isn't visible, it typically means Sculptor described the action without fully completing it. Sculptor has built-in detection for this situation — the most reliable fix is to **ask Sculptor where the suggestion is** (for example: _"Where is the column you just suggested?"_ or _"I don't see the suggestion card"_). Sculptor will detect that the suggestion is missing and automatically attempt to complete it.

If that doesn't resolve it, a few additional things to try:

-   **Give the column a unique name.** Ask Sculptor to name the column something slightly different (for example, adding `-v2`) to force it to create the column fresh rather than getting stuck on the previous attempt.
-   **Start a new Sculptor conversation.** If the current chat isn't making progress, start a fresh conversation and restate your goal. Start it from `Chat with Sculptor` in your table.

### Sculptor is slow to respond or times out

Sculptor includes your table's schema and field configuration with every message it sends. As your conversation grows, all prior messages are included in each new request — so longer threads mean slower responses. If you're experiencing delays or frequent timeouts:

-   **Start a fresh Sculptor conversation.** This is the most reliable fix. Long chat threads accumulate history that adds to processing time. Start a new `Chat with Sculptor` session to clear the accumulated context.
-   **Keep prompts shorter and more focused.** Ask for one thing at a time rather than large multi-step requests — this reduces processing time and tends to produce more accurate results.
-   **Try a different browser or incognito mode.** This rules out local caching or browser extension issues.

If Sculptor is consistently slow regardless of conversation length, this is a known performance area the team is actively improving.

### Weekly Sculptor conversation limits

When conversation limits apply to your workspace, you can start up to **20 in-table Sculptor conversations** and **100 Claygent Builder conversations** per rolling seven days. Each limit is shared across the workspace. A conversation counts when someone sends its first message and drops out of the count seven days after it started. You can keep sending messages in an existing conversation after you reach the limit.

Sculptor's chat panel shows a message when you reach the limit. It has no counter for remaining conversations. To continue an existing chat, open the **chat history** button in the same table or Claygent. If you need an exception for your workspace, contact support.

### I asked Sculptor to update an existing column but can't find the changes

Sculptor can edit existing AI columns and formula columns in place. However, if you asked it to update an action/enrichment column (including Claygent action columns) or a basic column, those column types can't be edited after creation — Sculptor creates a new column with the requested changes instead.

To find Sculptor's proposed column:

-   **Scroll right** in your table. The new column is added to the right of your existing columns as a pending suggestion.
-   Click **Review changes** in the tab bar above your table to see a summary of all proposed columns.

To update an action/enrichment or basic column directly without creating a new one, click into that column's header and edit it yourself.

### Sculptor keeps entering sandbox mode when I add a column

This is expected behavior — by default, Sculptor uses sandbox mode whenever it adds new columns to an existing table, rather than writing directly to your live table. This gives you a chance to review proposed changes before they go live.

To apply the proposed column to your table:
1. **Do not click Exit Sandbox** — this discards all of Sculptor's proposed changes without publishing them.
2. Click **Review changes** (visible in the tab bar above your table, to the right of the "Test data" / "All data" switcher) to see a summary of the column updates.
3. Click **Publish and run** or **Publish and don't run** to apply the changes to your full table.

If you'd prefer Sculptor to edit your live table directly, open **Conversation settings** in the Sculptor chat (the **View conversation settings** icon in the chat header) and turn off **Use sandbox mode for edits** for that chat — see [Turning off sandbox mode for a Sculptor chat](#turning-off-sandbox-mode-for-a-sculptor-chat). You can also add a column directly without going through sandbox by using the **Add enrichment** or **+** button in your table toolbar.

### My search only shows 50 rows

You may see 50 rows in a search preview, in sandbox mode, or after importing search results. Check which view you’re in to find the cause.

**In a search preview with a Continue button:** The search results preview is limited to 50 rows. This is a preview only — it does not cap how many records are imported. Clicking **Continue** starts importing the matching rows into your table. The button shows the total count (for example, *"2,400 results will be imported"*) so you can confirm the full number before proceeding.

**In your table after the search runs (with the Sandbox Mode badge visible):** If your table is in [Sandbox Mode](https://www.clay.com/university/guide/sandbox-mode) — shown by the **Sandbox Mode** badge in the toolbar — it is capped at a maximum of 50 rows. This is expected behavior and not a search error. Your full results exist in the production table.

To access all your results from sandbox:

-   **To check the full row count without publishing:** Click the **All data** tab in the tab bar above your table. The production table is read-only while sandbox is active, but you can see the total number of rows there.
-   **To run your workflow on all rows:** Click **Review changes** → **Publish and run**. This publishes your Sculptor-built columns to the production table and runs them across all matching rows.

**In your table after publishing (no Sandbox Mode badge visible):** When a search is set up and published, Clay immediately adds the first 50 matching rows to the table as a fast preview, then runs a background export to bring in the full result set. If the background export takes too long to finish — for example, because your search uses a large keyword list or filters across several fields at once — it can time out before completing, leaving the table with only those initial 50 rows.

To fix this, simplify your search so the query can complete in time:

-   **Search one field instead of several.** Applying keyword filters to both the bio/about section and every job description simultaneously increases query time — pick whichever field is most likely to surface relevant results.
-   **Trim your keyword list.** Reduce to your 6–8 most distinctive terms rather than an exhaustive list of 20 or more.
-   **Split into multiple searches.** If you need broad coverage — for example, a long list of schools or companies — break it into two or more searches with smaller filter sets and merge the results in a single table.

## FAQs

### **When should I use Sculptor instead of building manually?**

Use Sculptor to plan and build enrichments in a table, write formulas, or draft a prompt in Claygent Builder. You can edit the table or the Claygent directly as you work.

### When should I _not_ use Sculptor?

-   **When you're building on a feature that's not yet supported, such as Signals or Clay Sequencer.**
-   When you want to build a workflow on the canvas. See [Workflows](workflows.md#building-a-workflow) for the available ways to build.

### **What Clay surfaces does Sculptor support?**

**✅ Full Support**

-   **AI Columns** — Read, recommend, configure, preview ("Use AI" columns only; Claygent and Image Generation columns do not support preview)
-   **Formulas** — Read, recommend, configure (no preview)

**🟡 Partial Support (Read / Recommend only)**

-   **Enrichments** — Read & recommend (configuration coming soon)
-   **Waterfalls** — Read, recommend, and configure when building new tables; cannot edit existing waterfall configurations after creation.
-   **Credits Estimation** — Tracks spend
-   **CRM / Webhook Sources** — Read only
-   **Signals** — Read only

**🔜 Limited or Coming Soon**

-   **Sources (CPJ, CSV)** — Config reading only; full support coming soon
-   **Run Conditions** — Read and configure on new columns; when Sculptor sets a run condition automatically, review it in column settings before running at scale to ensure it matches your data.
-   **Message Drafting** — Not yet supported
-   **Filters & Sorting** — Not yet supported

### What table sources does Sculptor connect with?

Sculptor works with these sources:

-   **Find Companies**
-   **Find People**
-   **Find Jobs**
-   **Google** **Maps**
-   **CSV Import**
-   **Web Search**

For Google Maps searches that start a workflow, see [Workflow triggers](workflows.md#triggers).
