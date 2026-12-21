---
title: Enterprise governance
description: Overview of the governance controls Clay gives workspace admins over access, connections, credit spend, and sign-in security, with links to set up each one.
last_synced: 2026-12-21T17:41:52.526Z
---

# Enterprise governance

See every control Clay gives workspace admins over access, connections, credit spend, and sign-in security, with a link to set up each one.

Clay's governance controls help workspace admins decide who can do what, which tools can reach workspace data, and how credits get spent as more teams adopt Clay. This page gives a short overview of each control and what it helps you do, then links to the doc that walks through setting it up. Where a control is limited to a plan, its section says so.

## Access control

### Roles and permissions

Every workspace member has one of four roles, which sets what they can see and change:

-   **Admin:** manages workspace settings, members, roles, and billing.
-   **Editor:** creates and edits tables, workflows, and integrations, but can't manage members or billing.
-   **Viewer:** views workspace content, and can be given Editor access to specific tables or workbooks. The Viewer role is available on the Enterprise plan.
-   **Sales Rep:** uses Clay only from an AI tool connected through Clay MCP, Clay's connection to AI tools like Claude and ChatGPT, and can authorize Sequencer to send email on their behalf. This role can't open the standard Clay workspace.

Learn more in [Roles and permissions](https://university.clay.com/docs/roles-and-permissions).

### Workbook and workflow edit access

Admins can limit who edits a workbook to admins and invited collaborators, which helps prevent accidental changes to important tables. Everyone else in the workspace keeps view access. See the edit access section of [Roles and permissions](https://university.clay.com/docs/roles-and-permissions).

Workflows have the same control. In workflow settings, set `Edit access` under `Access permissions` to `Admins and invited collaborators only`, then use `Add collaborators`. People with edit access can also run the workflow, and the rest of the workspace can still view it. See [Workflows](https://university.clay.com/docs/workflows).

### User groups

User groups are named lists of members, such as RevOps or Marketing, that you can give access to workbooks, connections, and credit budgets in one step. Adding someone to a group gives them everything the group can reach, and removing them takes it away. User groups are available on the Enterprise plan.

Learn more in [User groups](https://university.clay.com/docs/user-groups).

## Connections

### Connection access settings

A connection is the saved credential Clay uses to reach another tool, such as your CRM, a data provider, or an AI model provider. You can restrict each connection so only the people and groups you choose can set up columns and workflows with it, while everyone can still run what's already built. This protects systems like your CRM from changes nobody approved, and connection access settings are available on the Enterprise plan.

Learn more in [Access settings for connections](https://university.clay.com/docs/access-settings-for-connections).

### Connection approval

Turn on `Require approval to add connections` so members need an admin's approval before they add a new connection to the workspace. Admins approve or deny each request from an email, which keeps unapproved tools away from workspace data. Connection approval is available on the Enterprise plan.

Learn more in [Access settings for connections](https://university.clay.com/docs/access-settings-for-connections).

### Connections page

The `Connections` page in `Settings` lists every connection in the workspace with its status, who added it, and every workbook, table, and other resource that uses it. Use it to review access, trace where a credential is used, and reconnect anything that needs attention. The `Shared with` column, which shows who can use each connection, is available on Enterprise plans.

Learn more in [Connections](https://university.clay.com/docs/connections).

## Credit governance

### Credit budgets

Credit budgets work like company credit cards: admins create named budgets, set a credit limit and how often it resets, and choose who can spend from each one. Members attach their workbooks and workflows to a budget, and runs stop once that budget's limit is reached. Credit budgets are available on the Enterprise plan.

Learn more in [Credit budgets](https://university.clay.com/docs/credit-budgets).

### Credit spend limits

Credit spend limits cap how many credits a single workbook or workflow can spend, so one resource can't drain the workspace balance by accident. Admins can also set a default limit that every new workbook inherits. Use budgets to allocate credits across a team and spend limits to cap one resource; when a workbook has both, its credits count against each. Credit spend limits are available on the Enterprise plan.

Learn more in [Credit spend limits FAQ](https://university.clay.com/docs/credit-spend-limits-faq).

### Agent user limits

If your reps use Clay from an AI tool through Clay MCP, the `Agent users` page sets a default monthly credit limit for every rep who connects, with an override for any individual rep. Admins and editors also choose which functions, Clay's reusable enrichment workflows, and which workflows reps can call from their AI tool.

Learn more in [MCP in Clay](https://university.clay.com/docs/mcp-settings).

### Credit usage reporting

The `Usage` page in `Settings` breaks down credit spend by folder, workbook, and table, with filters for time period, owner, and integration, plus a CSV export. Each table also has its own dashboard that shows spend over time, by column, and by run, so you can find what's driving a spike.

Learn more in [Credit usage](https://university.clay.com/docs/credit-usage).

## Sign-in and network security

### SCIM provisioning

SCIM provisioning keeps workspace membership and roles in sync with your identity provider, the system your company uses to manage employee accounts, such as Okta. Assigning someone in your identity provider adds them to Clay with the role their group maps to, and unassigning them removes them from the workspace. SCIM provisioning is available on Enterprise plans, and the Clay team turns it on for each workspace.

Learn more in [Set up SCIM provisioning in Clay](https://university.clay.com/docs/scim-provisioning).

### Trusted domain access

Trusted domain access lets anyone who signs up with your company email domain join your workspace in one click, without an invite, so teammates land in your existing workspace instead of creating their own. On Enterprise workspaces, admins also choose the role new joiners receive. It's rolling out gradually, so you may not see it in your workspace yet.

Learn more in [Trusted domain access](https://university.clay.com/docs/trusted-domain-access).

### IP access restrictions

IP access restrictions limit which IP addresses can reach your workspace, such as your office network or VPN, and you can restrict the web app and the API separately. API restrictions also apply to AI tools connected through Clay MCP and to the Clay CLI, Clay's command-line tool, so add their addresses to an allowlist before you turn API restrictions on. IP access restrictions are available on the Enterprise plan.

Learn more in [IP access restrictions](https://university.clay.com/docs/ip-access-restrictions).

### Audit logs

Audit logs give workspace admins a record of activity in the workspace, which helps with security reviews and compliance checks. Admins pull them through Clay's API. Audit logs are available on the Enterprise plan.

Learn more in [Audit logs](https://developers.clay.com/compliance/audit-logs).

## Related docs

-   [Best practices before a member leaves your workspace](https://university.clay.com/docs/best-practices-before-a-member-leaves-your-workspace): what to check for admin access, billing, connections, and automated work before you remove someone.
-   [MCP Security & Privacy](https://university.clay.com/docs/mcp-security-privacy), [CLI security & privacy](https://university.clay.com/docs/cli-security-privacy), and [Audiences Security & Privacy](https://university.clay.com/docs/audiences-security-privacy): how each surface handles authentication and your data.
