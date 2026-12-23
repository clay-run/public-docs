---
title: Claygent builder
description: Build smarter agents faster
last_synced: 2026-10-27T17:00:17.792Z
---

# Claygent builder

Build smarter agents faster

Claygent builder is the centralized hub for building, testing, and deploying Claygents — Clay's AI agents designed for judgment-based GTM work like account research, lead scoring, outbound copywriting, and persona classification.

With Claygent builder, you can build agents conversationally using Sculptor, test for free on your production data, add business context and documents directly to your prompts, save reusable instructions as skills, and deploy agents across all your workflows from one place.

For example, you could create:

-   **Lead scoring agent**: Evaluates prospects against your ICP and outputs a score (1-100) with rationale.
-   **Outbound email agent**: Writes personalized cold emails using your ICP definition, tone guidelines, and enriched data.
-   **Account research agent**: Summarizes what a company is doing right now, surfaces recent news, funding events, and hiring signals.
-   **Persona classification agent**: Categorizes contacts by tier, buying role, or persona type.

## Getting to Claygent builder

Click `Agents` in the left-hand navigation bar.

Three ways to start building:

-   **From scratch** — blank canvas with full text editor and Sculptor available on the side.
-   **With Sculptor** — describe what you want in plain language and Sculptor drafts the full agent for you (fastest path).
-   **From a template** — pre-built starting points for prospecting, account scoring, contact scoring, and copywriting.

### Creating a Claygent from an existing table

If you've already built a Claygent prompt in a table that works well, you can save it as a reusable agent:

1.  Click on your `Use AI` column name.
2.  Select `Edit column`.
3.  Click `Create Claygent` in the top right.
4.  Your prompt, variables, and test cases transfer to Claygent Builder.
5.  Now you can deploy it across other tables.

This is useful when you've refined a prompt in one table and want to reuse it elsewhere without starting from scratch.

**Note:** The Use AI column editor also has a **Templates** dropdown with a **Save as template** option. This is different from **Create Claygent** — "Save as template" stores the column's current configuration as a reusable column template that appears in the "Templates for Use AI" browser (open via Templates → **Browse templates**, then filter to **Created by: You**). Column templates are not standalone Claygents and will not appear in the Claygents section of the sidebar. Use **Create Claygent** when you want an agent you can deploy and manage across multiple tables.

## Building an agent with Sculptor

Sculptor is Clay's conversational agent builder. Describe what you want your agent to do in natural language, and Sculptor generates the prompt, variables, output format, and test cases.

**Example prompt for Sculptor:**

_"Build an agent that scores a lead against our ICP and outputs a score from 1 to 100 with a short rationale explaining the score."_

Sculptor will:

1.  Define the prompt logic.
2.  Set up variables (company name, contact title, industry, etc.).
3.  Format the output (score plus reasoning).
4.  Create test cases so you can see it in action.

### Iterating with Sculptor

You can refine your agent by telling Sculptor what to adjust:

_"Adjust the scoring so company fit is weighted at 60% and persona fit at 40%. Also break out company size as its own factor."_

Sculptor rewrites the prompt and shows a "Prompt updated by Sculptor" confirmation. This saves the new prompt text — it does **not** re-run the test automatically. Click **Run** in the test panel to see how the updated prompt performs. Click **Save** to persist your changes to version history.

### Resuming previous conversations

