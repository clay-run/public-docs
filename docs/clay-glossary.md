---
title: Clay glossary
description: "Glossary of Clay product terminology, covering core concepts, features, workflows, integrations, and billing."
last_synced: 
---

**Account Agent**: An always-on agent that runs across accounts in an Audiences segment, reasons over CRM data, call transcripts, and signals, and writes agent-managed fields that sync to the CRM or warehouse after human approval. It can also run in Workflows.

**Action**: A task Clay runs using a provider, AI model, or another tool—for example, finding an email or sending data. Distinct from an Action as a metering unit.

**Action column**: A table column that runs an action for each eligible row.

**Action tier**: The Actions capacity included in a plan. Reaching its limit stops work until the tier increases.

**Actions (metering)**: Units that measure platform orchestration, such as enriching records, running AI, or exporting records. Actions are metered separately from credits and tied to plan limits.

**Activity**: An event recorded on an Audiences record (e.g., email sent, meeting held).

**Ad sync**: Built-in sync of Audiences segments to ad platforms (LinkedIn, Meta, Google).

**Agent skills**: Workspace-wide instructions that Clay's global agent follows for recurring work.

**AI column / Use AI**: An AI column is powered by Use AI or Claygent. Use AI is the general-purpose AI column feature for tasks such as categorization, research, content creation, and image generation.

**Alpha / Beta / GA**: Release phases: Alpha is limited to internal and invited users, Beta is broader opt-in testing, and GA means general availability.

**Always-on sync**: Recurring ad-audience sync that adds/removes members automatically.

**API / Enterprise API**: Clay's API reads and writes data and triggers runs. The separate Enterprise API provides people-and-company lookups without a table or workspace.

**API key**: Credential for Clay API/CLI access.

**App account**: An authenticated account for an external integration connected to a workspace. A workspace can have multiple accounts for the same integration.

**Audiences**: Clay's data product that connects CRM, warehouse, signals, and enrichment data into a unified layer of people and companies organized into segments.

**Auto-dedupe**: Table setting that monitors a chosen column, keeps the oldest row for each duplicate value, and deletes the duplicates.

**Auto-run**: A table or column setting that automatically runs enrichments when rows are added or edited.

**Auto-save**: A setting that saves search results and future matching records into an Audiences segment.

**Auto-sync**: Automatic syncing between Clay and a CRM or data warehouse to keep fields current.

**Auto-update**: A run setting that re-runs an enrichment when its inputs change; this can increase credit use.

**Backfill**: Running a segment trigger over existing members, not just new entrants.

**Batch**: A group of runs, one per row (e.g., CSV upload or search trigger).

**Best Match**: A de-anonymization setting that queries every provider instead of stopping at the first match, potentially improving coverage at higher cost. It is distinct from enhanced matching for ad sync.

**Bulk enrichment / Bulk Enrich**: Enrichment run at scale across Audiences records, with results written permanently to those records.

**Campaign webhook events / events table**: The Sequencer table recording sequence events such as sends, bounces, replies, and status changes.

**Cell**: One value at the intersection of a table row and column.

**Classify step**: Workflow step that sorts records into fixed categories; Use AI's decision use case.

**Clay CLI**: Command-line tool for inspecting and mutating tables, workflows, and routines.

**Clay plugin / skills**: Agent plugin shipping skills plus the CLI for Claude Code, Cursor, etc.

**Claybook**: Interactive step-by-step guide for recreating a specific use case.

**Claygent**: Clay's AI agents for GTM. Claygents can research the web, orchestrate workflows, and create content; they are built and deployed in Claygent builder and can run at table scale.

**Claygent builder**: Interface for creating/versioning reusable AI agents used in tables and workflows.

**Claygent-tuned models**: Clay's own AI models, tuned for Claygent tasks and priced below frontier models.

**Clay-managed account**: An integration account Clay owns and pays for; using it consumes credits and Actions.

**Clay-managed functions**: Prebuilt functions authored by the Clay team and available in the product.

**Column template / column group template**: A saved single-column or multi-column configuration that can be reused across tables. The modern equivalent is a function.

**Conditional node**: Logic step routing runs by rules, code, or an agentic decision.

**Connections / integration**: Authenticated links between a Clay workspace and external tools, used to read or write data. An integration can have multiple authenticated accounts.

