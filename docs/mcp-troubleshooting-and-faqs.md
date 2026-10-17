---
title: MCP troubleshooting and FAQs
description: Fix common Clay MCP connection, Function, and ChatGPT issues, and get answers about MCP access, credits, data, and limits.
last_synced: 2026-11-19T07:38:55.115Z
---

# MCP troubleshooting and FAQs

Answering the most common questions regarding MCP.

## **Troubleshooting**

### **Diagnosing a problem: is it Clay or the AI tool?**

This is the most important first step, and the hardest to call without a framework. The clearest way to triage:

Open your browser's Dev Tools (`right-click → Inspect` → **Network** and **Console** tabs) and reproduce the failing action. Then look at what you see:

-   **If the request never leaves the AI tool, or you see a 403 error on an OpenAI endpoint** (e.g. `/backend-api/ecosystem/call_mcp`), the block is happening at the AI tool's layer — not Clay. Your admin needs to enable the app or actions at the org level in ChatGPT or your AI tool's admin settings.
-   **If the tool call reaches Clay and errors there** (e.g. a Function won't enable, integration settings error, or enrichment returns blank), it's Clay-side and the troubleshooting steps below apply.

A useful rule of thumb: when the same prompt works in Claude but fails in ChatGPT, the cause is usually a ChatGPT org-level restriction rather than anything in your Clay configuration.

### **Connection and authentication errors**

#### **The consent screen warns `Unverified application`**

Clients that register themselves at connection time — a CLI connection like `claude mcp add`, or an editor such as Cursor or VS Code — aren't pre-verified by Clay, so the OAuth consent screen labels them `Unverified application`. This is expected and doesn't block the connection.

**Fix:** None needed if you started the connection yourself — approve it and continue. If the client name is unfamiliar, deny it: a self-registering client supplies its own name, so the name alone doesn't confirm which app is asking. Connecting through an official connector (`Claude → Settings → Connectors`, or [**claude.com/connectors/clay**](https://claude.com/connectors/clay)) skips the warning.

#### **Rep connected to a personal workspace instead of the company workspace**

This happens when a rep runs the Clay MCP connection flow in their AI tool _before_ accepting their Clay workspace invite. The OAuth flow spins up a personal workspace instead of connecting to the company workspace, and the rep won't appear in the `Agent users` table on the `Agent users` page.

**Fix:**

1.  Have the rep disconnect Clay from their AI tool's connector settings.
2.  Accept the workspace invite via email first.
3.  Reconnect Clay in the AI tool and select the company workspace during re-auth.

If the original invite expired, resend it from `Settings → Team`.

#### **A Viewer can connect through MCP for Reps**

The Viewer role controls access in Clay’s web app. Viewers can connect through MCP for Reps when workspace policy allows their client, and routine access still depends on how the routine is shared. If authorization fails, verify the viewer accepted the workspace invite and check **Allowed MCP clients** in `Agent users`.

#### **An invited rep is missing from Agent users**

If **Invite users** says the person is already a member and you can’t find them in `Agent users`, check **Settings → Team** for a pending invite. Ask the rep to accept it. An active member can appear in `Agent users` before connecting Clay to an AI tool.

#### **Enrichment returning no results after connecting**

If a rep's connection appears active but enrichments return nothing, the connection may have gone out of sync.

**Fix:** Have the rep disconnect Clay from their AI tool's connector settings and reconnect. This refreshes the connection and resolves it in most cases.

### **Functions not working or not appearing**

#### **A Function is enabled for MCP but reps can't find it**

Check the following in order:

1.  Confirm the Function has been published. If it has only ever been a draft, open it and click `Review changes` → `Publish`. Then check its integration settings.
2.  Confirm `Users` is checked under `Edit function settings` → `Integrations` — not just that the function exists. If the rep has the **Sales Rep** role, also confirm `Sales rep` is checked under `Roles`.
3.  Confirm the function has a **name and description** set. These are required for reps to see and invoke it.
4.  Confirm the function has an **enrichment or output column** — toggling MCP and setting inputs alone won't populate data without a column that actually returns results.
5.  Confirm the rep is an active member of the workspace and the MCP client is connected to that workspace.

If you edit a published Function, reps keep running the published version through MCP. To make your draft changes available to reps, click `Review changes` → `Publish to function`.

#### **A rep gets "Routine "workflow:..." not found or unavailable through MCP"**

When a rep calls a Clay workflow from Claude, ChatGPT, or another AI tool and the workflow isn't available to them, Clay MCP returns this error:

`Error: Routine "workflow:<id>" not found or unavailable through MCP. Check MCP access permissions and the workspace connected to this client. Call list_subroutines to see available routines.`

Clay returns the same error whether the workflow doesn't exist, hasn't been exposed through MCP, or isn't shared with the rep's role, so the message alone doesn't tell you which applies. For reps with the **Sales Rep** role, the usual cause is that the workflow isn't shared with that role. Admins, Editors, and Viewers can always use a workflow that's exposed through MCP, but the Sales Rep role must be switched on for each workflow — which is why a workflow can work for you and fail for your reps.

To share a workflow with the Sales Rep role (requires a workspace admin or editor):

1.  Open the workflow and go to its settings.
2.  In the `Integrations` section, under `Products`, make sure `Users` is checked. This exposes the workflow through the Clay public API, CLI, and MCP. The `Roles` field only appears once a product is checked.
3.  Under `Roles`, check `Sales rep`. `Admin`, `Editor`, and `Viewer` are always checked and can't be unchecked. `Sales rep` starts unchecked.
4.  Click `Save changes`, then have the rep run the tool again in their AI tool.

Repeat these steps for every workflow your reps call through MCP. If the error persists, have the rep ask their AI tool to call `list_subroutines` to see which workflows and functions they can access, and confirm they're connected to the right Clay workspace.

#### **Function name conflicts with a built-in Clay tool**

If a custom function is named too similarly to a default Clay MCP tool, the AI tool may invoke the default one instead.

**Fix:** Prompt the AI tool to `List subroutines` (the MCP tool that lists your available Functions), then call the specific custom Function by its exact name. When naming functions, avoid generic terms like "find contacts" or "enrich company" that overlap with Clay's built-in capabilities.

#### **A people or company search uses the wrong Function**

Ask the AI tool to use Clay’s built-in people or company search and include the criteria in your prompt. For example, ask it to find sales directors and VPs at a named company. A custom Function can accept only the inputs configured by its author, so it may omit filters available in built-in search. For API or CLI search syntax and limits, see [Searches](https://developers.clay.com/searches).

#### **"Failed to update integration settings" when enabling a Function for MCP**

If you see this error, hard-refresh the page. If it persists, recreate the Function under a different name and try again — or contact Clay support.

#### **A Function works fine inside Clay but errors when invoked through Claude or ChatGPT**

The most common cause is a **field-mapping or input mismatch**. When a Function is triggered via MCP, the AI tool passes inputs by matching field names — so if the names don't align, the wrong value gets passed (or nothing gets passed at all).

**Fix:** Use `MCP Caller Email` — the email address of the rep who triggered the Function — as an explicit input wherever the function needs to identify the calling rep (e.g., to look up their Outreach mailbox or Salesforce ownership). Ensure input field names match the output field names from any upstream step (like Find Contacts) so the AI tool maps them correctly.

#### **A workflow needs the identity of the rep who started it**

In a workflow, any node can map the email of the signed-in Clay user who started the run.

1. Open the node and go to its input mapping.
2. In the variable picker, open the **Metadata** group and select `callerEmail`.
3. The mapped input shows as `Metadata · callerEmail`.

Clay fills `callerEmail` from the account that started the run, such as the rep calling the workflow through MCP. Use this value when the workflow needs to identify the caller.

A workflow's `callerEmail` is empty when no signed-in user started the run, for example scheduled, table, or webhook runs. When it's empty, a step fails if its mapping to `callerEmail` is required. Clay skips optional inputs mapped to it. `callerEmail` can't be used as a Repeat source.

### **ChatGPT-specific issues**

#### **The Clay widget goes blank or buttons stop working in ChatGPT**

This is a rendering issue on the ChatGPT/OpenAI side rather than in Clay — the same flows work in Claude.

**Fix:** Close the tab, reopen it, and hard-refresh (`Cmd+Shift+R` on Mac, `Ctrl+F5` on Windows). If it persists, clear cache and cookies and restart the browser.

#### **403 Forbidden — "MCP Tool is disabled by this workspace admin"**

Clay does not generate this error message. It comes from ChatGPT's policy layer, meaning your organization's OpenAI admin has not enabled the MCP app or specific actions at the org level.

**Fix:** Your OpenAI workspace admin needs to enable the Clay app and its associated actions in ChatGPT's admin settings. To confirm this is the cause: open Dev Tools → Network → reproduce the failure — you'll see a 403 on `/backend-api/ecosystem/call_mcp`.

#### **A custom Function action isn't available in ChatGPT even after enabling it**

Clay MCP exposes several distinct actions to ChatGPT. In some enterprise accounts, org admins enable the Clay connector but don't enable all of its individual actions — the action named `run_subroutine_no_mapping`, which executes custom Functions, is a common one to miss. This means Functions that work in Claude fail silently in ChatGPT.

**Fix:** Your OpenAI workspace admin needs to review the Clay connector's action list in ChatGPT's admin settings and ensure all actions are enabled, not just the connector itself. This is an OpenAI-side access control, not a Clay configuration issue.

### **Salesforce account queries return no results**

Clay’s built-in MCP account and contact queries read the records synced to Audiences. A Salesforce connection used in Clay tables does not make those records available to the built-in queries.

1.  Confirm that the AI client is connected to the intended Clay workspace and that the workspace has MCP access to Audiences.
2.  Check that the Salesforce Accounts import has synced records to Audiences. Include any fields you want to filter by in the import mapping, such as a custom CSM owner field. See [Importing from Salesforce](https://university.clay.com/docs/audiences#importing-from-salesforce).
3.  If the records are present, check [Audiences controls](https://university.clay.com/docs/mcp-settings#audiences-controls). When Salesforce owner restrictions are enabled, Sales Reps see only accounts they own, and their Salesforce user ID must be mapped.

If your workspace does not use Audiences, you can still [look up or import Salesforce records in a Clay table](https://university.clay.com/docs/salesforce-integration-faqs).

### **Salesforce User sync is not configured for this workspace**

If an account query shows this error, check **Sync user IDs from audiences** on `Agent users`. The toggle requires a Salesforce audience import in **Companies**. Once the sync matches the rep, the rep’s Salesforce ID appears in the users table.

If your workspace should let reps query across the synced audience, an admin can turn off **Restrict account querying by Salesforce owner**. This broadens access for users with the Sales Rep role.

### **Audiences data is accessible in Claude but returns generic results in ChatGPT**

The MCP exposes the same tools and Audiences capabilities to both Claude and ChatGPT — there's no platform-specific restriction on Audiences access. When ChatGPT returns generic results where Claude returns rich Audiences data, the cause is almost always an org-level action restriction on the OpenAI side (same fix as above).

Being more explicit in your prompt also helps — e.g. `Search companies in Clay Audiences` rather than asking generically about an account.

## **FAQ**

### **Setup and access**

**Do agent users need a full Clay seat?**  
Yes — every rep using MCP must be invited to the Clay workspace. However, you can assign them the **Sales Rep** role, which grants access exclusively through the MCP interface (Claude, ChatGPT, etc.). Reps with this role can't see the Clay UI, edit tables, view API keys, or access workflows directly. It's the lowest-permission profile for MCP access.

**What's the minimum setup to get reps running?**  
Invite reps to your workspace, assign a credit budget, and share the connection instructions for their preferred AI tool. Functions and Audiences are additive — they improve the experience but aren't required to start.

**If we're SSO-enabled, do users still need to be added to the Clay workspace?**  
Yes. If a user isn't explicitly added to your workspace, they won't have access to your Clay data, workflows, or MCP — regardless of SSO. Add the specific users from `Settings → Team`.

**Where are the MCP settings?**  
Workspace-level MCP controls live on the `Agent users` page, which you open from the sidebar on the Clay homepage. That's where you invite reps, set credit limits, and monitor usage. The setting for individual Functions is the `Users` checkbox, in the `Integrations` section of each Function's `Edit function settings`. Workflows have the same checkbox under `Integrations` in `Workflow settings`.

**Do reps need their own API keys to run Functions?**  
No. Functions execute server-side within your workspace using credentials stored at the workspace level. Reps don't need their own keys to any of the integrations a Function uses — they just invoke it by name.

### **Credits and cost**

**How many credits does a people or company search use?**  
People and company search is free — it runs a lookup against Clay's database without consuming credits. Credits are only consumed when MCP triggers an actual enrichment (finding an email, phone number, tech stack, etc.) or invokes a Function that enriches.

**Does querying Audiences data cost credits?**  
No. Asking questions about data that's already synced to Audiences consumes **actions, not credits**. Credits are only consumed if the query triggers a live enrichment or Function run.

**When a rep runs a Function through Claude or ChatGPT, does it cost the same as running it directly in Clay?**  
Yes. Credit cost is identical regardless of where the Function is triggered. If a Function uses 15 action credits and 5 data credits inside Clay, it costs the same via MCP.

**How do we prevent reps from burning through credits?**  
Set a default credit limit on the `Agent users` page before reps connect — this applies automatically to every new rep. You can also set per-user overrides for heavier or lighter users. The **Sales Rep** role provides an additional layer: reps with this role can only invoke Functions and workflows that you've explicitly enabled.

**Can I remove a rep's "connected" status from the Agent users page?**  
To remove workspace access, remove the member in **Settings → Team**. A credit limit of `0` blocks paid activity subject to that cap. Eligible searches can still run.

### **Product behavior**

**When a rep sends outreach from Claude or ChatGPT, does it go through their sequencer or personal email?**  
It depends on whether a Function has been built for it. To send through a sequencer (e.g. Outreach), your ops team needs to build a Function that includes the sequencer column and exposes it via MCP. Reps can then select which sequence to send to directly from the MCP widget as a Function input — no need to hardcode a specific sequence into the Function. Without a Function configured for this, the AI assistant can send through a connected email provider like Gmail, but it won't touch your sequencer automatically.

**When a rep builds something in Claude or ChatGPT, does it become a Clay table?**  
Only if they click `Open in Clay`. Most one-off operations — finding a contact's email, researching one account — don't create a table by default. Results live in the chat session unless explicitly opened in Clay.

**Can I upload a CSV and run it through a Function via MCP?**  
Not via a direct upload, but in Claude you can share a CSV in the conversation and Claude will call the Function once per row. There's no dedicated bulk-upload mechanism via MCP; for true bulk processing, use Clay directly.

**Can Function inputs map automatically from the Find Contacts output?**  
Yes — when Claude or ChatGPT chains a Find Contacts result into a Function call, it maps fields by name. If your Function's input field names match the output field names from Find Contacts, the AI tool will map them reliably without needing explicit instructions. Mismatched names are the most common cause of empty or incorrect Function inputs.

### **Data and Audiences**

**What does "ask questions about accounts" actually see?**  
It runs a read-only query against your Audiences data layer. It can only see fields you've synced and exposed to Audiences — nothing outside that. It doesn't write back to records, which is why Audiences activity triggered through MCP won't appear in the Audiences Activity UI. Querying Audiences this way uses actions, not credits.

**MCP is returning data that I can't see in Audiences. Where is it coming from?**  
This typically happens with data from converted leads. When a lead is converted to a contact in Salesforce, some of the associated data isn't currently displayed in the Audiences UI — but it is still stored and retrievable via MCP queries. It's not missing; it's just not visible in the Audiences view.

**Does MCP have access to the same data in ChatGPT as in Claude?**  
Yes. The MCP exposes the same tools, Functions, and Audiences access to both platforms. If you're seeing a significant difference in what each returns, the cause is almost always a ChatGPT org-level restriction (see Troubleshooting above), not a difference in MCP capabilities between platforms.

### **Security and data privacy**

**Does Clay's MCP use our data to train AI models?**  
No. Both Anthropic (Claude) and OpenAI (ChatGPT, Codex) exclude commercial and API customer data from model training by default. Clay's MCP operates through their commercial APIs, so your workspace data is not used for training. Clay itself does not store customer table data for other customers and acts as a data processor under standard data protection agreements.

**How do Anthropic and OpenAI handle data from MCP requests?**

-   **Anthropic (Claude):** Commercial and API data is excluded from training. Data is retained briefly for abuse monitoring only and never used for model training. For qualifying organizations, Zero Data Retention (ZDR) means data isn't stored at rest after the API response.
-   **OpenAI (ChatGPT, Codex):** API, Enterprise, and Business data is not used for training by default. Inputs and outputs may be retained for a limited period to provide the service and detect abuse, then deleted unless legally required. ZDR is available for eligible endpoints.

These policies are set by Anthropic and OpenAI and may change. For the most current information, refer to [**Anthropic's privacy policy**](https://www.anthropic.com/legal/privacy) and [**OpenAI's usage policies**](https://openai.com/policies).

**What can the AI tool actually access in our workspace when reps connect via MCP?**  
The AI tool can only call Clay tools and the Functions and workflows that a workspace admin or editor has explicitly enabled — it cannot browse tables, view raw workspace data, or access anything outside of what enabled Functions and workflows return. Specifically:

-   Functions and workflows: only those with `Users` checked in their `Integrations` settings. For reps with the **Sales Rep** role, `Sales rep` must also be checked under `Roles`.
-   Audiences data: only if admin has enabled `Sync user IDs from audiences`
-   Account scope: admins can restrict reps to only accounts they own in Salesforce
-   Credit controls: admins set spending limits per user

### **Scale and limits**

**Is MCP designed for bulk use cases?**  
MCP supports targeted research and moderate-scale operations directly from your AI tool. You can search for contacts across multiple companies at once (e.g. `Find sales leaders at Clay, Ramp, and Figma`), search for companies by criteria like headcount or location, and invoke a Function across a batch of contacts (e.g. `Use my email generator for these 20 contacts`). Results paginate in groups of 20, with a `Load more` option — up to 100 results (5 pages) total. For results beyond 100, or for true bulk processing (thousands of rows, automated workflows), use Clay directly.

**Can I connect Clay MCP to other AI tools like Cursor or VS Code?**  
Yes. Alongside the Claude, ChatGPT, Microsoft Copilot, and Glean connectors, Clay's MCP server accepts clients that register themselves at connection time over OAuth — which covers editors like Cursor and VS Code, and local clients like Claude Code and Claude Desktop. Since Clay hasn't pre-verified these clients, the consent screen labels them `Unverified application` (see Troubleshooting above). Self-hosting the Clay MCP server itself isn't supported — every client connects to Clay's hosted server.