Sculptor saves conversation history for each Claygent. Click the **chat history** button (clock icon) in the Sculptor panel to browse and resume previous conversations for the Claygent you are currently viewing. See [Weekly Sculptor conversation limits](sculptor.md#weekly-sculptor-conversation-limits) for how new Claygent Builder chats count toward your workspace's limit.

## Configuring your agent

### Business context

Your company description, ICP, and buyer personas auto-populate from workspace settings. Your Claygent pulls from this automatically to write on-brand output.

If you haven't filled yours in yet, go to `Settings`, enter your domain, and Clay will research for you.

### Document uploads

Attach tone guides, messaging docs, PDFs, or CSVs directly into your agent. For copywriting agents, this ensures the Claygent writes in your voice, not a generic AI voice.

**Limits (PDF files):** Maximum 10 files, 50 MB per file, and 1,000 pages per PDF.

**Important:** After uploading a file, wait until its status shows **Completed** before saving. If you save before the upload finishes, the file will not be attached and your agent will run without that document.

**Using an uploaded document in your prompt:** Claygent uses an uploaded document only when your prompt mentions it. Uploading a file doesn't add it to every run on its own. To point your Claygent at a document, type `@` in the prompt and select the document from the list. If your Claygent seems to ignore a document you uploaded, check that the prompt @-mentions it.

**Who can manage uploaded documents:** Workspace Admins and Editors can upload, rename, replace, and delete documents in the **Browse documents** window. Admins and Editors can delete any document in the workspace, including ones someone else uploaded. Viewers can't upload or delete documents.

### Web search

Enable web search when your agent needs live research (recent company news, hiring signals, etc.). Disable it when working from data already in your table to keep runs faster and more consistent.

**Note:** For Clay parallel models (Argon, Neon, Helium, and similar), web search is a required component — the toggle appears greyed out because it is always active and cannot be turned off for these models. This is expected behavior, not a missing feature.

### Find contacts and jobs tool

Give your Claygent access to find people and jobs data directly. This enables prospecting workflows like "find the best person who would manage growth at a company" — where the right title varies by company size.

### Custom MCP server

Connect any external MCP (Model Context Protocol) server to your Claygent as a tool — including servers you host yourself to give Claygent access to your organization's first-party data. This lets your agent interact with your own internal systems as well as third-party services like Salesforce, HubSpot, Gmail, or Google Calendar, and gives you access to thousands of connectors through catalogs like [Smithery](https://smithery.ai/) and [Pipedream](https://mcp.pipedream.com/).

**Note:** Custom MCP server connections are available on Enterprise plans. Self-serve customers can request access by contacting support to join the beta.

**Model requirement:** Custom MCP tools require a non-Clay model with your own private API key — Clay's shared parallel models (Neon, Argon, Helium, and similar) do not support tool calling and will show "Tools are not available for the selected model." To use custom MCP, select a Claude Sonnet/Opus 4 series or GPT-5 series model in the model picker and connect your own Anthropic, OpenAI, or Gemini API key via the account dropdown.

To add a custom MCP server from Claygent builder:

1.  Open your Claygent and go to the **Configuration** panel.
2.  Scroll to the **Tools** section and click **Add custom MCP server**.
3.  Give the connection a name.
4.  Enter the MCP server URL.
5.  Enter an API key if the server requires one (open endpoints don't need a key).
6.  Click **Save**.

You can also add MCP server connections workspace-wide from `Settings` → `Connections` → `+ Add connection` → `Custom MCP Server`. Connections added there appear automatically in your Claygent's MCP connections list.

**Tips for using custom MCP servers:**

-   **Be specific in your prompt.** Tell the Claygent exactly which service to access and what to do — for example, _"Use the Salesforce tool to add \{Company Name\} as a lead in my workspace."_
-   **Limit to 2–3 servers per run.** Enabling too many MCP servers at once can confuse the agent and produce inconsistent results.
-   **Chain servers for multi-step workflows.** For example: add a lead in Salesforce, research their background online, then draft a summary doc in Notion.
-   **OAuth is not currently supported.** Use API key authentication or open (unauthenticated) endpoints.
-   **API key transmission format.** When an API key is provided, Clay sends it to your MCP server as `Authorization: Bearer <your-key>`. Enter the key value directly — unencoded and without any prefix. Custom header names are not configurable.

### Model selection

If an Account Agent’s **Configuration** panel has no **Model** section, Clay chooses the model for that agent. See [Account Research Agents](account-research-agents.md) or [Account Agents in Workflows](account-agents-in-workflows.md#which-model-does-the-agent-use) for details.

New Claygents you build in Claygent builder start on `Auto`, which routes each task to the model that fits it:

-   A fast, inexpensive one for a straightforward lookup
-   Stronger ones for hard research

Each run gets an appropriate model without you picking one.

Claygents you built earlier keep the model they already use, as do duplicates of them.

In the model selector, `Auto` sits at the top as a toggle. Switch it off to see the full model list, where you can choose a specific model at any time. This lets you test output quality without touching the prompt.

**Note: per-row cost varies under `Auto`.** Each row is billed at the rate of whichever model ran it. For how model rates work, see [How AI is priced](ai-pricing.md).

Clay's parallel models differ in power and cost:

-   **clay-argon** — Strongest model for deep research and complex multi-step analysis.
-   **clay-neon** — Good balance of capability and speed for moderately complex tasks.
-   **clay-helium** — Fastest and most cost-effective among Clay parallel models.

**For multi-step web research tasks** — such as finding contacts by searching Google and then visiting each profile page to verify details — prefer **clay-argon** or **clay-neon**. Clay's parallel models route to a dedicated research engine; within that engine, Argon handles the most thorough research and Neon covers moderately complex tasks. If a Claygent output explains that it could not complete all required research steps within its available budget, switching from Helium or a lightweight third-party model to Argon resolves the issue.

**For classification and categorization tasks** (assigning a contact or record to a fixed list of labels using data already in your table), lighter models such as **clay-helium**, **GPT-4o mini**, or **Claude Haiku** work better than Argon. Argon is designed for deep research and complex reasoning — on a simple "pick one label from this list" task, it tends to return multi-sentence explanations and reasoning traces rather than a clean single-value response. Lighter models follow concise output instructions more reliably and cost less per run.

To get a clean single-value response (for example, "Sales" rather than "This contact is best categorized as Sales because their title indicates..."):

1.  Switch the model to **clay-helium**, **GPT-4o mini**, or **Claude Haiku**.
2.  Define a JSON output schema (see **Output schema** below) with a single `string` field for the category name.
3.  Add one or two examples in your prompt showing the expected output format — for example: _"Example output: Sales"_. The **Sculptor** tool can generate these automatically.

**Note:** Switching to a non-parallel model (GPT-4o mini, Claude Haiku, etc.) also disables mandatory web search, which keeps runs faster and more consistent when classifying from data already in your table.

**Reasoning effort**: Reasoning effort is not configurable in the Claygent interface. Claygent and Use AI column settings don't include a reasoning effort picker, so there is no option to set the reasoning level to low, medium, or high. When comparing models for research or analysis tasks, the primary control over reasoning depth is the model you select.

### Output schema

When you need a Claygent to return structured data — multiple typed fields instead of free text — define a **JSON Schema** in **Define column outputs** in the column settings.

Common errors when writing schema by hand:

-   **Missing `items` on an array field.** Every field with `"type": "array"` must include an `"items"` object that specifies the element type — AI models require `items` to produce structured array output. Without it, the column fails: you may see `Invalid schema for function 'returnData': In context=('properties', 'fieldName'), array schema missing items` in the column settings, or rows will fail with a generic **`Error. Please retry or contact Clay support.`** message. Fix it by adding `"items"`:

    ```json
    "keyIndicators": {
      "type": "array",
      "description": "Short phrases supporting ICP fit.",
      "items": { "type": "string" }
    }
    ```

-   **Trailing comma in the JSON.** Standard JSON does not allow a comma after the last property in an object or array. A stray trailing comma — for example `"items": { "type": "string" },` when `items` is the last property — causes a parse error displayed as: `Your JSON Schema configuration is invalid. Please try using the "Generate from prompt" button in the column config to create a valid schema, or check your JSON Schema for formatting errors.` Note: if you see the "array schema missing items" error but `items` is already present, a trailing comma elsewhere in that object is the likely cause — the in-app AI debugger may point to the wrong issue. When you save the column or run a test preview, Clay catches a trailing comma before the column runs: it shows `Your output JSON schema isn't valid JSON.` followed by the parser's error message, and won't save the column until you fix the JSON.

-   **Numeric enum with integer type (Grok models).** Grok models have stricter structured output requirements than other providers. Combining `"type": "integer"` with a numeric `"enum"` array — for example `"enum": [1000, 500, 100]` — causes a `Bad Request` (400) error that surfaces as `Error: Bad Request` on every row. Other providers (Claude, GPT-4o, Gemini) accept this combination without error. Two fixes:
    -   **Remove the enum**: delete the `"enum"` array and keep only `"type": "integer"`, letting the model return any integer.
    -   **Switch to strings**: change `"type"` to `"string"` and quote the enum values (`"1000"`, `"500"`, `"100"`).

-   **`object` field with `additionalProperties: false` but no `properties` defined — sub-fields always come back empty.** An `object` field that sets `"additionalProperties": false` without a `"properties"` map is syntactically valid JSON Schema, but it tells the AI provider that no sub-fields are permitted. The model always returns `{}` for that field — the column runs and completes with no error message, but none of the structured data you expected appears. Fix: add a `"properties"` map listing every sub-field you want the AI to populate:

    ```json
    "engagementSummary": {
      "type": "object",
      "description": "Summary of engagement metrics.",
      "properties": {
        "totalPosts": { "type": "number" },
        "avgLikes": { "type": "number" }
      }
    }
    ```

-   **Field named `confidence` overrides Clay's built-in confidence indicator.** Clay automatically adds a `confidence` field to your output schema with enum values `low`, `medium`, `high`, and `very high` — but only when your schema does not already define one. This field drives the red/yellow/green color indicator on each response cell. If you define your own field named `confidence` (for example, as a numeric score), Clay skips injecting its own, and your custom field's values are used for the color indicator instead. Numeric values are mapped through thresholds to the text enum — for example, `0.98` maps to `very high` — which may not match the color you intend for your own scoring scale. To fix it, rename your custom field — for example, to `confidence_score` — and rerun the column. Clay will then inject its own `confidence` field and the color indicator will work as designed.

To avoid writing schema by hand, click **Generate from prompt** to have Clay auto-generate a valid schema from your prompt.

## Skills

Use a skill to give Claygents reusable instructions, such as the steps and quality checks for researching an account. Skills are shared across the workspace. An agent sees the names and descriptions of its enabled skills and loads the instructions when it needs them.

### Create and enable a skill

1.  Open **Skills** in the Claygent's configuration and click **Create skill**.
2.  Enter a **Skill name** (up to 80 characters), a **Description** of when to use it (up to 500 characters), and the **Instructions** (up to 50,000 characters).
3.  Click **Create skill**. Select the checkbox next to the skill to enable it for the agent, then save the agent.

Workspace members with edit access can create, edit, and delete shared skills. Use the pencil or trash icon next to a skill to edit or delete it. Each saved agent version keeps a copy of its enabled skills. To apply an edit, open the agent and save a new version. Deleting a shared skill removes it from the list for future use. Existing saved versions keep their copies.

## Testing before you deploy

**Note:** You can have up to 10 test cases at a time for free (you can delete and add new test cases to keep testing). Test runs don't cost credits.

Run test cases to see your Claygent stream its reasoning live. You can:

-   Import test data from existing table rows.
-   Generate test inputs with AI.
-   Save test cases as a reusable suite.
-   Compare outputs across different versions.

### Testing different models

Compare outputs across different AI models without changing your prompt. Switch models in the configuration panel and run tests side-by-side to find the best performance for your use case.

This is especially useful when you want to balance output quality against cost and speed.

## Deploying your agent

Once you're happy with the output:

1.  Go to any table and add an AI column.
2.  Find the `Use a saved Claygent` card. Click `Browse agents` if the agent is outside your three most recent.
3.  Select the agent you just built.
4.  Variables automatically map to your table columns.
5.  Save and run.

You can also deploy directly from Claygent builder:

1.  Click **Deploy** at the top of the Claygent builder editor. The **Deploy agent** dialog opens.
2.  Select **Tables**.
3.  Choose the table, map the Claygent's inputs to your table columns, and click **Add to table**.

**Deploy always adds a new column.** Clicking **Deploy** → **Tables** → **Add to table** creates a brand-new Claygent column every time — it never updates a column that's already in your table. If the Claygent is already used in the table you pick, Clay shows the warning "This Claygent is already being used in this table" but still lets you continue, and the new column gets a numbered name such as "Company Researcher (2)" with its own input mapping. To update a Claygent that's already on a table, click **Save** instead — see [What's the difference between Save and Deploy in Claygent builder?](#whats-the-difference-between-save-and-deploy-in-claygent-builder) below.

## Centralized management

From the Claygent builder home, you can see every table where each agent is running.

When your ICP changes or you need to adjust agent logic:

1.  Update the agent once in Claygent builder.
2.  Changes propagate everywhere it's deployed.
3.  No need to find and update each column individually.

This is the difference between managing duplicate prompts across multiple tables versus having a single source of truth.

## Version history

Edits to a Claygent are not auto-saved — click the **Save** button in the editor to persist your changes as a new version. The Save button is disabled when there are no unsaved changes. To access version history:

1.  Open the Claygent in Claygent builder.
2.  Click the **version badge** (e.g., **v3**) next to the Claygent's name at the top of the editor.
3.  The version history panel opens, listing all versions from newest to oldest.

To inspect any version, click its row to expand it — you can review the prompt, model settings, inputs, output format, and tools for that version. There is no automated side-by-side diff; compare versions by expanding them individually.

To restore a previous version, click the **revert** icon next to any non-current version. That version immediately becomes the current one.

### A Claygent changed before I could save

Claygent Builder can show **“This agent changed in another tab. Your edits are still here. Open the latest version in another tab before saving.”** In the workflow editor, you may see **“This Claygent has changed. Reload it before saving your changes.”** Clay uses this check to prevent an older edit from overwriting the saved version.

Keep the current editor open to reference your unsaved changes. Open the latest version of the agent in a new tab, review what changed, and apply your edits to that version before saving. If you need to reload the current tab, copy any unsaved prompt text first.

## FAQs

### What kinds of work are Claygents best for?

Claygents handle judgment-based, nondeterministic work in your GTM stack — work that requires reasoning, not just lookups. Main use cases:

-   **Account and lead research** — summarize what a company is doing, recent news, hiring signals.
-   **Lead scoring and contact scoring** — evaluate prospects against your ICP with weighted factors.
-   **Account scoring** — same idea at the company level.
-   **Outbound copywriting** — write personalized emails using your ICP and enriched data.
-   **Persona classification** — categorize contacts by tier, role, or buying persona.

### What if the data I need isn't available from standard enrichment providers?

Standard B2B data providers — Apollo, PDL, Clearbit, and similar — are built primarily for tech and SaaS firmographic data: job titles, company size, funding stage, technographics, and contact details. They typically don't carry niche, industry-specific fields — for example, property-level employee counts, room counts, or meeting space for hospitality; regional business data for non-tech verticals; or other domain-specific attributes that fall outside the SaaS dataset.

For these gaps, use Claygent. Claygent is Clay's AI web research agent — it searches Google and visits web pages to pull data directly from public sources such as property websites, industry directories, and review platforms.

To use Claygent for niche data research:

1.  Add a **Use AI** column and select **Claygent** (or deploy a saved Claygent from Claygent builder).
2.  Enable **Web search** in the **Configuration** panel. For Clay parallel models (Argon, Neon, Helium), web search is always active.
3.  Write a prompt telling the agent what to look for and which sources to check — for example: *"Visit {Website} and return the number of guest rooms, total meeting rooms, and total meeting space in square feet."*
4.  Map your table columns as inputs and run.

For guidance on structuring an effective research prompt, see [Writing AI prompts in Clay](ai-metaprompter-guide.md).

**Note:** Claygent is not a substitute for structured data lookups — email addresses, phone numbers, and standard company records should come from dedicated enrichment providers. Use Claygent to fill in the gaps where structured provider data doesn't exist.

### How do I find contact information for people who don't have professional networking profiles?

Use Claygent with web search enabled to pull publicly available contact details directly from a company's website. Many organizations — especially smaller businesses — list staff contacts on a `/contact` page or in a site directory. Point Claygent at those URLs and instruct it to extract names, titles, email addresses, or phone numbers it finds there.

To get started, enable **Web search** in your Claygent's **Configuration** panel so the agent can browse live URLs. Then write a prompt that tells the agent which company URL to visit and what contact fields to return. For guidance on structuring an effective prompt for contact extraction, see [Writing AI prompts in Clay](ai-metaprompter-guide.md).

### Who can create or edit agents?

Agent access follows your workspace permissions. Editors can create and modify agents, while viewers can reference approved agents in tables.

### Why do I see "Failed to delete file" when I try to delete an uploaded document?

Deleting a document from the Claygent **Browse documents** window needs the Admin or Editor workspace role. If you have the Viewer role, Clay won't delete the file and shows "Failed to delete file." To remove the document, ask a workspace Admin or Editor to delete it for you, or ask an Admin to change your role (see [Workspace administration](workspace-administration-documentation.md)).

### Can I duplicate a Claygent?

Yes. From the Agents homepage, click the **⋯** (three-dot) menu on any agent and select **Duplicate**. Clay creates a copy named `{original name} (Copy)` in the same workspace. Duplication is available to workspace admins and members; viewers cannot duplicate agents.

### Can I move a Claygent to a different workspace or account?

No. Claygents are scoped to the workspace they are created in, and there is no built-in export, import, or transfer feature.

To use a Claygent in a different workspace, manually recreate it using Claygent Builder in the destination workspace — copy over the prompt, model settings, any uploaded context documents, and the output schema from the original.

### Can Claygent access data from another table in my workspace?

Claygent works at the row level — it receives only the inputs you explicitly pass to it for the current row. It cannot query other tables, loop through records, or check whether a value exists elsewhere in your workspace on its own.

**Workaround: use Lookup Multiple Rows in Other Table before Claygent**

To give a Claygent access to data from another table — for example, to check whether a prospected account has a relationship (subsidiary, affiliate, or existing account) with records in a separate reference table — use a two-step column sequence:

1. Add a **Lookup Multiple Rows in Other Table** column that searches your reference table based on a shared attribute (such as company domain or account name).
2. Reference the lookup results as an input in your Claygent prompt — the matched records are passed to the agent row by row.
3. Instruct Claygent to evaluate, compare, or flag based on those returned records.

**Hard cap: 100 matching records returned per row**

The Lookup Multiple Rows action returns at most 100 matching records per row — this is a cap on results returned per lookup, not on the total size of the referenced table. You can reference a table with thousands of rows; only the first 100 records that match the filter criteria are returned. For use cases requiring comparison against more than 100 potential matches per row, split the reference table into segments, add a lookup column per segment, and combine the results in a formula or Claygent prompt. See [Lookup Rows](lookup-rows.md) for full details.

### Does testing cost credits?

No. You can have up to 10 test cases per Claygent at a time for free. You can delete and add new test inputs to keep testing. Once you deploy and run your agent in a table, standard runs follow your normal billing.

### Can I test a Claygent for free through the Clay CLI?

No. Free Claygent testing happens only in the test panel of Claygent builder in the Clay app. The Clay CLI doesn't have a command for testing a Claygent — the `clay claygents` commands let you list, view (`get`), and delete Claygents.

Work you run through the CLI uses credits the same way it would in the product. For example, testing a Workflow step that contains a Claygent with `clay workflows nodes test` is a real run of that step and is charged like any other Claygent run. To iterate on a Claygent's prompt without spending credits, test it in Claygent builder first, then use it from the CLI or in your Workflows. For more on CLI and API billing, see [Clay API & CLI](clay-api-cli.md).

### If I re-run a Claygent column on rows that already have results, am I still charged credits?

Yes. Every Claygent run costs credits regardless of whether the new output matches what is already in the cell. Clay does not compare the incoming result against the existing value before charging — a re-run starts from 0 on cost every time.

To limit cost when you only need to refresh one specific output field, create a separate Claygent column with a prompt scoped to just that field. Run only that slimmer column instead of the full multi-field agent, and you pay credits for that single field per row rather than for the complete set.

To prevent cells that already have results from being re-run automatically when new rows arrive, confirm that **Keep existing results** is on in your table's Run Settings (`⛭` → **Run Settings**). With **Keep existing results** enabled, auto-run only fires on empty or errored cells — rows with an existing result are skipped. See [Auto-run](auto-run.md) for details.

### How much does it cost to run a Claygent in production?

Fixed web research rates include **Helium** at **1**, **Neon** at **2**, and **Argon** at **3 Data Credits per row**. For more model prices, see [How AI is priced](ai-pricing.md#select-model-pricing-reference).

**Note:** New Claygents you build in Claygent builder start on **Auto**. Under Auto, per-row cost varies — each row is billed at the rate of whichever model ran it. See [How AI is priced](ai-pricing.md) for model rates.

If your goal is to find people associated with companies at scale — rather than open-ended web research — **Find People** is significantly more cost-effective: the **Find Contacts at Company** action costs 0.5 credits per row on current pricing plans (1 credit per row on legacy plans), versus 3 credits per row for Argon-based Claygent. Use Claygent when you need judgment-based research (summarizing company news, scoring leads, writing personalized outreach). Use Find People when you need structured contact lookups at scale.

When selecting a third-party model in Claygent, the **Account** dropdown in your column settings or workflow node configuration controls how billing works. With the default **Clay-managed account**, Data Credit charges can be fixed or variable depending on the model. A `~` prefix on the cost estimate (for example, `~4.8`) indicates a variable charge that Clay reconciles after each row completes. To avoid spending Data Credits on AI, click **Account** → **+ Add account** to connect your own Anthropic, OpenAI, or Gemini API key; with your own key, each Claygent row counts as **1 Action** but no Data Credits are charged.

**Note:** The **Account** dropdown and the option to use your own API key are available in both **table columns** and **Workflow Claygent nodes**. In a Workflow, the account selection is in the step's configuration panel — click the Claygent step node in the workflow canvas to open it. The **Select [provider] account** dropdown (for example, **Select OpenAI account**) appears there. This is a separate panel from the Claygent Builder's Configuration panel, which shows Model, Inputs, Outputs, Skills, and Tools but does not include account selection. After connecting your own API key in a Workflow Claygent node, run a single test record before processing all your contacts to confirm the credit spend shows 0 Data Credits per row.

### Does Claygent cache Anthropic prompts?

Clay adds Anthropic prompt-cache markers on its managed Claygent account so eligible runs can reuse parts of the prompt. With your own Anthropic key, Claygent skips those managed-account cache markers. Caching depends on Anthropic's API and the request it receives.

Prompt caching and batch processing are separate. See [connecting your own API keys](use-ai-integration-overview.md#connecting-your-own-api-keys) for how Use AI sends requests.

### Can I test different models without changing my prompt?

Yes. Switch models in the configuration panel and rerun tests to compare output quality across different AI models.

### Do I need to remove and re-add a Claygent from a table after updating it?

Save the agent in Claygent Builder and rerun the cells you want to refresh. Already completed results stay in the table until you rerun them. See [Save and Deploy](#whats-the-difference-between-save-and-deploy-in-claygent-builder) for what the next run uses.

### What's the difference between Save and Deploy in Claygent builder?

Claygent builder has two buttons at the top of the editor: **Save** and **Deploy**. They do different things, and you only need **Save** to update a Claygent that's already running in your tables.

-   **Save** stores your edits as the current version of the Claygent. New runs of linked columns pick up the saved version. A run already in progress can finish with the version it started with.
-   **Deploy** adds the Claygent to a new place (for example, a table you haven't used it in yet). Deploying to a table always creates a new column — it does not update existing columns.

For a linked Claygent that uses model settings saved on the agent, including Account Agents, change the **Model** or its connection in Claygent Builder and save. A Use AI column configured directly in the table has its own model settings. If you added a new required input or changed the input names, check the linked column's mappings before rerunning.

When you open Claygent builder from a workflow step — to create or edit the Claygent that step uses — Claygent builder shows only **Save**. The **Deploy** button is hidden there, and clicking **Save** saves the Claygent and takes you back to the workflow step you came from.

The **Save** and **Deploy** buttons in Claygent builder are disabled while Sculptor is generating changes to your Claygent, including while a Sculptor generation is queued or resuming. Wait for Sculptor to finish, then click **Save**.

To apply prompt or configuration changes to a Claygent column that's already in your table:

1.  Edit the Claygent in Claygent builder.
2.  Click **Save** (not **Deploy**).
3.  Go back to your table and re-run the existing Claygent column, or just the cells you want to refresh.

If you clicked **Deploy** after an edit and now see columns such as "Company Researcher (2)" or "Company Researcher (3)", those are additional deployments. You can rerun the original linked column.

### I switched to a cheaper model in my Claygent column but new runs still charge the old price — why?

First check where the model is configured. If the column uses a model saved on a linked agent, update it in Claygent Builder as described in [Save and Deploy](#whats-the-difference-between-save-and-deploy-in-claygent-builder). If the column has its own model settings, closing the panel after editing the model shows a **"Save changes?"** dialog. Choosing **"Don't save"** keeps the previous model.

To apply the change:

1.  Open the column settings (click the column name → **Edit column**).
2.  Check that the **Model** picker shows the model you want.
3.  If it still shows the old model, re-select your target model.
4.  Click **Save** in the column settings panel — or when the "Save changes?" dialog appears on close, click **Save changes**.

After saving, run a test row to confirm the credit cost has updated. Click the completed cell to open the **cell details** panel, which shows the credits charged for that run.

### Can I still edit prompts directly in tables?

Yes, but centralizing in Claygent builder gives you version control, free testing, and the ability to update once and deploy everywhere. It's the better choice for agents you'll reuse or iterate on.

### Sculptor updated my prompt but the output looks the same — what happened?

When Sculptor rewrites your prompt, it saves the new prompt text and shows a "Prompt updated by Sculptor" confirmation. It does **not** automatically re-run the test. The test output you see is from the previous run. Click **Run** (or **Run all**) in the test panel to execute the test with the updated prompt and see the new output.

### The web search toggle is greyed out — why?

For Clay parallel models (Argon, Neon, Helium, and similar), web search is always on and cannot be toggled off — it's a required part of how these models work. The greyed-out toggle is expected; web search is active. If you want to turn web search off, switch to a non-parallel model in the model selector.

### Can I connect my own self-hosted MCP server to give Claygent access to my first-party data?

Yes. Custom MCP server connections accept any MCP-compatible endpoint — including servers you host yourself. To connect your own self-hosted MCP server, open your Claygent's **Configuration** panel, scroll to the **Tools** section, click **Add custom MCP server**, and enter your server's URL and API key (if required). Claygent can then call your server as a tool to read from your organization's proprietary systems and data.

This feature is available on Enterprise plans; self-serve customers can contact support to request beta access.

### Can I connect a custom MCP server to a standalone Claygent (created outside a table)?

Yes. Custom MCP servers work in both standalone Claygents (built in Claygent builder) and in table-embedded AI columns. In Claygent builder, open your agent's **Configuration** panel, scroll to the **Tools** section, and click **Add custom MCP server**. You'll be prompted to name the connection, provide the server URL, and optionally add an API key for authenticated endpoints.

This feature is available on Enterprise plans; self-serve customers can contact support to request beta access.

### Why doesn't my Custom MCP Server connection appear when I search for enrichment connectors in a table?

Custom MCP Server connections are not standalone enrichment providers — they will not appear in the connector or integration search when adding a new enrichment column to a table. Custom MCP servers are available only as tools inside a **Use AI** (Claygent) column.

To call your Custom MCP Server from a table:

1.  Add a **Use AI** column.
2.  Select a tool-capable model (Claude Sonnet/Opus 4 series or GPT-5 series) in the **Configure** panel and connect your Anthropic, OpenAI, or Gemini API key via the **Account** dropdown.
3.  Open **Configuration → Tools** and select your Custom MCP Server connection.
4.  Write a prompt instructing the Claygent to use the MCP tool — for example, _"Use the [server name] tool to look up account data for \{Company Name\}."_
5.  Save and run.

The API key you entered for the Custom MCP Server connection is only the credential Clay uses to authenticate to your server. You also need a supported third-party model account connected in the **Account** dropdown for the Claygent itself.

### Why is my custom MCP server rejecting authentication?

If your server reports an invalid token or missing authorization header, open **Settings** → **Connections** and edit the **Custom MCP Server** connection. In **MCP API key**, enter the server's current API key or access token, save, and rerun your test. A saved key is sent in the `Authorization: Bearer` header. If the key field is empty, Clay sends no bearer token.

The **Custom MCP Server** connection supports a bearer token or an unauthenticated endpoint. Connect an endpoint that accepts one of those methods. OAuth sign-in and custom authentication headers are unavailable for this connection type. If the provider offers a REST API, you can configure that separately with [HTTP API](http-api-integration-overview.md).

### Why does my Claygent show "Tools are not available for the selected model"?

This message appears when you have a Clay parallel model (Neon, Argon, Helium, or similar) selected. These models don't support tool calling — including custom MCP servers, the "Find contacts and jobs" tool, and other tool-based features.

If a run shows **Model does not support MCP connections**, the saved agent has MCP connections configured and the model used for the run can't use them. Open **Configuration** and choose a model that supports the connected tools. If the agent no longer needs those MCP tools, remove them from its configuration, save, and run again.

To use tools with your Claygent:

1.  Open the **Configuration** panel and click the model picker.
2.  Select a Claude Sonnet/Opus 4 series or GPT-5 series model.
3.  Click the **Account** dropdown and connect your own Anthropic, OpenAI, or Gemini API key.

Once you're on a supported model with a private API key, the tools in the **Tools** section will become active.

### My Claygent column appears to be spinning or stalled without producing results

If Claygent rows show a loading indicator for longer than expected — or appear stuck without completing or showing a visible error — check these causes in order:

**Normal processing delay on larger tables.** Claygent rows are dispatched in concurrent batches. For tables with many rows, results appear progressively as each batch completes; the loading indicator means Clay is actively processing, not that something has gone wrong. Check the column's progress bar to confirm rows are advancing. For more detail on queued and throttled states, see [Run progress](run-progress.md).

**Exhausted OpenAI API credits (when using your own key).** If you are using your own OpenAI API key, check your API credit balance at **platform.openai.com → Settings → Billing**. When OpenAI API credits run out, rows can stall without displaying a clear error message in Clay. Adding credits to your OpenAI account and re-running the affected rows resolves this. For token-per-minute (TPM) rate limit issues with your key, see [My Claygent isn't working with my connected OpenAI API key](#my-claygent-isnt-working-with-my-connected-openai-api-key) below.

**Active platform incident.** If rows are spinning across multiple tables or workbooks at the same time, check [status.clay.com](https://status.clay.com/) for any active Clay platform incidents.

### My Claygent isn't working with my connected OpenAI API key

Your connected OpenAI API key will always appear as a selectable option in the Claygent model picker. However, Claygent requires a high token-per-minute (TPM) rate to handle web browsing and multi-step research — in practice, **OpenAI Usage Tier 2 or higher**. On Tier 1, the key's TPM limit is too low and Claygent runs will fail with rate-limit errors.

To check your current tier: go to **platform.openai.com → Settings → Limits**.

Until your key is on Tier 2 or higher, use **Clay's managed account** (the default selection in the model picker) — Claygent runs as normal and deducts Data Credits instead of charging your API key.

### My Claygent fails with "The API key is invalid" even though I'm using Clay's Claude Sonnet model — what's wrong?

If a Claygent column (or a function or template built on a Claygent) fails with **"The API key is invalid. Please check your API key and try again."** while you're using a Clay-managed Claude model such as Claude Sonnet, check which account the column is connected to. The account must come from the same provider as the selected model. A Claude model only runs on an Anthropic account. If the column is connected to **Clay-managed OpenAI account** instead, Anthropic rejects the request and every row fails with this error. This is a configuration mismatch, not an outage.

The Claygent account dropdown is labeled for the provider of the model you selected. For a Claude model it reads **Select Anthropic account**. Check the account shown in that dropdown, not just the label.

To fix the account mismatch on a Claygent column:

1.  Open the column settings (click the column name → **Edit column**).
2.  In the **API key** section, open the **Select Anthropic account** dropdown.
3.  Select **Clay-managed Anthropic account**, or an Anthropic account with your own API key. To connect your own key, click **+ Add account**.
4.  Click **Save** and re-run the failed rows.

The same rule applies to other providers. GPT models need an OpenAI account (for example, **Clay-managed OpenAI account**), and Gemini models need a Google Gemini account. To review or add accounts, click **Manage accounts** next to the dropdown.

### How do I turn off AI input mapping suggestions on my Claygent column?

There's no setting to turn off AI input mapping suggestions on a Claygent column. When you add a new Claygent column to a table, the **Map agent inputs** section ("Connect table columns to the agent's inputs") automatically uses AI to suggest which table column feeds each of the agent's inputs. You can also request new suggestions at any time by clicking **Suggest input mappings with AI**.

Automatic input mapping suggestions run only once, when you first create the Claygent column. Reopening the settings of an existing Claygent column doesn't re-run them, so the mappings you saved are kept.

To change an input mapping the AI suggested:

1.  In the **Map agent inputs** section, click the **x** on the column chip in the input you want to change.
2.  Type `/` in that input and select the table column you want to use.
3.  Save the column.

**Note:** Clicking **Suggest input mappings with AI** replaces your current input mappings — including manual changes you haven't saved — with new AI suggestions. Only click it when you want Clay to re-suggest your inputs.

### Why does my column show “Map the required Claygent input”?

If the column header shows **`Map the required Claygent input "[input name]" in the column configuration.`**, open **Edit column** and find the named input under **Map agent inputs**. Choose the table column that should supply it, then save and rerun the affected cells. This can happen when a saved Claygent gains a required input after it was added to the table. If the input is already mapped and only some rows are affected, check for [blank row inputs](#why-is-my-claygent-column-showing-some-inputs-missing).

If the header shows **“The linked Claygent is unavailable in this workspace. Select another agent in the column configuration.”**, open **Edit column**, select an agent available in the current workspace, and check its input mappings before saving.

### How do I mark a Claygent input as optional?

Each input in the Claygent builder shows **(required)** or **(optional)** next to its name. To change whether an input is required:

1.  Open your Claygent in Claygent builder.
2.  In the **Inputs** section, click the pencil icon next to the input you want to edit.
3.  Toggle **Required input** off to make it optional — the Claygent still runs when that input is empty, and the blank value is omitted from the prompt for that row.
4.  Click **Save**.

Toggle **Required input** back on if you want the Claygent to skip rows where that input is blank. New inputs you add via **Add input** default to optional.

**Note:** The **Inputs** section with the **Required input** toggle is available in workspaces where Claygent builder is enabled. If you don't see it, contact support to request access.

### Why is my Claygent column showing "Some inputs missing"?

When a Claygent cell shows **"Some inputs missing"**, one or more inputs in the **#INPUTS#** section of your column are marked as required but the referenced column is blank for that row. The cell will not run for affected rows.

There are two ways to resolve this:

-   **Fill in the missing data.** Ensure the referenced column has a value for every row you want to run.
-   **Make the input optional.** Click the column name → **Edit column**, scroll to the **#INPUTS#** section, and toggle off the **Required to run** switch next to each input that doesn't always have data. When an input is optional, the cell will still run for rows where that field is blank — the empty value is simply omitted from the prompt for that row.

### How do I get individual Claygent result fields into their own table columns?

After your Claygent column has run, you can extract any field from its results into a dedicated table column directly from the cell details panel:

1.  Click any cell in the Claygent column that has results to open the **cell details** panel on the right.
2.  Each field the agent returned — such as Email, URL, Phone, City, or any field from your output schema — appears listed with its value for that row.
3.  Next to the field you want, click **Add [field name] as new column** → **Create column**. Clay creates a new table column populated with that field's value across all rows.
4.  To route the field's values into a column you've already created, click **Map to an existing column** and select it from the list.

Repeat for each field you want to extract into its own column.

**Tip:** If you know which fields you need before running, define them as named output fields in the column settings (click the column name → **Edit column** → **Outputs** section). Named fields appear in the cell details panel and can also be referenced by downstream formula columns using the `/` property picker.

### How do I chain Claygents when the first one sometimes returns empty values for certain output fields?

When chaining Claygent A → Claygent B, whether B runs for a given row is controlled by B's input variable settings — not by how A's output schema defines its fields.

**Two distinct "required" settings to know:**

-   **Required in A's output schema** — tells the AI model which fields to try to return. If a field is listed as required in the schema but the model finds no data, A still completes and that field comes back empty. This setting does not affect whether B runs.
-   **Required to run in B's Variable Config** — the **Required to run** toggle on each input variable in B's **#INPUTS#** section. When enabled (the default), a blank value for that input causes B to show **"Some inputs missing"** and skip that row.

**Recommended pattern for chaining:** If you want B to run whenever A ran — even when some of A's specific output fields are empty — use a run condition on B instead:

1.  Open B's column settings → **Run Settings** → **Add run condition** (or **Only run if**).
2.  Set the condition to: `/[Claygent A column] has a value`

This gates B on whether A returned any result for that row, regardless of which sub-fields were populated. You can also combine conditions with OR logic — for example, `/scale_signals has a value OR /other_field has a value` — for more flexibility.

**To gate strictly on a specific field:** Leave that input variable's **Required to run** toggle on in B. B will only run for rows where that specific field from A has a value.

### Every row in my Claygent column is failing with "Error. Please retry or contact Clay support." — what should I check?

A generic **"Error. Please retry or contact Clay support."** error on every row — especially when the column was running correctly before — is almost always caused by an invalid output JSON Schema.

Clay's column editor checks the output JSON Schema when you save the column or run a test preview. If the schema isn't valid JSON (for example, a trailing comma or a stray `}`) or breaks JSON Schema syntax rules, Clay won't save the column or run the preview and shows an error toast such as `Your output JSON schema isn't valid JSON.` An output schema that only becomes valid JSON after `{{column}}` references are filled in is also blocked at save and preview. Some schema problems still pass this check — most commonly an array field missing its `items` property. Those schemas save normally, and the error only appears when the column actually runs, because the AI provider rejects the schema at that point.

Open the column settings (**click the column name → Edit column**) and go to the **Define column outputs** section to inspect the schema.

**The fastest fix is to click Generate from prompt** in the **Define column outputs** section — Clay sends your existing prompt to AI and rebuilds the schema from scratch. This is more reliable than editing the JSON by hand, and is especially helpful if you've already tried a manual fix and the error persists.

The most common underlying cause is an array field missing its `items` property. Any field with `"type": "array"` must include an `"items"` object that specifies the element type. For example:

```json
"providersFound": {
  "type": "array",
  "items": { "type": "string" }
}
```

For the full list of schema issues that can produce this error — including trailing commas, `object` fields without a `properties` map, and model-specific enum restrictions — see the **Output schema** section above.

### My Claygent columns are showing an error or returning blank results — what does that mean?

If your Claygent columns are failing with an error like **"This action is no longer operational as a data provider. Please use another action."** — or are running and consuming credits but returning blank, empty cells — it means those columns are using an older version of the Claygent action that is no longer supported. The column settings panel may still appear editable, but the column cannot produce results.

You need to recreate each affected column using the current Claygent action. Here's how:

1.  Open the old Claygent column and copy your prompt and any JSON output schema.
2.  Click **Add column** in your table and select **Claygent** from the AI section.
3.  Paste your prompt into the new column.
4.  If you had a JSON output schema, paste it into the **JSON Schema** field under outputs. **Tip:** Keep the same output field names as the original column to minimize changes needed in any downstream formula columns that reference those fields.
5.  Save and rerun the column.

Repeat for each affected column in your table. After recreating, update any downstream formula columns that reference the old column's outputs to point to the new column instead. Once everything is running correctly, delete the old Claygent column.

**Note:** This error is distinct from the model deprecation warning. If you see an orange **"Deprecated"** badge next to a model name in your column settings, that is a separate indicator — it does not stop the column from running immediately. In that case, simply open the column settings, click the **Model** dropdown, and select a currently supported model to clear the warning.

### My Claygent column shows "Failed to parse formula for 'prompt'" or "Unable to parse the output schema for the column" — what do these mean?

These are two distinct configuration errors that can appear on a Claygent column:

-   **"Failed to parse formula for 'prompt' with error: {offset:XX}"** — The prompt field contains an invalid formula. Clay stores prompt text as a formula so that `{{column}}` references work, and if the formula has a syntax error at the character position shown by `offset`, the column cannot run. Common causes: a stray backtick (`` ` ``), an unmatched brace or quote, or characters introduced when copying text from a source that encodes content as HTML — for example, pasting from a chat window or email client that converts `<`, `>`, and `&` into HTML entities (`&lt;`, `&gt;`, `&amp;`).

-   **"Unable to parse the output schema for the column"** — The JSON output schema cannot be parsed. Common causes: HTML entities in the schema (`&lt;` instead of `<`, `&amp;` instead of `&`, etc.), a trailing comma after the last property in a JSON object or array, a flat description map (`{"fieldName": "description text"}`) used instead of a proper JSON Schema (the schema must have `"type": "object"` at the root and a `"properties"` map — never use a plain `{"key": "value description"}` format), a root-level `"type": "array"` (the root schema must always be `"type": "object"`), enum values written as a pipe-separated string (`"enum": "Yes | No | Unknown"`) instead of a JSON array (`"enum": ["Yes", "No", "Unknown"]`), or other invalid JSON syntax.

**To fix the prompt formula error:** Open the column settings (**click the column name → Edit column**) and inspect the Prompt field. Remove any stray backticks, unmatched braces or quotes, or HTML entities. If you copied the prompt from a chat tool or email, paste it into a plain-text editor first to strip hidden formatting before pasting into Clay.

**To fix the output schema error:** Open the column settings, go to the **Define column outputs** section, and inspect the JSON schema. Replace any HTML entities with their plain equivalents (`&lt;` → `<`, `&gt;` → `>`, `&amp;` → `&`), and remove any trailing commas. If you used a flat description map, rewrite it as a proper JSON Schema — each field needs at least `"type": "string"` (or another JSON Schema type), and any field constrained to a fixed set of values uses `"enum"` as an array of strings. If you wrote `"enum"` as a pipe-separated string, convert it to a JSON array. Alternatively, click **Generate from prompt** to have Clay regenerate a valid schema automatically.

**If the column remains broken after these fixes:** Copy your corrected prompt and schema, then recreate the column from scratch — a column with persistent settings errors cannot always be repaired in place. See the FAQ entry above, **My Claygent columns are showing an error or returning blank results**, for step-by-step instructions on recreating a column.

### My object inputs show "Success" in the test panel instead of their actual content — is that normal?

Yes, this is expected. When a Claygent variable is connected to an object value — such as a JSON enrichment payload or a structured data column — the test panel input preview shows **"✅ Success"** rather than rendering the full object contents. This is a known display limitation; your agent receives and processes the complete object data correctly.

To inspect exactly what data was passed to your agent, deploy your Claygent to a table, run it, then click the cell to open the **cell details panel** and examine the full input and output values there.

### Why are my Claygent cells showing the wrong confidence color even though my confidence value is high?

Clay uses a built-in `confidence` field — with text values `low`, `medium`, `high`, and `very high` — to drive the red/yellow/green color indicator on each response cell. Clay automatically adds this field to your output schema, but only when your schema does not already define a field named `confidence`.

If your JSON output schema includes a field named `confidence` with numeric values (for example, a score like `0.98`), Clay's normalizer maps those numbers to the text enum through thresholds — so `0.98` is mapped to `very high`, not to whatever color your own scoring scale intends. This can produce indicator colors that don't match your expectations.

To fix this, rename your custom field in the JSON schema to something like `confidence_score`. Then rerun the column. Clay will inject its own `confidence` field, and the color indicator will use the correct text-enum values.

### Can Claygent detect tracking pixels or marketing technologies on a website?

Yes, with an important limitation. Claygent fetches page content using third-party scraping services and analyzes the HTML and text — it does not trace JavaScript execution events, intercept network requests, or follow `<script src>` links the way a browser developer tool would. When prompting Claygent to look for tracking pixels or marketing technologies, write the prompt to analyze page content (for example: *"Look at this company's website and check whether the page HTML contains tracking pixel tags such as the Facebook Pixel or Google Tag Manager"*) rather than instructions that assume DevTools-style network monitoring.

**JavaScript-rendered pixels**: Claygent has a JavaScript rendering fallback, but it only activates when a page returns essentially empty static HTML. Most marketing websites return non-empty HTML even when some content is JavaScript-loaded — meaning the JS rendering path typically does not trigger. Pixel tags that are injected dynamically by JavaScript after page load (common for Facebook Pixel, Google Tag Manager, TikTok Pixel, etc.) are likely to be missed on typical marketing sites. There is no single-step solution in Clay for detecting JS-rendered pixels.

**Alternative**: The **BuiltWith** integration (**Find Technology Stack** action) can confirm whether a particular technology is present on a site, but it does not return specific pixel IDs or tracking codes.

### Why does a column referencing my Claygent output show "Cell data size exceeds limit (8 kB)"?

Clay enforces two different cell size limits: Claygent action columns hold up to **200 kB**, while basic columns — text fields and formula columns that reference or extract from those action columns — are limited to **8 kB**. When a Claygent produces verbose output (such as detailed research logs or step-by-step notes) and that value is extracted into a standalone text column or referenced by a formula column, the result must fit within the 8 kB limit for that basic column.

Changing the column data type will not bypass this limit — the constraint is on the column type, not the data format.

**Fix: reduce output size at the source.** Edit your Claygent prompt or output schema to produce more concise results for the fields being referenced downstream. For example, if your agent records step-by-step research notes, instruct it to summarize each step in 50 characters or fewer. This keeps each output field well within the 8 kB limit.

**Alternatively**, reference the Claygent action column directly in downstream formulas — using `/` to navigate into specific properties — rather than extracting large fields into standalone text columns. Accessing a property of the action column reads from its 200 kB store; only columns that *hold* a copy of the value as text are subject to the 8 kB limit.

## Tips for success

**Importing test cases**: Instead of manually creating test data, import real rows from your tables. Click `Import from table` in the test panel to pull actual data and see how your agent performs on real-world inputs.

**Variable mapping**: When deploying a Claygent to a new table with different column names, Builder will auto-suggest mappings. Review these carefully to ensure the correct data flows through.

**Start simple**: Build your agent with a basic prompt first, test it, then layer in complexity. It's easier to debug and refine when you're working incrementally.