**Continuous enrichment**: A setting that automatically enriches new records entering an Audiences segment.

**CPJ / Clay search**: Companies, People, and Jobs: Clay's core entity types and the proprietary dataset organized around them. Search is the surface used to query that dataset.

**Credit**: Clay's in-product currency, consumed when running enrichments, Claygent queries, and signals. Credits are distinct from Actions, which meter platform orchestration.

**Credit budget**: An admin tool for tracking and managing workspace credit spend; workbooks and workflows can be assigned to a budget.

**Custom function**: A user-editable function, distinct from a Clay-managed function maintained by Clay.

**Data hub**: The control center for data in Audiences, including fields, enrichments, signals, and Account Agents.

**Data marketplace**: Clay's marketplace of data and AI providers, whose services can be purchased with credits.

**De-anonymization**: Resolving website visitor IP addresses to companies using providers.

**Dedupe**: A column action that removes duplicate rows by an exact, case-sensitive match. 

**Delay node**: Step that pauses a branch before the next node runs.

**Draft vs. published**: Edits change a workflow's draft. Publishing saves a numbered snapshot that live triggers run.

**Email warmup**: Reputation-building traffic on a sending account before real campaign volume.

**Enhanced matching**: An ad sync setting that enriches a people segment before matching to improve match rates on ad platforms.

**Enrich Person / Enrich Company**: Core actions returning full profile data for a person or company.

**Enrichment**: A column or workflow step that adds data from an external provider or AI to existing records, such as a work email or company research.

**Entity resolution**: Identifies the real-world person or company an Audiences record refers to, matched against a canonical profile in Clay’s data graph.

**Field / Column**: A named attribute on a record. In tables it appears as a column, which can hold data, an enrichment result, or a formula output; Audiences, filters, and integrations call it a field.

**Find Companies / Find People**: Sources that search Clay's company or people datasets using relevant criteria.

**Folder**: Fixed hierarchical location for a workflow, workbook, or table; contrast with flexible tags.

**Formula column**: A table column that calculates a value from other columns using Clay's formula syntax. In workflows, the equivalent is a code node.

**Frontier models**: Advanced third-party general-purpose AI models, such as Claude, GPT, and Gemini, that Claygent can use.

**Function**: Reusable, saved logic—including enrichment columns, formulas, and AI steps—that can be shared across tables and workflows. Updates to a function propagate where it is applied.

**Global agent (Clay; formerly GTM Agent)**: Clay's chat agent. Given an outcome, it builds a play across Search, Audiences, Workflows, Sequencer, and Signals.

**Global blocklist**: A workspace-wide list of addresses, domains, or companies excluded from sequences.

**Graph view**: Visualization of a table's enrichments and their dependency relationships.

**HTTP API action**: Generic action for calling arbitrary REST endpoints from a table or workflow.

**Import record matching**: Dedupe/merge of incoming Audiences records across sources based on a shared identifier.

**Integration account**: Stored connection (API key or OAuth) between a workspace and an external service.

**Knowledge Hub**: Clay's editable record of a customer's business, including its ideal customer profile, buyer personas, and interest signals. Clay proposes updates for users to accept or dismiss; the global agent uses it for context.

**List mode / Each item**: Step option that repeats a step once per item in an upstream list.

**Lookup column**: A column that reads matching rows from another table, including a table in another workbook.

**Match rate**: Share of records a provider or ad platform successfully matched.

**MCP**: Model Context Protocol server exposing Clay routines to external agents.

**Metaprompter**: Internal system that turns a plain-language intent into an enrichment config.

**Navigator**: A Claygent capability that interacts with web pages—for example, applying filters, filling forms, and clicking through—to retrieve structured data.

**Passthrough table**: Enterprise table feature that [auto-deletes processed rows](auto-delete.md) so eligible sources can keep adding records over time. The table’s row capacity still applies.

**Plan**: A subscription tier, such as Free, Flex, Launch, Growth, or Enterprise. Earlier plans are legacy.

**Preset**: A saved enrichment configuration applied when building a column.

**Preview run**: Dry run showing exact step outputs (e.g., Slack message text) before executing.

**Provider**: A third-party data source behind an action (e.g., Hunter, Clearbit, Datagma).

