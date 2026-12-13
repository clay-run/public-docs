---
title: Using Clay in Claude
description: Find people, enrich contacts, and draft personalized outreach—all
  within a Claude conversation
last_synced: 2026-11-19T07:37:54.822Z
---

# Using Clay in Claude

Find people, enrich contacts, and draft personalized outreach—all within a Claude conversation

The Clay connector in Claude lets you find people, enrich contacts, and draft personalized outreach—all within a conversation. Clay brings data from its provider network and AI-powered research agents into Claude, so you can move from research to action in seconds.

## Getting started

1.  Go to the [Claude Connectors page](https://claude.com/connectors/clay) to connect Clay to your account. _Note: If you're on a Claude Enterprise plan, an admin must add the Clay connector before you can use it._
    -   If you have an existing Clay account, you'll connect immediately. If you're new to Clay, an account will be created for you during setup.
    -   If your admin has invited you to a team workspace, accept the invite email first before connecting here — connecting before accepting the invite will create a personal workspace instead of routing you into the team workspace.
2.  In any Claude conversation, ask Claude to find people or companies—the Clay connector will activate automatically.
3.  Ask Claude to find people, research accounts, or enrich contacts using natural language. For example:
    -   "Find VP- and Director-level RevOps leaders at \[Company\] who started in the last 9 months."
    -   "What are \[Company\]'s top go-to-market priorities this year?"
4.  Clay will pull the available data and present it in an interactive view where you can:
    -   View results as a table
    -   Add filters (e.g., only people in the US or people who have been there for less than 6 months)
    -   Enrich contacts with additional data points (email address, work history summary, thought leadership)
    -   Draft personalized emails based on the research
5.  In the interactive widget, people and company searches show up to 20 results per page. If more results are available, click `Load more`.
6.  At any time, you can open your results directly in Clay at [app.clay.com](http://app.clay.com) to access more powerful enrichment and workflow capabilities.

## Use cases for Clay in Claude

### Find and enrich people at target accounts

Once you've researched an account, Clay helps you find the right people to reach out to. Search by job title, seniority, location, or other criteria, and Clay will enrich each contact with verified emails, phone numbers, work history, and professional profiles.

**Note:** Clay finds verified contact information including email addresses and phone numbers. You can also ask Clay to pull in additional context like work history, recent achievements, thought leadership, and open roles on their team.

**Example prompts:**

-   `Find VP- and Director-level RevOps leaders at [Company] who started in the last 9 months.`
-   `Find the contact information for [Company]'s Head of Partnerships.`
-   `Who are the engineering leaders at [Company] and what are their emails?`

### Research any account

Use Clay to gather deep intelligence on target companies—tech stack, funding, hiring trends, website traffic, and more. Clay pulls from multiple data sources to give you a complete picture of any account.

**Example prompts:**

-   `What are [Company]'s top go-to-market priorities this year? Any recent executive changes or expansion signals?`
-   `Show me recent public posts from sales or product leaders at [Company] that mention automation or AI automation.`
-   `What new markets has [Company] expanded into recently? How has headcount changed over the last year? What tools power their partner GTM motion?`

### Draft personalized outbound

After gathering context on companies and contacts, use Clay to draft personalized emails. Clay uses the research and enrichment data you've collected to create relevant, context-driven outreach that resonates with your prospects.

**Note:** Clay uses the research and enrichment data you've collected to create relevant, context-driven outreach. Email copy goes beyond surface-level personalization by pulling in concrete details like product initiatives, hiring focus, public commentary, and leadership changes.

**Example prompts:**

-   `Write an email referencing [Company]'s recent product launches and their VP of Engineering's comments on developer productivity, under 130 words.`
-   `Draft a personalized email to [Company]'s Head of Partnerships about their partnership priorities and key themes from their recent public posts.`
-   `Create outreach for finance leaders at [Company] mentioning their recent executive changes and expansion signals.`

## Best practices

To get the best results when using Clay in Claude:

-   Include the company domain (e.g., "[rippling.com](http://rippling.com)"), not just the company name
-   Limit your search to one company at a time for more accurate results
-   Specify location and seniority. Give related job titles and any exclusions, such as compliance managers, fraud leads, and payments risk managers, excluding sales and support roles.
-   For current employees, say so explicitly. If you’re looking for several unrelated teams, search for each team separately.
-   Specify the number of results and the fields you want. For example, ask for up to 10 people with their name, title, profile URL, and location.
-   If you aren't sure what job title you're looking for, try asking "who manages X at company"
-   Avoid broad queries or general web searches

## Running functions

If your ops team has built Clay Functions, you can invoke them directly from Claude with a single prompt. Functions are pre-built enrichment workflows — like ICP scoring, outbound sequence generation, or account research waterfalls — that your ops team configures once in Clay and enables for your entire team.

To see which functions are available to you, ask:

-   `What functions do you have?`
-   `What workflows has RevOps built for me?`

To run a function, reference it by name:

-   `Run Clay outbound generator for sarah@acme.com`

Claude will find the matching function, run it, and return the results directly in your conversation. Functions also appear as suggested options in the standard Clay widget for easier discovery.

## MCP settings for your team

Workspace admins can set credit limits and monitor rep usage from the `Agent users` page, which they open from the sidebar on the Clay homepage. The `Agent users` page is currently in beta and is visible only to workspace admins — if it doesn't appear in your sidebar, contact Clay support. For a full walkthrough of the admin controls, see [MCP settings](https://university.clay.com/docs/mcp-settings).

## FAQ

**What data sources does Clay use in Claude?**

Clay in Claude pulls from a subset of [Clay’s network of 200+ data providers](https://www.clay.com/mcp) to provide comprehensive coverage across contact data, company intelligence, and web research. If you want to enable additional enrichments, add a function for them and enable it for MCP.

**What if I need data that isn't available?**

If you need additional data points or more advanced workflows, access the full Clay platform at [app.clay.com](http://app.clay.com) with your same account to unlock more powerful enrichment and workflow capabilities.

If a custom research data point returns an answer without sources, review the claims before relying on them. Include a source requirement and a fallback in your request. For example, `Include a source URL for each claim. If you can’t verify a claim, leave it out. If you can’t verify any claims, return “No information found.”`

**Can I search for companies?**

Yes. Ask Claude to find companies by criteria like location, headcount, and industry. For example, `Find B2B SaaS companies in New York with 200–500 employees`. You can also ask about a specific company’s tech stack, funding, or hiring trends.

If Advanced Search is available in your workspace, ask Claude to filter for headquarters specifically. In [Advanced Search](https://developers.clay.com/searches/advanced), use `locations.any(...)` with `is_headquarters = true` to match the headquarters and put the country and state filters in the same location clause. Use full names such as `United States` and `Texas`.

```text
select from companies
where locations.any(
  is_headquarters = true and country_name = "United States"
  and state_or_province in ("Texas", "Nevada")
)
```

**Can I query my Audiences data or run analytical queries like "group by seller"?**

If your workspace has Clay Audiences enabled, you can use natural language to filter and look up accounts — for example, "Show me my open-pipeline accounts in the northeast" or "Tell me about [Account]." If Salesforce owner restrictions are enabled, Sales Reps can only query accounts they own. Your admin can review this setting in [MCP settings](https://university.clay.com/docs/mcp-settings). If you see the error `Contact queries are not available when account ownership restriction is enabled`, ask your admin to disable `Restrict account querying by Salesforce owner` on the `Agent users` page in the workspace sidebar — when this toggle is on, contact queries return an error. Note that the `Agent users` page is only visible to workspace admins. If Salesforce account results are empty, see [MCP troubleshooting](https://university.clay.com/docs/mcp-troubleshooting-and-faqs) for help checking the Audiences import and ownership settings.

The integration is designed for targeted, individual account research — not bulk data exports or analytical operations. SQL-style queries such as grouping accounts by owner or aggregating pipeline by territory are not supported. For complex analysis across your full Audiences dataset, use the Clay platform directly at [app.clay.com](http://app.clay.com).

**How many credits do I get?**

Credits for Clay in Claude draw from your standard Clay workspace credit balance — there is no separate credit pool for Claude usage. If you run out of credits, you can continue searching for people without enrichments, or upgrade to a paid plan for full functionality.

**Can the app be used for free?**

Clay in Claude draws from your standard Clay workspace credit balance — there is no separate trial credit pool for Claude. When you run out of credits, you can:

-   Continue running people searches in Claude for free, but without enrichments like email.
-   Upgrade to a paid plan.

**Do I need a paid Claude plan?**

No.

**Will this use credits from my account?**

Yes. Credits are drawn directly from your Clay workspace credit balance — there is no separate credit pool for Claude usage.

**How does pricing work?**

Credit pricing matches standard Clay plans. Claude serves as an alternative interface for using your Clay credits — usage draws from the same balance as the Clay platform.

**Where can I track how many credits I've used through Clay in Claude?**

If you have access to workspace usage in Clay, go to `Settings` → `Usage` → `MCP` and expand your row to see spend by Function. The Claude widget shows whether credits are available. For your remaining personal allowance, ask your workspace admin to check your usage and limit in `Agent users`.

**Do I need to invoke Clay manually, or will Claude know to use it?**

Claude will automatically activate Clay based on context when you ask about finding people, researching accounts, or enriching contacts. You don't need to explicitly mention Clay in your prompt—just describe what you need.

**Why does Claude keep asking for permission to use Clay?**

Claude manages approvals for connector tools. If prompted, `Allow once` approves the current call. When available, `Always allow` lets Claude use that tool again without asking. Your organization’s Claude settings can require approval on each call. See [Claude’s connector permissions](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities).

**Can I ask which Functions are available to me?**

Yes. Ask _"What functions do you have?"_ or _"What workflows has RevOps built for me?"_ and Claude will list any Functions your ops team has enabled for your account.

**Does Clay work with Claude Code?**

Yes. Once you connect Clay via Claude's connector system at `claude.com/connectors/clay`, it will also work in Claude Code.

**Why can't I copy and paste Clay results in Claude, and how do I get them in a portable format?**

In Claude chat (claude.ai), Clay shows enrichment results in Clay's interactive widget: a box with a table of results that you can filter and enrich inside the conversation. Your data is fine. The Clay widget is built for working with results in-chat, though, not for copying and pasting. You can get Clay results in a format you can copy in any of the following ways:

1.  **Ask Claude to restate the results as text.** Add a formatting instruction to your prompt, and Claude will write the Clay results as a plain table or CSV you can copy. Sample prompt:
    -   `Use Clay to enrich these two people: [Name] at [company.com] and [Name] at [company.com]. Return work email, phone, title, and social profile URL. After the widget loads, also write the results as a plain markdown table (one row per person) and as a CSV code block so I can copy them.`
    -   If the widget has already loaded, follow up in the same chat with `Put that in a CSV code block` and Claude will reformat the results.
2.  **Click `Open in Clay`.** This creates a table in your Clay workspace with the results. From that table, you can export to CSV or push the data to your CRM.
3.  **Use Claude Code in a terminal.** The terminal client shows Clay results as text, which you can copy.

For better results with any of these options, include the company domain (e.g., `acme.com`), not just the company name, and say exactly which fields you want back.

**Troubleshooting: The Clay widget or `Open in Clay` is missing**

In Claude chat, try a people or company search and ask Claude to use the Clay connector. Confirm Clay is enabled for the conversation and connected to the intended workspace. If the connection looks stale, disconnect Clay and reconnect from the [Claude connector page](https://claude.com/connectors/clay).

If you use Claude through Team or Enterprise, ask your Claude admin to check the connector and tool permissions. If you use Claude Code in a terminal, results appear as text. You can ask Claude for a table or CSV as described above.

**Troubleshooting: "SDK auth failed: Client name must not impersonate a known platform"**

If you see this error, Clay was added via CLI (e.g., `claude mcp add https://api.clay.com/v3/mcp`) instead of through the Claude desktop app. Clay's MCP does not support CLI installation — the OAuth flow only accepts connections from the official connector.

To fix:

1.  Remove the CLI-added server: `claude mcp remove clay`
2.  Open the Claude desktop app, go to Connectors, and add Clay — completing the authentication flow in your browser. (Or go directly to [claude.com/connectors/clay](https://claude.com/connectors/clay).)
3.  Once connected through the desktop app, Claude Code can call the Clay MCP.

**Troubleshooting: Prompted to log in via SSO or Okta through Claude, and authentication is failing**

If your Clay connector prompts for an SSO or Okta login inside Claude and authentication is failing, the connection needs to be reset. Clay's connector uses its own OAuth flow — it doesn't accept a separate SSO login attempt from within Claude. (If your workspace uses SSO, you'll authenticate through your identity provider as part of the OAuth flow when you reconnect, not as a separate step.)

To fix:

1.  In Claude, go to **Settings → Connectors**.
2.  Find Clay and disconnect it.
3.  Go to [claude.com/connectors/clay](https://claude.com/connectors/clay) and complete the OAuth flow again.

**Troubleshooting: Google blocks sign-in while connecting Clay to Claude**

If Google shows `Error 403: access_denied` or says that `clay.com has not completed the Google verification process` during Clay sign-in, open the error details. Note the error code and the OAuth client ID, if shown.

-   If the error is `admin_policy_enforced`, or your Google Workspace admin confirms a policy block, ask them to review the Clay sign-in client for your organizational unit in **API controls**. Retry the connector setup when your admin confirms access. See [Google's OAuth app access guidance](https://developers.google.com/identity/protocols/oauth2/production-readiness/overview).
-   If the verification error persists after your admin checks the policy, contact Clay support with the error text and client ID so they can check the sign-in app.

**Troubleshooting: No workspace to select on the "Authorize Claude" page, and the Authorize button is greyed out**

When you connect Clay to Claude, Clay opens an **Authorize Claude** page that says "Please select the workspace you want to connect." The Clay workspace selector, labeled **Which workspace should Claude connect to?**, sits below the **This application will be able to:** permissions list, inside a scrollable area of the page. The **Deny** and **Authorize** buttons stay pinned at the bottom, so on smaller screens or at higher browser zoom levels the workspace selector can be hidden below the visible part of the page. The **Authorize** button stays greyed out until you select a workspace.

To fix:

1.  On the **Authorize Claude** page, scroll down inside the page card (above the **Deny** and **Authorize** buttons), or zoom out in your browser (`Cmd` + `-` on Mac, `Ctrl` + `-` on Windows).
2.  Find the **Which workspace should Claude connect to?** dropdown and select your Clay workspace.
3.  Click **Authorize**. The button becomes clickable once a workspace is selected.

The dropdown lists every Clay workspace you're a member of, with any role (Admin, Member, Viewer, or Sales Rep). If the dropdown is visible but your team workspace isn't in it, make sure you're signed in to Clay with the email that was invited to that workspace, and that you've accepted the workspace invite.

**When I run an action in Claude, does it count as a Clay action?**

Yes. Everything runs on a Clay table behind the scenes, so actions taken through Claude count as Clay actions and draw from your credit balance accordingly.

**If I send outreach from Claude, does it go through Sequencer or my personal email?**

It depends on how the function is set up. By default, Claude does not have access to your Sequencer. However, you can create a function that uploads someone to Sequencer and make that available for MCP. If the function includes Sequencer, it routes through Sequencer. Otherwise, you can direct Claude to send via Gmail or another connected email provider.

**Does using Clay in Claude create a Clay table?**

If you click `Open in Clay`, a table is created in your Clay workspace. For one-off operations — like finding a single contact's email — a table is not created by default.

**Can the Clay connector read existing tables or build workflows?**

The connector can run Functions and workflows that your ops team has shared. It has no built-in tools for reading existing Clay tables, adding columns, or building workflows.

Use the [Clay Agent Plugin](https://university.clay.com/docs/clay-api-cli) in Claude Code to build workflows. If your workspace has CLI table-read access, you can use the CLI to read rows in an existing table. Find the table ID after `/tables/` in the Clay URL. For structured queries, see the [table query guide](https://developers.clay.com/tables). Structured queries require Enterprise API table sync and a table enabled for API access.

**Can Clay in Claude write to or add rows to my existing Clay tables?**

Not natively. The Clay connector is designed for finding new contacts and companies, enriching them, and drafting outreach — all within the conversation. It doesn't have a built-in action to push rows into a table you've already built in your Clay workspace.

To move data from a Claude conversation into your Clay tables:

-   **Open in Clay**: After finding or enriching contacts in Claude, click "Open in Clay" to create a new table in your workspace with those results. You can then run enrichments on that table directly in Clay.
-   **Functions**: If your ops team has configured a Clay workflow that writes to a specific table and enabled it for MCP, you can invoke it from Claude by name. (See the [Running functions](#running-functions) section above.)

For batch workflows like running an email-finder waterfall on a list of companies, work directly in Clay at [app.clay.com](http://app.clay.com).

**How does my admin control my credit limit?**

Your workspace admin can set a default credit limit for all reps, or a per-user override, from the `Agent users` page (currently in beta). If you hit your limit, further enrichments will be blocked until the monthly reset on the 1st of each month at midnight UTC. Contact your admin to have your limit adjusted.

An assigned credit budget or an exhausted workspace balance can also block paid MCP activity. [MCP credit limits](https://university.clay.com/docs/mcp-settings) explains how to tell which limit was reached.
