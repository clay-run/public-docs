---
title: Clay API & CLI
description: How to access Clay's data and enrichments programmatically using the Clay CLI and Public API, including setup, plan limits, and available features.
last_synced: 2026-12-02T14:12:04.148Z
---

# Clay API & CLI

Access Clay's data and enrichments programmatically with the Clay CLI and Public API — no UI required.

Clay's Agent Plugin lets you use Clay programmatically — from coding agents, terminals, and backend systems — without working in the UI. With the API and CLI, you can run searches over Clay's GTM dataset, call Clay enrichment functions, and build Workflows, all using Clay's existing integrations and data infrastructure.

**Note:** Clay's Agent Plugin is in open beta.

## Getting started

### Install the Clay plugin

Copy and paste this into any coding agent (Claude Code, Codex, Cursor, etc.)

`Set up the Clay plugin by following the steps in <https://github.com/clay-run/agent-plugins>   `

Your agent will install the plugin, put `clay` on its PATH, and sign you in. The same prompt works regardless of which coding agent you use.

For the full CLI quickstart, Public API setup, code examples, and guides for Searches, Routines, and Workflows, see [**developers.clay.com**](https://developers.clay.com/).

### Troubleshoot a CLI sign-in that does not save

After approving sign-in in your browser, run `clay whoami` in the same environment where you ran `clay login`. If `clay login` reported `Could not write`, make the Clay config directory writable by your user or set `CLAY_CONFIG_HOME` to a writable directory you own, then sign in again. Use the same setting in terminals and jobs that need the saved session.

If login reported `network_timeout`, check your connection to Clay and retry. See [CLI authentication and environment variables](https://developers.clay.com/concepts/cli-basics) for device sign-in and config paths.

## What you can do

Agent Plugin has two primary features:

-   **CLI** — Build GTM workflows in natural language from coding agents (including Claude Code, Codex, and Cursor).
-   **Public API** — Access data from Clay or 200+ vendors in the data marketplace. Trigger functions, Claygents, or workflows.

Both paths consume the same credits and actions as equivalent in-product work. There is no additional cost to use the Agent Plugin.

The platform has three core primitives:

-   **Searches** — Find companies and people using structured filters over Clay's GTM dataset. Learn more about Searches in [this video walkthrough](https://www.loom.com/share/6a125988c8b14b89aded2e75b8265d5c).
-   **Routines** — Run Clay-managed functions, custom functions, and Workflows for enrichment, research, scoring, routing, and other repeatable GTM logic. Learn more about functions in [this video walkthrough](https://www.loom.com/share/7050c0b62b0648a984d6438112d02985).
-   **Tables** — Read data from known Clay tables. [Structured queries](https://developers.clay.com/tables) require API table sync, an Enterprise feature.

From the CLI, you can also build and edit [Sequencer](/docs/getting-started-with-sequencer) sequences, run variant tests, read sequence analytics, and export a sequence's events to a CSV file. Publishing a workflow with the `clay workflows publish` command also launches the draft sequences its `Add person to sequence` steps add people to, unless you pass `--no-launch-sequences`. To launch, pause, or resume a sequence on its own, use the Clay app.

**Note:** The CLI and API are currently supported on Mac and Linux. Windows is not supported in open beta.

### Export Sequencer events from the CLI

You can export a sequence's email events to a CSV file on the stable CLI.

1.  Run `clay sequences events export start <sequence-id>`. You can narrow the results with `--start-date` and `--end-date` (YYYY-MM-DD), `--timezone` (defaults to UTC), `--event-types` (a comma-separated list such as `email_reply,email_bounce`), and `--variant-id`. Add `--include-content` to include email body and reply text columns.
2.  Add `--wait` to wait for the export. Without it, the command returns an export ID. Use `clay sequences events export get <sequence-id> <export-id>` to check the status later.
3.  When the export is ready, the CLI returns a download link. To save the CSV directly, add `--wait --output <path>` to either command.

The CSV has one row per event. The event types are Sent, Opened, Clicked, Replied, Bounced, Unsubscribed, and Category changed.

#### Export limits

-   Before starting, Clay checks whether the request matches more than 1,000,000 events. If it does, narrow the date range or select fewer event types.
-   A workspace can run up to 3 exports at a time.
-   The download link expires after 24 hours.

## Plan availability and limits

The developer platform is available on current, legacy, free, and trial Clay plans. Some features have their own plan or workspace requirements.

Search results returned through the CLI and Public API count toward a shared workspace quota that is tracked separately from Actions and Data Credits. See [Search result limits](https://developers.clay.com/searches#result-limits) for the per-request, per-search, and per-period limits.

### Checking your search usage

To see how much of your search limit you've used, open the `API and CLI` page in the left sidebar. The `Search usage` card shows the results your workspace has used out of its limit for the current period. A rolling 30-day period shows `Counts the last 30 days`, and a fixed period shows `Resets on` followed by the date it resets.

### What to do when Clay’s API or CLI is rate limited

If the Public API returns `429 Too Many Requests`, wait at least the number of seconds in `Retry-After` before trying again. Spread requests across the workspace’s callers and back off progressively if the limit persists. The CLI reports a rate limit with exit code `4` and can provide the wait in `details.retryAfter`.

The response may say **Rate limit exceeded. Please try again later.**, **Workspace rate limit exceeded**, **Actor rate limit exceeded**, or **Workspace and actor rate limits exceeded**. An actor limit applies to the identity making requests. For a workspace limit, pace requests across callers that share the workspace.

See [Public API rate limits](https://developers.clay.com/public-api/rate-limits) for current limits and retry guidance. If a third-party API returns 429 inside a Clay table, use the [HTTP API integration’s troubleshooting steps](http-api-integration-overview.md#clay-received-a-429-error-from-the-api-too-many-requests). If Clay returns 429 to a sender posting into a table, see [Monitor webhook responses](webhook-integration-guide.md#what-http-responses-does-a-monitor-webhook-return).

### “Authentication failed,” “You do not have access to this endpoint,” or “Workspace scope mismatch”

Check the HTTP status and confirm the request is going to Clay’s Public API.

-   **Authentication failed** or a **401** response: verify that the request carries a valid Clay Public API key in the `clay-api-key` header. Use a key created under [API and CLI → API keys](guide-find-clay-api-key.md).
-   **You do not have access to this endpoint** with **401** or **404**: confirm the endpoint and workspace are available to the caller. Ask the workspace admin to check the caller’s access and the key’s scopes.
-   **Workspace scope mismatch** with **403**: use the workspace for which the credential was issued, or obtain a credential authorized for the intended workspace.

For the response format and other status codes, see the [Public API error reference](https://developers.clay.com/public-api/errors).

### When the CLI reports an annual search limit

Legacy paid workspaces on Starter, Explorer, and Pro can have an annual result quota that resets January 1 UTC. This quota is measured separately from Data Credits. When the CLI returns `quota_exceeded`, check **API and CLI → Search usage** to see whether the request would exceed that allowance. If you still have results left, request a page small enough to fit the remaining quota. See [Search result limits](https://developers.clay.com/searches#result-limits).

### When a paid CLI operation reaches a personal credit limit

If a paid CLI operation reports `Monthly user credit limit reached`, ask a workspace admin to check your individual limit in **Orchestration → Agent users**. The workspace can still have credits available when your personal limit is reached. A `quota_exceeded` error alone can also indicate a different limit, such as the search result quota.

See [MCP settings](https://university.clay.com/docs/mcp-settings#setting-credit-limits) for the steps to adjust the individual limit.

## FAQs

### Does using the API or CLI cost extra credits?

No. API and CLI calls consume the same credits and actions as the equivalent work done in-product. There is no additional cost because work is triggered via the developer platform instead of the UI.

### Does the CLI spend credits during the beta?

The Clay CLI itself doesn't charge for its reasoning: the planning and chat happen in your own coding agent (such as Claude Code or Codex), on your own subscription, not on Clay credits. The November 19 change, when Clay's global agent starts spending data credits on its own work, applies only to the global agent you chat with under `Agent` in Clay, not to the Clay CLI.

What the CLI runs for you does spend credits. Enrichments, functions, and workflow runs started from the CLI are billed at the same rates as running them in a table.

To see what the CLI and the API have spent, go to `Settings` → `Usage` and open the `API` tab. CLI spend appears on its own `CLI` row, and spend from API-key requests (including functions run by your scripts) appears on the `API` row. The API tab isn't broken down by user or API key. See [Credit usage](/docs/credit-usage) for the rest of the dashboard, and [Clay (global agent)](/docs/global-agent#credits-and-pricing) for global agent pricing.

### What's the difference between the Clay Plugin and the Public API?

The Clay Plugin gives agent environments (Claude Code, Codex, Cursor) both Clay's MCP server and the Clay CLI — the fastest path for agent-first and interactive coding workflows. The Public API is better suited for backend services, queue workers, batch jobs, and custom app integrations where you want direct HTTP access without a CLI layer.

### What's the difference between MCP and the CLI/API?

MCP is used by interactive AI assistants (such as Claude Desktop and ChatGPT) using OAuth for conversational access. The CLI and Public API are designed for programmatic, headless, or automated workflows — including scripts, backend services, and coding agents.

### Can I build or write to Clay tables via CLI or API?

No. The CLI builds logic via Workflows, not tables. The [structured table query endpoint](https://developers.clay.com/tables) reads data from known, API-synced Clay tables. There are no current plans to support table building via the developer platform.

### Can I query a table function with structured table queries?

Table functions do not support API table sync, which is required for structured table queries. If a query includes a function table, remove it from the query. To retrieve outputs for calls you start via the API, use the [Routines API results endpoint](https://developers.clay.com/routines/api#read-the-results).

### Can I build Workflows with the API or CLI?

Yes. You can build workflows from the CLI and the Plugin, and they run like any other workflow in your workspace.

### Can I edit a function through the Clay CLI?

Use `clay functions list` and `clay functions get` to inspect functions. Create and edit table functions in the Function Editor in Clay. If your workspace has [workflow functions](workflows.md#workflow-functions) enabled and you have edit access, use `clay workflows nodes` commands to edit the steps of the workflow that backs the function.

### Are credit budgets available via the developer platform?

If credit budgets are enabled in your workspace and you can use more than one, the consent screen for `clay login` lets you [choose a budget for usage billed to you](credit-budgets.md#choosing-a-budget-when-you-connect-an-external-tool). For workflows, use `--budget-id` with `clay workflows create` or `clay workflows update` to set the workflow's own budget. The **Runs** view in Workflows shows run-level credit and Action consumption.
