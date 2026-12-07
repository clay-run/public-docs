---
title: MCP settings
description: Connect your Clay workspace to AI tools.
last_synced: 2026-11-19T07:25:33.509Z
---

# MCP settings

Connect your Clay workspace to AI tools.

MCP (Model Context Protocol) is how Clay connects your workspace to AI tools like ChatGPT, Claude, Codex, and Glean. Clay lets workspace admins set credit limits and monitor usage for team members who access Clay through these platforms. Admins and editors also choose which Functions and workflows are available to reps.

Clay's MCP integrations are pre-built apps within each supported platform's native connector or app directory — not a generic server URL you configure manually.

From the Clay homepage, select `Agent users` under **Orchestration** in the left sidebar. The page is in beta and is available to workspace admins. Its URL ends in `/mcp`, and some in-product messages still call it `MCP`.

**Note:**  

Credit controls and usage monitoring are available on all modern paid plans (Launch, Growth, Enterprise) and Legacy Enterprise.  

Audiences controls are available to workspaces with Clay Audiences enabled — contact support if you're unsure whether your workspace qualifies.  

Glean integration is available on Enterprise plans only.

## Choosing which MCP clients can connect

From the Clay homepage, open `Agent users` under **Orchestration** and find **Allowed MCP clients**. Turn off any client your workspace should block. The **Unknown** option covers clients Clay doesn’t list individually. Workspaces with domain controls can restrict which domains Unknown clients may use.