**Recipe (deprecated feature)**: Saved, reusable workspace-level template/snippet applied to tables.

**Reuse (saved enrichment data)**: Setting to reuse prior enrichment results rather than re-calling providers.

**Roles (Admin / Editor / Viewer / Sales rep)**: Workspace permissions: Admin manages the workspace, Editor creates and edits resources, Viewer has read-only access by default, and Sales rep works through an AI tool connected with Clay MCP.

**Rollover**: Unused credits carrying into a later billing cycle, subject to plan-specific limits.

**Routine**: A callable endpoint exposed through the API or CLI for a function or workflow.

**Row / Record**: A row is an entry in the table grid; the record is the underlying entity it represents, such as a person or company.

**Run**: A pass of a table, signal, or workflow. A run sends rows through configured enrichment columns or nodes, and can consume credits and Actions.

**Run condition**: A formula that determines whether an action column or node runs for a particular row.

**Sandbox mode**: A test environment for making table changes without affecting production; Sculptor enters it automatically.

**Scheduled sources / scheduled columns**: Sources that refresh imports automatically and columns that re-run enrichments on a schedule.

**Sculptor**: Clay's AI copilot for editing tables through natural language; it is also built into Sequencer.

**Search**: The surface for querying Clay's native companies, people, and jobs dataset. Searches can be saved or auto-saved into segments.

**Segment**: A group of people or companies defined by shared criteria in Audiences.

**Send table data**: An action that sends rows from one table to another.

**Sequence / campaign**: An outreach in Sequencer comprising a recipient list, email steps, a schedule, and unsubscribe rules.

**Sequencer**: Clay's native email campaign engine (Smartlead-backed) for outbound sequences. It is focused on automated sending, not dialer or rep-task management.

**Signal**: An automated monitor for real-world events or changes, such as job changes, new hires, or website visits, that surfaces matching records and can trigger downstream work.

**Source**: A way to bring rows into a table, such as a search, CSV, webhook, CRM sync, signal, or another table.

**Spintax**: Syntax for variables that hold alternative phrasing of the same text. Used in Sequencer so emails don't read identically.

**Step / Node**: One part of a workflow, such as a data source, enrichment, AI agent, condition, or code step. Roughly equivalent to an action column in a table.

**Table**: A spreadsheet-like grid where rows represent records, such as people or companies, and columns store data or run actions.

**Table alerts**: Notifications sent when a table condition is met, such as new rows, failed runs, or a value change.

**Table version**: Snapshot of a table's structure/config; restoring doesn't recover cell data.

**Tag**: Free-form label applied to any resource for cross-cutting organization.

**Template**: A prebuilt starting point, such as a table, workbook, column group, or sequence, that can be copied and adapted.

**Topic intent**: Signal type tracking companies researching topics (Bombora, Intentsify, Delivr).

**Trigger**: The event or input that starts a workflow run, such as a record entering a segment, a webhook, a schedule, a CSV, a table, or a manual start.

**Use case**: A task or application for Clay, such as researching accounts, categorizing records, or generating content.

**User group**: An Enterprise feature: a named group of members granted shared access to workbooks and connections.

**User-managed account / BYOK**: An integration account using the customer's own provider credentials, billed by the provider. “Bring your own key”.

**View**: A saved filter/sort/column configuration over a table; multiple views per table.

**Waterfall**: An enrichment that tries data providers in sequence and stops when it finds a valid result, helping improve coverage without calling every provider for every record.

**Web Intent**: A Signal that tracks which companies visit your website, including pages viewed and time spent; website tracking uses a JavaScript snippet.

**Webhook source**: A URL that receives incoming HTTP requests and adds their data as records in a table or workflow.

**Work email waterfall**: Specialized waterfall that tries multiple email-finding providers in sequence.

**Workbook**: A container for related tables, much like a spreadsheet file containing multiple sheets. Use it to organize work by project, campaign, or use case.

**Workflow**: A visual automation built by connecting steps on a graph. A trigger starts a run, and each record or event follows a path through the steps.

**Workflow function**: A workflow that can be called as a step in another workflow.

**Workspace**: Your team's environment in Clay, where you organize work and manage settings and billing.

**Write-back**: Mapped fields synced from Audiences back to Salesforce.