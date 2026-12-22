---
title: Credit budgets
description: Create and manage named credit budgets to organize spend, prevent
  overspend, and govern how Clay credits flow across your organization.
last_synced: 2026-12-21T17:42:15.354Z
---

# Credit budgets

**Note:** Credit Budgets is currently in beta and automatically available to all Enterprise plan workspaces.

If you need to allocate credits to specific workbooks, teams, or projects — tracking and capping each group's spend separately — credit budgets is the feature you need. Credit budgets give workspace admins a way to organize credit spend across teams and workflows — think company cards for GTM infrastructure. Instead of a single workspace-wide credit pool with no visibility, admins create named budgets (for example, "Sales Team" or "Marketing Ops"), assign workbooks and other resources to each budget, and set credit limits per budget. This helps prevent overspend, makes it easy to attribute costs to the right team or project, and gives enterprises the governance controls they need to expand Clay usage with confidence.

Credit budgets appear at `Settings` → `Budgets`. Workspace admins can see and manage all budgets. Editors and Viewers can see the budgets they have access to. Admins also need access to a budget to assign it to a resource.

Each budget belongs to one workspace. Its limit covers only spend in that workspace.

## How credit budgets work

A **budget** is a named credit pool with:

-   A **credit limit** — the maximum number of credits the budget can spend before its usage is reset.
-   A **current balance** — how many credits remain (limit minus spend so far).
-   An **access rule** — whether all workspace members can draw from the budget by default, or only members explicitly granted access.
-   An optional list of **users** or **user groups** with explicit access.

Credit budgets cap Data Credits only. Actions do not count against the balance. When a workbook or other resource is assigned to a budget, Data Credits spent by that resource count against the budget's balance. When a budget runs out of credits, credit-consuming runs that draw from it are blocked. Workbooks and workflows remain editable. To run the blocked work again, wait for a scheduled reset if configured, ask an admin to raise the limit or reset usage, or reassign the resource to a budget with available credits if you have access. Rerun blocked enrichments once credits are available.