Turning a client off prevents new connections and token refreshes. For authorization and refresh errors, see [Connect your platform to Clay MCP](https://university.clay.com/docs/connect-to-clay-mcp).

## **Enabling a function for MCP**

Functions are reusable enrichment workflows built in Clay that reps can invoke directly from ChatGPT, Claude, or Glean with a single prompt. Admins and editors build them once and enable them for MCP — reps never need to open Clay to use them.

To expose a Function, open its **Integrations** settings and select `Users`. If people with the Sales Rep role should be able to run it, select `Sales rep` under **Roles**. Use the `Routine name` and `Description` fields to describe what the Function does. Selecting `Users` also exposes the Function through the Clay public API and CLI.

Workflows use the same integration controls. See [Workflow setup and troubleshooting](https://university.clay.com/docs/mcp-troubleshooting-and-faqs) for the steps to share a workflow with reps.

## How Actions are spent through MCP

Work a rep triggers from ChatGPT, Claude, or Glean through Clay's MCP draws on the same Actions and Data Credits as the same work run inside Clay. There's no separate MCP allowance and no MCP surcharge.

One prompt can turn into more than one charged operation, though. The AI tool decides which Clay tools to call to answer a request, so a single question might run a search, enrich what it finds, and invoke a Function — each charged as it runs. That makes MCP spend per prompt more variable than a single enrichment in a table, which is why it's worth setting a default credit limit before reps start.

## Setting credit limits

To reset a user’s spend, find their row in `Agent users`, click **Reset credit spend to zero**, and confirm with **Reset spend**. The reset restores room under the user’s existing credit limit. Their assigned budget has its own balance and reset control.

An MCP user credit limit caps how many Clay credits a user can spend through connected AI tools such as ChatGPT, Claude, and Glean in a UTC calendar month. Spend under this cap resets at 00:00 UTC on the first day of each month. Clay counts Find People and Find Companies results under a separate [rolling workspace search limit](finding-companies-and-people-in-clay.md#your-workspace-has-reached-its-30-day-limit-for-search-results-error-in-find-people-or-find-companies).

There are two levels of control:

-   **Default credit limit** — applies automatically to all new MCP users when they first connect ChatGPT, Claude, or Glean. Click `Set default limit` to configure. Reps without an individual override inherit this limit at their first connection — until then, they show `No limit`. To apply the default to current workspace members right away, see [Why do new MCP users show `No limit` after I set a default credit limit?](#why-do-new-mcp-users-show-no-limit-after-i-set-a-default-credit-limit)
-   **Per-user override** — find the rep in the user table and click the pencil icon next to their `Credit limit` to set an individual amount. Their current usage tracks against this limit in real time (e.g., `0 / 1,000`). Reps showing `No limit` have no cap applied. To remove a user’s cap, open `Edit credit limit`, clear the field, and click `Remove limit`. The user then shows `No limit`.

## Monitoring usage

The `Agent users` table lists active workspace members, including members who haven’t connected an AI tool. Pending invites appear in **Settings → Team**. Connected members appear first. Admins can pre-assign credit limits and Salesforce IDs before a member connects an MCP client.

-   **Name** — rep's name and email address
-   **Platforms** — icons indicating which platforms the rep has connected (ChatGPT, Claude, Glean, or a combination). Members who haven't connected yet show no platform icons.
-   **Credit limit** — the rep's current limit, either the workspace default or a per-user override
-   **Credits used** — live usage tracked against the rep's limit
-   **Salesforce ID** — populated automatically when `Sync user IDs from audiences` is enabled; shows  otherwise

Use the search bar at the top of the table to find a specific rep by name or email.

MCP credit usage also appears at `Settings` → `Usage`, on the `MCP` tab. Spend there is grouped by rep — expand a rep's row to see their spend per Function, plus an `Other` row for usage outside your Functions. That `Other` row is where Clay's built-in tools, like company and contact search, land.

## Assigning an agent user to a credit budget

If Credit Budgets is enabled in your workspace, admins can assign a user's MCP spend to a named budget.

1.  From the Clay homepage, open `Agent users` under **Orchestration**.
2.  Find the user and open the dropdown in their `Budget` column. Choose a budget the user has access to.
3.  Click `Change budget` to confirm. To clear an assignment, select `No budget` and confirm with `Remove budget`.

An assigned budget adds a spending cap alongside the user's individual credit limit, if one is set. For budget access and budget-level spend controls, see [Credit budgets](https://university.clay.com/docs/credit-budgets).

If the budget you want is missing from the dropdown, check whether the member can use it. In **Settings → Budgets**, edit the budget to grant them access directly or through a group, then return to `Agent users` to assign it. A previously assigned budget can remain visible even after the member loses access to it.

## Audiences controls

If your workspace uses Clay Audiences, two additional workspace-level toggles appear on the `Agent users` page:

-   **Sync user IDs from audiences** — continuously syncs audience data to match MCP users to the Salesforce accounts they own. Updates run incrementally every 15 minutes, with a full sync once a week.
-   **Restrict account querying by Salesforce owner** — requires a Salesforce audience connection and is on by default when Salesforce is connected. When on, users with the Sales Rep role can query only the accounts they own in Salesforce. Turning it off lets those users query accounts across the synced audience.

**Troubleshooting — error: "Contact queries are not available in this workspace":** If a rep using Clay through Claude or ChatGPT sees the error `Contact queries are not available when account ownership restriction is enabled. Disable "Restrict account querying by Salesforce owner" in workspace MCP settings to use contact queries`, the **Restrict account querying by Salesforce owner** toggle is on. Click `Agent users` under **Orchestration** in the left sidebar and disable it. The `Agent users` page is only visible to workspace admins — if you don't see it in the sidebar, ask your workspace admin to make the change.

**Troubleshooting — rep sees no results when querying Audiences:** When `Restrict account querying by Salesforce owner` is on, results are scoped to accounts the rep owns in Salesforce. A rep who owns no accounts (or whose Salesforce ownership hasn't synced yet) will receive empty results — which can look like the feature isn't working. To resolve: either disable `Restrict account querying by Salesforce owner` so the rep can see all workspace accounts, or ensure `Sync user IDs from audiences` is on and the rep's Salesforce account ownership is correctly mapped.

## FAQ

### How do I hide Clay’s default Functions and enrichments?

On the `Agent users` page, turn on **Hide default functions from agents**. This hides Clay-managed Functions and preset enrichment data points from the reps connector, and Clay refuses requests for those hidden items. Contact and company search remain available, along with workspace Functions you’ve enabled for reps. This control applies across the workspace. The `Sales rep` role setting controls access to individual Functions and Workflows. To manage an individual managed Function, see [Functions](https://university.clay.com/docs/functions).

### Can I manage Audiences segments or fields through MCP for Reps?

Use the Clay app or the Clay CLI to create and edit segments and fields. MCP for Reps can query accounts and related data within the workspace's access controls. For the CLI commands and workspace requirements, see [Audiences for agents and the CLI](audiences-for-agents.md).

### Why does Clay MCP return different results than my Clay table?

The native Clay MCP contact enrichment — including the `search-contacts` and `add-contact-data-points` tools, which replaced the older "Find and Enrich list of contacts" tool — runs a preset set of enrichment steps. It does not run the multi-provider waterfall you may have set up in your Clay tables. As a result, contacts that are only findable via a specific waterfall provider may return an email in your Clay table but not through MCP.

**To bring your waterfall coverage into MCP**, wrap the waterfall in a Clay Function and enable it for MCP. See [Enabling a function for MCP](#enabling-a-function-for-mcp) above for step-by-step instructions. Once enabled, you and your reps can invoke the waterfall function directly from Claude or ChatGPT.

### Does Clay provide an MCP server URL I can paste into any AI tool?

For supported platforms, connect through the platform's connector or app directory:

-   **Claude:** [claude.com/connectors/clay](https://claude.com/connectors/clay)
-   **ChatGPT:** Type `@Clay` (browser) or `/Clay` (desktop) in a prompt
-   **Codex:** Add the `clay-run/agent-plugins` marketplace in Codex, then install the `clay` plugin. The setup signs you in via `clay login` — after sign-in completes, restart Codex so its MCP server picks up the new session.
-   **Glean:** Your Glean admin connects Clay through Glean's MCP Apps directory (Enterprise plans only)

Each connector uses Clay's OAuth flow for authentication — when you click through to connect, you're redirected to log in to your Clay workspace to complete the authorization.

For Glean, use its built-in Clay integration. For a custom MCP client, see [third-party client setup](#can-i-connect-clays-mcp-server-through-a-third-party-mcp-gateway-or-client).

**Note on `mcp.clay.earth`:** You may encounter `mcp.clay.earth/mcp` while searching for Clay's MCP endpoint. That URL belongs to a separate, unaffiliated product — a personal CRM tool previously called Clay.earth, now rebranded to Mesh. It is not Clay's MCP server.

### Can I connect Clay's MCP server through a third-party MCP gateway or client?

Yes, if the client supports OAuth Dynamic Client Registration (DCR). It can register at `https://api.clay.com/oauth/register`, then ask a Clay workspace member to authorize access. Registration is rate-limited. For a background integration using MCP, start with an interactive authorization code flow with PKCE and use the refresh token for subsequent access. For a backend that calls the Public API directly, see [Public API authentication](https://developers.clay.com/public-api/authentication).

### What role should I assign to team members who will only use Clay through MCP?

Any workspace role — Admin, Member, Viewer, or Sales Rep — can authorize Clay in AI tools like Claude, ChatGPT, or Glean. Team members must first be added to your workspace before connecting.

For team members whose only purpose is to use Clay through AI tools — with no need to access tables, workbooks, or other workspace resources — assign the **Sales Rep** role. Sales Rep restricts access to the main Clay workspace: users can invoke functions and run enrichments from within their AI tool, but they cannot open or interact with the Clay interface (tables, workbooks, etc.).

If a team member already has Viewer, Member, or Admin access to your workspace, they can also authorize Clay in Claude, ChatGPT, or Glean without a role change.

To invite MCP-only users: go to `Settings` → `Team`, click `+ Invite`, enter their email address, and select **Sales Rep** from the role dropdown.

**Important:** Team members must accept their workspace invite email *before* connecting Clay to Claude, ChatGPT, or Glean. If a rep goes through the Clay MCP connection flow before accepting the invite, they'll be routed into a new personal workspace instead of your team workspace — and they won't appear in your `Agent users` table or be eligible for credit allocation.

If this happens: have the rep disconnect Clay in their AI tool (remove and re-add the connector), then during re-authorization select your team workspace instead of "Personal Workspace." If invite links have expired, remove the user from `Settings → Team` and resend the invite before they reconnect.

For a full breakdown of all roles, see [Roles and permissions](https://university.clay.com/docs/roles-and-permissions).

### Does MCP work with SSO-enabled workspaces?

Yes. Workspace membership is the access gate for MCP — SSO determines how users authenticate, not whether they can access MCP. Users on an SSO-enabled workspace must still be explicitly added to your Clay workspace via `Settings` → `Team` → `+ Invite` before they can use Clay through Claude, ChatGPT, or Glean. SSO does not automatically grant workspace access.

When a user connects their AI tool to Clay, they go through Clay's OAuth flow, which redirects to the standard Clay login page. If SSO is configured for their email domain, they'll authenticate through your SSO provider during this step.

**Important:** The invite-first rule applies in SSO workspaces — team members must accept their workspace invite before going through the MCP connection flow. If a user authenticates via SSO without first accepting the workspace invite, they'll be routed to a new personal workspace instead of your team workspace. See [Single Sign-On (SSO)](https://university.clay.com/docs/single-sign-on#user-provisioning) for details on user provisioning.

### How do I disconnect Clay from an AI tool?

To disconnect Clay from one AI tool, remove the Clay connector in that tool’s settings:

-   **ChatGPT:** Open ChatGPT **Settings → Connectors**, find Clay, and remove it.
-   **Claude:** Go to [claude.com/connectors](https://claude.com/connectors/clay) and remove the Clay connector.
-   **Codex or other tools:** Find connected apps, MCP integrations, or connectors in that tool's settings and remove Clay from there.

To disconnect your Clay sessions together, open **Settings → Account** and select **Log out of all sessions** when available. This revokes Clay web sessions and MCP authorizations. Resetting your Clay password or changing how you sign in also revokes those authorizations. Reauthorize the connector when you need access again. For CLI sessions, see [CLI security and privacy](https://university.clay.com/docs/cli-security-privacy).

### Can admins remove a rep's access to Clay in ChatGPT or Claude?

Yes, by removing them from your workspace. While admins cannot directly revoke a rep's MCP connection from the `Agent users` page, they can remove the rep from the workspace entirely. If a rep is not added to your workspace, they won't have access to the data and workflows in your Clay instance. Alternatively, to limit usage without removing access, set their credit limit to a low value.

### How do I make sure reps only send ICP accounts from Claude to Clay?

Clay doesn't have a setting that limits Claude, ChatGPT, or Glean to your ideal customer profile (ICP) accounts, and Clay doesn't offer a pre-built ICP skill or Function. Every company defines its ICP differently. Writing "only send ICP accounts" in a Claude prompt is an instruction, not a guardrail, so Claude won't always follow it.

To apply the same ICP check every time a rep uses Clay from Claude, put your ICP logic in a Clay Function:

1.  In the `Functions` tab, build a Function that holds your fixed ICP qualification logic.
2.  Give the Function outputs such as `is_icp`, `icp_score`, and `qualification_reason`. When a rep runs the Function from Claude, these output fields come back in the conversation.
3.  Select `Users` in the Function’s **Integrations** settings so reps can run it from Claude, ChatGPT, or Glean (see [Enabling a function for MCP](#enabling-a-function-for-mcp)).
4.  Have reps run the ICP Function first, and only go on to enrichment or outreach when `is_icp` is true.
5.  For reps who only use Clay through AI tools, assign the **Sales Rep** role (currently in beta). This role gives them MCP access without access to tables, workbooks, or other workspace resources (see [What role should I assign to team members who will only use Clay through MCP?](#what-role-should-i-assign-to-team-members-who-will-only-use-clay-through-mcp)).

**Limitation:** Reps can still search for people and companies directly through MCP. Workspace admins can turn on **Hide default functions from agents** to hide Clay-managed Functions and preset enrichment data points. Set a credit limit in `Agent users` to cap a rep’s spend. Searches that don’t add paid data points can still run at a credit limit of `0`.

### When do credits reset?

MCP spend under the per-user credit limit resets at 00:00 UTC on the first day of each calendar month.

### What happens when a rep hits their credit limit?

Further actions through ChatGPT, Claude, or Glean are hard-blocked until the monthly reset — the rep won't be able to run enrichments or invoke Functions. Admins can increase the per-user limit at any time from the `Agent users` table to restore access immediately.

### Why am I seeing `ERROR_WORKSPACE_SALES_REP_CREDIT_LIMIT_REACHED` in Claude or ChatGPT?

The error `ERROR_WORKSPACE_SALES_REP_CREDIT_LIMIT_REACHED` means the Clay user making the request has reached their monthly MCP credit limit — the per-user cap on credits spent through ChatGPT, Claude, Glean, or other AI tools connected to Clay. Inside Clay, the same limit shows as `Monthly user credit limit reached`.

Despite `SALES_REP` in the error name, the MCP credit limit applies to every workspace member who uses Clay through an AI tool — including workspace admins, Members, and Viewers — not only users with the Sales Rep role. The MCP credit limit is available on all modern paid plans (Launch, Growth, Enterprise) and Legacy Enterprise.

This error is not caused by workbook credit limits under `Settings → Usage → Workbook limits`. The MCP credit limit is managed only on the `Agent users` page.

To remove the error, a workspace admin raises the user's MCP credit limit:

1.  From the Clay homepage, click `Agent users` under **Orchestration** in the left sidebar.
2.  In the `Agent users` table, find the user (search by name or email — admins can find themselves here too).
3.  Click the pencil icon next to their `Credit limit` to open `Edit credit limit`. Enter a higher amount and click `Save`, or clear the field and click `Remove limit` so the user shows `No limit` and the MCP credit limit no longer caps their usage. The user can run enrichments again on their next request in Claude or ChatGPT.

The **Default credit limit** card on the `Agent users` page sets the limit applied to new agent users when they first connect an AI tool. New workspaces start without a default limit. The card shows `Set default limit`, and users who connect before an admin sets one show `No limit`. Existing workspaces keep their configured default until an admin changes it.

### Which credit limit blocked a request?

Paid MCP activity draws from the workspace balance. A user’s personal credit limit and any assigned credit budget can also cap that activity. Increasing a budget leaves the user’s personal limit in place.

-   **Personal limit reached:** Open `Agent users` under **Orchestration** and adjust that user’s `Credit limit`.
-   **Assigned budget exhausted:** Adjust or reset the budget in **Settings → Budgets**. See [Credit budgets](https://university.clay.com/docs/credit-budgets).
-   **Workspace credits exhausted:** Check **Settings → Usage** for the workspace balance.

### Why does a rep's credit usage appear higher than the number of prompts they sent?

Credits are charged per record enriched, not per MCP request or prompt. A rep who sends a small number of prompts can consume many more credits than the prompt count suggests, for two reasons:

-   **One prompt can fan out into multiple requests.** The AI tool may split a single prompt into several underlying calls — for example, asking to enrich a batch of contacts at once can generate a separate request for each one. The number of prompts the rep sent does not equal the number of enrichment requests that ran.
-   **Credits are charged per record, not per request.** A single request that covers multiple records charges credits for each record individually.

For Functions that run a provider waterfall, the cost per record also varies: the waterfall stops as soon as a provider returns a result, so each record is charged only for the providers that ran before a match was found. Records that resolve with an earlier, lower-cost provider cost less; records that fall through to later, higher-cost providers cost more.

To see exactly what a rep spent and on which Functions: go to `Settings` → `Usage` → `MCP` tab, then expand the rep's row to see a per-Function credit breakdown.

### Where else can I see MCP credit usage?

MCP usage appears in the main credit usage dashboard at `Settings` → `Usage`, which tracks all credit consumption across your workspace broken down by table, integration, and time period.

### What's the difference between the default credit limit and a per-user override?

The default limit is a workspace-wide setting that applies automatically to any new rep who connects ChatGPT, Claude, or Glean. A per-user override replaces the default for a specific rep. Reps showing `No limit` have neither a default nor an override applied.

### Why do new MCP users show `No limit` after I set a default credit limit?

The MCP default credit limit isn't applied when you invite or add a user to your workspace. Clay copies the default credit limit onto a user the first time that user connects Clay to ChatGPT, Claude, Glean, or another AI tool. Until that first connection, the user has no credit limit of their own, so the `Credit limit` column in the `Agent users` table shows `No limit` — even though a workspace default is set. Users who already have a manually set limit keep it when they first connect; the default doesn't replace it.

To make sure every user is capped by the MCP default credit limit, a workspace admin can do either of the following:

-   **Apply the default to current members.** From the Clay homepage, click `Agent users` under **Orchestration** in the left sidebar. In the **Default credit limit** card, click `Set default limit` (or the pencil icon next to the current default), enter the amount, and set `Apply to` to `New and existing users`. Clay applies the limit to every current workspace member, including members who haven't connected an AI tool yet, and to future users. This overwrites any manually set individual limits — the modal warns: "This will overwrite any manually-set individual credit limits."
-   **Set individual limits before users connect.** In the `Agent users` table, click the pencil icon (`Set credit limit`) next to a user who shows `No limit` and enter an amount. Use this if you want to cap specific users without overwriting other users' manual limits.

Choosing `New users only` saves the default without changing current members — they keep their existing limit, or `No limit` until they first connect. After saving, the `Credit limit` column shows the limit (for example, `1,000 credits`) for each user it was applied to.