When a run shows **Budget credit limit reached**, check the budget assigned to the resource that started the run. You can see spend by resource on the [Budgets page](#tracking-spend-by-resource-on-the-budgets-page). The message refers to that spending pool. The workspace can still have Data Credits available.

**Function calls and budget attribution:** When a workbook assigned to a budget calls a Function, the credits consumed by that Function run count against the **calling workbook's budget** — not against the Function itself or the Function creator's workbook. For example, if a marketing team's workbook calls a Function built by RevOps, those credits count against the marketing workbook's budget. This means that assigning a user's workbook to a budget automatically captures all spend from that workbook, including any Function calls it makes. If a Function calls another Function, both runs still draw from the originating workbook's budget.

## Creating a budget

1.  Go to `Settings` → `Budgets`.
2.  Click **Create**.
3.  Enter a budget **name** and set a **credit limit**.
4.  Choose a **default access** setting:
    -   **Anyone in the workspace** — any member can assign their workbooks to this budget.
    -   **Specific people and groups** — only members you explicitly add can use the budget.
5.  Optionally, add specific **users** or **user groups** who should have access.
6.  If **Reset frequency** is available in your workspace, choose when the budget resets. The default is **Never**.
7.  Click **Create budget**.

### A budget with this name already exists

If the **Name** field says a budget with that name already exists, choose a different name in this workspace. If the existing budget is the one you meant to change, open it from **Settings → Budgets** and edit it there.

## Assigning resources to a budget

Once a budget exists, workbooks and other resources can be assigned to it — including workbooks that already exist and have prior credit spend. You can assign a single resource from its own settings, or use bulk assignment from the workspace homepage to move multiple resources to a budget at once.

**Budget assignment is not retroactive.** Only credit spend that occurs after a workbook is assigned to a budget counts toward that budget's balance. Credits already consumed before the assignment are not applied retroactively, and the budget's balance starts tracking from the moment of assignment going forward.

**From a workbook:**

1.  Open the workbook overview panel (click the workbook name).
2.  Find the **Budget** section and select the budget to assign.

**Bulk assignment from the homepage:**

1.  On the workspace homepage, select one or more workbooks.
2.  Click the **Manage** button that appears in the action bar.
3.  Choose **Assign budget** and select the target budget.

**Filtering by budget on the homepage:**

Use the **Budget** filter on the workspace homepage to quickly see all workbooks assigned to a specific budget, making it easy to audit spend allocation across your org.

## Assigning workflows to a budget

Workflow budgets are available to all Enterprise plan workspaces. Eligible workflows can be assigned to a credit budget, the same way workbooks can. Workspace admins and members who can create workflows can assign a budget to a workflow, subject to each budget's access rule (see "Managing budget access" below).

You can assign a budget to a workflow in any of these ways:

-   **When you create or duplicate a workflow:** Clay assigns your budget automatically if you have access to one, asks you to choose if you have access to several, and leaves the workflow unbudgeted if you have access to none. When you create a workflow from version history, a picker appears if you have access to at least one budget.
-   **From workflow settings:** open the workflow's settings, find the **Budget** field, and select the budget to assign. Use this to change a workflow's budget later.
-   **From a workflow row on the Workflows list:** open the row menu and choose **Assign budget**.
-   **Bulk assignment from the Workflows list:** select one or more workflows (up to 100 at a time), choose **Assign budget**, and select the target budget.

Use the **Budget** column and filter on the Workflows list to see which workflows use a budget.

**What a workflow budget pays for:** A budget is assigned to the workflow as a whole. There is no per-trigger budget setting. If two triggers need separate budgets for workflow-billed runs, put them in separate workflows and assign each workflow its own budget. When the workflow pays for a run, its budget covers that run's own steps and the functions and workflows it calls. When a run starts from a Clay table, the originating workbook's budget applies. When a user runs a workflow from Clay's global agent, MCP, the API, or the CLI, the workflow's budget still pays, and the run also counts toward that user's credit limit. See [Budgets and limits](#budgets-and-limits).

**Audiences enrichment workflows:** These workflows use the workspace's Audiences budget and cannot hold a budget of their own.

**When a workflow's budget runs out:** Workflow runs stop, and the run shows this error: "The budget paying for this run has hit its credit limit. A workspace admin can raise the limit or assign a different budget."

### Setting workflow budgets from the Clay CLI and Clay's Agent

The Clay CLI and Clay's Agent have the same workflow budget controls as the Clay app, so workflows built by the agent carry the same spend guardrails.

-   **Create a workflow with a budget:** `clay workflows create --budget-id <budget-id>`
-   **Change an existing workflow's budget:** `clay workflows update <workflow-id> --budget-id <budget-id>`

## Budgets for agent, MCP, API, and CLI usage

Each workspace member has an assigned budget that pays for the work they run directly through Clay's global agent and through tools outside the Clay app: AI tools such as ChatGPT or Claude connected over MCP (Model Context Protocol), the Clay API, and the `clay` command-line tool (CLI). That covers chatting with the global agent, along with any enrichment or Function that the global agent or another tool calls directly.

Workspace admins can change a member's assigned budget in the `Budget` column on the [Agent users page](https://university.clay.com/docs/mcp-settings#assigning-an-agent-user-to-a-credit-budget). For usage charged to that member, the workspace balance, the assigned budget, and the member's personal credit limit can each cap spend independently. See [which credit limit blocked a request](mcp-settings.md#which-credit-limit-blocked-a-request).

Workflows started from the global agent, MCP, the API, or the CLI still draw on the workflow's own budget, not the member's assigned budget. See [Budgets and limits](#budgets-and-limits).

## Choosing a budget when you connect an external tool

When you authorize a workspace connection from an AI tool, the Clay CLI (for example, with `clay login`), or an OAuth application, Clay shows a budget picker if credit budgets are enabled and you have access to more than one budget in that workspace. Choose a budget for each workspace that shows the picker. The selection updates your budget assignment for that workspace and applies to usage billed to you.

## Budgets and limits

Clay has two kinds of credit controls: budgets and credit limits. A budget is a shared pool of credits that a team or project spends from. A credit limit caps how much one user, workbook, or workflow can spend. Only one budget ever pays for a given credit, and that same credit counts toward every credit limit along the way.

### User credit limits

Workspace admins set each user's credit limit in the `Credit limit` column on the `Agent users` page. A user credit limit covers what that user spends through Clay's global agent, MCP, the API, and the CLI. Enrichments and workflow runs that a user starts elsewhere in the Clay app don't count toward their user credit limit.

Credit limits count spend without paying for it, so a credit is only ever charged once. When a user runs a workflow through the global agent, the workflow's budget pays, and the credits count toward both the user's credit limit and the workflow's credit limit. Credits for chatting with the global agent count toward the user's credit limit only. Counting spend against every credit limit in the chain means no one can get around a cap by calling work through something else.

### Example: a shared team budget with per-rep credit limits

A sales team of 10 reps shares a 500-credit budget, and an admin gives each rep a 100-credit user credit limit. When a rep enriches a lead through the global agent or a connected AI tool, the credits come out of the team budget and count toward that rep's credit limit. The rep can keep going until they reach 100 credits or the team reaches 500 credits, whichever comes first.

The user credit limits add up to 1,000 credits — more than the 500-credit budget — on purpose. Reps don't spend evenly: one runs a big list this week while another is on vacation, so an even 50-credit split leaves credits stuck with whoever doesn't need them. With 100-credit limits, a busy rep can use up to twice the even share, and the team still can't spend more than 500 credits. If a team needs a strict split, set each rep's credit limit to the even share instead (50 credits in this example).

### Which budget pays, and which credit limits count

The following table shows which budget pays for each kind of usage and which credit limits that spend counts toward.

| What happens | Budget that pays | Credit limits it counts toward |
|---|---|---|
| Chatting with the global agent | User's assigned budget | User's credit limit |
| A direct enrichment or Function call from the global agent, MCP, the API, or the CLI | User's assigned budget | User's credit limit |
| A user runs a workflow from the global agent, MCP, the API, or the CLI | Workflow's budget | User's credit limit and workflow's credit limit |
| A user runs a workflow in the Clay app | Workflow's budget | Workflow's credit limit |
| A scheduled or webhook-triggered workflow run | Workflow's budget | Workflow's credit limit |

## Tracking spend by resource on the Budgets page

Open a budget from `Settings` → `Budgets` to see its spend over time. Use the **Breakdown** option to see that budget's spend split by resource — **Workflows** and **Workbooks** — so you can tell how much of a budget's credits went to workflows versus workbooks.

## Managing budget access

Each budget has an access rule that controls which workspace members can assign their workbooks to it:

-   **Anyone in the workspace (default):** Any member can use this budget. Useful for shared cost pools.
-   **Specific people and groups:** Only the users or user groups listed on the budget can assign resources to it. Members not on the list will see "You don't have access to any budgets" when they try to assign a workbook. Useful for team-specific budgets.

To update access for an existing budget, open it from `Settings` → `Budgets`, click **Edit**, and adjust the access settings. To give a new member access from the invite window, see [Grant budget access when inviting members](roles-and-permissions.md#grant-budget-access-when-inviting-members).

**Adding a member to a budget's access list only grants them permission to assign workbooks to that budget — it does not move any of their existing workbooks into it.** Workbook budget assignments are always an explicit, per-workbook action.

### Do users share a budget's credit limit?

All resources assigned to a budget draw from one balance. If five people can use a 1,000-credit team budget, their assigned resources share those 1,000 credits. A budget caps spend against the workspace's credits and leaves them available to the workspace until they are used.

To cap someone's resource spend separately, create a budget with **Specific people and groups** access, grant access to that person, and assign the workbooks and workflows that should draw from it. For an individual monthly limit on AI-tool usage, see [Setting credit limits for agent users](mcp-settings.md#setting-credit-limits).

## Email alerts for budget usage

Clay sends email alerts to workspace admins when a budget reaches specific usage thresholds:

-   **75%** of the credit limit used — early warning.
-   **90%** of the credit limit used — approaching the limit.
-   **100%** of the credit limit used — budget exhausted, credit-consuming runs that draw from it are blocked.

Alerts fire once per threshold crossing. They reset when an admin increases the credit limit or resets the budget's spend.

## Resetting and adjusting budgets

Admins can increase or decrease a budget's credit limit at any time from `Settings` → `Budgets`. To reset spend, edit the budget and click **Reset usage**. You can click **Undo** before saving. The reset takes effect when you click **Save changes** and leaves the next scheduled reset date in place.

### Scheduling automatic resets

If your workspace shows **Reset frequency**, you can set it when creating or editing a budget.

-   **Never** (default) leaves resets to a workspace admin.
-   **Monthly** resets on the first day of every month.
-   **Quarterly** resets on January 1, April 1, July 1, and October 1.
-   **Annual** resets on January 1.

Scheduled resets occur at midnight UTC. A reset clears the budget's usage and restores its full limit. Unused credits don't carry over, and there is no weekly option. The **Reset** column shows the frequency and next reset date. Changing the frequency updates the schedule and keeps current usage in place until the next reset.

## Deleting a budget

Only workspace admins can delete a credit budget. Go to `Settings` → `Budgets` and delete the budget. If workbooks, workflows, or other resources are still assigned to the budget, Clay asks you to choose where they go: reassign them to a different budget, or pick **No budget** to leave them without one. The confirm button reads **Reassign & delete** when resources need to be moved, or **Delete budget** when nothing is assigned.

### Will deleting a budget unpause my workflows?

No. Deleting (removing) a credit budget doesn't unpause, resume, or turn on anything. Workflows, workflow triggers, signals, and tables you paused stay paused until you turn them back on yourself.

### What happens to spend after a budget is deleted?

Deleting a credit budget removes that budget's credit limit. Anything that was assigned to the budget and is still active can start spending credits again:

-   Future spend from reassigned resources counts toward the replacement budget. Historical spend stays with the original budget.
-   Resources left with **No budget** spend from your workspace's credits, subject to any other limits (such as credit spend limits) that still apply.
-   Runs already in progress keep running. Any credits they use after the deletion are no longer capped by the deleted budget.

If a resource was stopped only because the budget ran out of credits, it can start processing again once the budget is deleted.

### Before you delete a budget to set up a new run

If you want everything to stay stopped while you delete a budget (for example, before setting up a new budget for a fresh run), check the following first:

1.  Every trigger on the workflows assigned to the budget is paused.
2.  No workflow runs are still in progress.
3.  Nothing else assigned to the budget — such as tables set to auto-run — is still on.

Once those are off, you can safely delete the budget and set up the new run.

## Credit budgets vs. credit spend limits

Clay has two distinct credit governance features for Enterprise workspaces:

| Feature | What it does | Where to find it |
|---|---|---|
| **Credit budgets** | Named credit pools — assign workbooks and workflows to a budget and track spend across teams. | `Settings` → `Budgets` |
| **Credit spend limits** | Per-workbook credit caps — set a maximum spend for a single workbook or table. | [Workbook credit limit settings](credit-spend-limits-faq.md#how-do-credit-limits-work) |

These features are complementary. You can use spend limits to cap individual workbooks while also assigning them to a budget for team-level cost attribution. For the per-row cap in eligible Use AI columns, see [Clay Credit Budget in Use AI](use-ai-integration-overview.md#cells-showing-this-request-exceeds-your-budget-limit-clay-credit-budget).

**Note:** Neither credit budgets nor credit spend limits can be applied directly to a Function. Credit limits apply to a workbook as a whole — including all Function calls that workbook makes. There is no per-Function credit cap. To limit how much a specific workbook spends (including its Function calls), assign it to a budget with a credit limit or set a per-workbook credit spend limit on it.
