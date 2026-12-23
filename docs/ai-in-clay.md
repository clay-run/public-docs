---
title: AI in Clay
description: A comprehensive guide to how Clay uses AI across its features.
last_synced: 2026-12-09T19:10:41.732Z
---

# AI in Clay

A comprehensive guide to how Clay uses AI across its features.

A comprehensive guide to how Clay uses AI across its features, with a focus on data privacy, security, and responsible AI practices.

Clay has contractual agreements with all AI providers (OpenAI, Anthropic, Google, and others) that strictly prohibit using customer data to train their models.

## Core AI principles

Clay is committed to transparent and responsible AI use. Here's what you need to know:

-   **Model training**: Unless you provide prior express approval, Clay does not use your customer data to train or fine-tune any AI models, except when solely for your benefit and use within your own Clay workspace, for example to build your Knowledge Hub.
-   **Enterprise-grade security**: Industry-standard encryption for data at rest and in transit, with SOC 2 Type II and ISO 27001 compliance.
-   **You control your data**: As a data processor, Clay only uses your data to provide services to you.
-   **Transparent partnerships**: Full list of AI subprocessors available at [trust.clay.com](http://trust.clay.com).

## AI features in Clay

### Email sequencer

**What it does**: Email Sequencer is Clay's built-in email outreach tool that lets you run email campaigns directly from your tables, using AI to create personalized messaging at scale.

[View Email Sequencer documentation →](https://university.clay.com/docs/email-sequencer)

**How AI is used**:

-   AI generates email copy based on your business context and prospect information.
-   AI snippets within messages automatically create personalized content using lead data.
-   For segment-based sequences, Clay generates each lead's message copy at [enrollment](launch-and-manage-a-campaign.md#what-happens-to-an-enrolled-lead).

**Data privacy**:

-   Your campaign data and prospect information are processed only to generate your email content.
-   You can optionally use your own API keys with supported providers.

### Message drafting

**What it does**: AI-powered message drafting within Clay tables helps you create personalized outreach messages for individual prospects.

[View Email sequencer documentation →](https://university.clay.com/docs/email-sequencer)

**How AI is used**:

-   AI reads context from your table columns (company info, prospect details, etc.).
-   Generates tailored messages based on your prompts and business context.
-   Uses your "My Business Context" settings to maintain brand voice.

**Data privacy**:

-   Only the specific table data you select is sent to AI models.
-   Access is controlled by Clay's role-based permissions.

### Use AI

**What it does**: A powerful table action that gives you access to AI for web research, content generation, classification, and image generation.

[View Use AI documentation →](https://university.clay.com/docs/use-ai-integration-overview)

**How AI is used**:

-   **Web research**: AI searches and synthesizes information from the web.
-   **Content generation**: Transforms unstructured text (like call transcripts) into structured data.
-   **Classification**: Sorts each row into one of the categories you define, like a yes/no ICP fit check. In Use AI, this option is labeled **Classify**. Classify is currently in alpha: it's free for a limited time during alpha and has run limits.
-   **Image generation**: Creates images based on text prompts.

**Model options**:

-   Access to models from OpenAI, Anthropic, Google, and other leading AI providers.
-   Option to bring your own API keys for supported providers.
-   MCP (Model Context Protocol) server support when using your own keys.
-   Different models offer different capabilities (document upload, specialized research, etc.).

**Data privacy**:

-   Data from your table rows is only sent to AI when you explicitly run the action.
-   You control which columns are included as context.

### Claygents

**What it does**: Build repeatable AI agents for web research and prospecting that can navigate websites, extract information, and make decisions.

[View Claygent builder documentation →](https://university.clay.com/docs/claygent-builder)

**How AI is used**:

-   AI agents follow your instructions to research prospects, companies, or topics.
-   Navigate web pages and extract specific information.
-   Make intelligent decisions about which sources to consult.

**Data privacy**:

-   Claygents process data row-by-row as they run.
-   Research results are stored in your table, under your control.

### Sculptor

**What it does**: A chat interface in your Clay tables and in Claygent Builder that helps with table building, debugging, and analysis.

[View Sculptor documentation →](https://university.clay.com/docs/sculptor)

**How AI is used**:

-   In Claygent Builder, Sculptor reads your workspace AI context settings — company description, ideal customer profile, and buyer personas — to tailor its suggestions. These settings are moving to Knowledge Hub, which is currently in early access.
-   Accesses information in your current table to provide relevant help.
-   Suggests formulas, identifies issues, and helps analyze data.

**Data privacy**:

-   Uses table metadata and visible data to provide context-aware assistance.
-   Data is processed transiently to provide real-time assistance.

### Formula generator

**What it does**: AI-powered tool that helps you create Clay formulas using natural language.

**How AI is used**:

-   Converts your natural language description into working formulas.
-   Understands Clay's formula syntax and functions.
-   Suggests appropriate formulas based on your use case.

**Data privacy**:

-   Only your formula description and relevant table schema are sent to AI.
-   Actual row data is not transmitted.

### API generator

**What it does**: Helps you build HTTP API requests using AI, making it easier to connect to external services.

[View HTTP API documentation →](https://university.clay.com/docs/http-api-integration-overview)

**How AI is used**:

-   Generates API request configurations based on your description.
-   Understands common API patterns and authentication methods.
-   Suggests appropriate parameters and headers.

**Data privacy**:

-   Only your API description is sent to AI models.
-   API keys and credentials are never sent to AI providers.

### Debug with AI

**What it does**: When errors occur in Clay, AI helps diagnose and suggest fixes using error logs and Clay documentation.

**How AI is used**:

-   Analyzes error messages and logs.
-   References Clay's documentation to suggest solutions.
-   Provides step-by-step troubleshooting guidance.

**Data privacy**:

-   Only error logs and relevant system information are sent to AI.
-   Personal data in your tables is not included in debug requests.

### Find companies with natural language

**What it does**: An import feature that lets you describe your ideal customer profile (ICP) and searches Clay's database of 50M+ companies.

**How AI is used**:

-   Interprets your natural language ICP description.
-   Converts your criteria into database queries.
-   Ranks and filters companies based on fit.

**Data privacy**:

-   Only your ICP description is processed by AI.
-   Search results come from Clay's company database, not your data.
-   Your search criteria are not shared with other customers.

## Data Security and Compliance

### Encryption

-   **At rest**: All customer data is encrypted using industry-standard encryption.
-   **In transit**: TLS 1.2/1.3 encryption for all data transmission.
-   **Access controls**: Role-based permissions control who can access your data.

### Compliance Certifications

-   **SOC 2 Type II**: Active certification for security and privacy controls.
-   **ISO 27001**: Compliance with international information security standards.
-   **GDPR**: Full compliance with European data protection regulations.
-   **CCPA**: Compliance with California Consumer Privacy Act.

### Third-Party AI Providers

Clay partners with leading AI providers, all of whom have contractual obligations to:

-   **Never train models on customer data.**
-   **Maintain security certifications** (SOC 2, ISO 27001).
-   **Comply with data protection regulations.**

Our current AI subprocessors include:

-   [OpenAI](https://trust.openai.com/)
-   [Anthropic](https://trust.anthropic.com/)
-   [Google](https://support.google.com/gemini/answer/13594961?hl=en) (Gemini models).
-   Other leading AI providers.

Full subprocessor list: [trust.clay.com](http://trust.clay.com)

### Data Processing

-   **Data location**: Customer data is primarily processed in the United States (AWS US-East).
-   **Data controller vs. processor**: Clay acts as a data processor; you remain the data controller.
-   **Data deletion**: You can delete your data at any time; workspace deletion removes all data after 30 days.
-   **Data access**: Only you and authorized users in your workspace can access your data.

### Data Processing Agreements (DPAs)

Clay provides a Data Processing Agreement (DPA) to support compliance with data protection regulations such as GDPR. Eligibility for a signed DPA depends on your plan:

-   **Any paid plan:** Eligible for a standard DPA provided as-is, without customization or redlines. See https://www.clay.com/legal/dpa .
-   **Enterprise plan:** Contact your account manager or Clay support to request one.
-   **Free plan:** Not eligible for a signed DPA.

Clay's standard DPA is fully binding for all customers regardless of plan, ensuring consistent data protection commitments across all tiers. To view Clay's standard DPA and Standard Contractual Clauses (SCCs), visit the [Clay Trust Center](https://trust.clay.com).

### Vulnerability Reporting

To report a security vulnerability, email [security@clay.com](mailto:security@clay.com). Clay's security team will investigate every report and take any necessary corrective action.

## Your Rights and Controls

### What you control:

-   **Which AI features you use**: All AI features are opt-in through your actions.
-   **What data AI sees**: You choose which table columns to include in AI requests. When configuring AI enrichments (Use AI, Claygent, etc.), you select which specific columns to send as context — the AI does not automatically access all columns in your table, and data is only processed when you explicitly run an AI action on specific rows. This means you can exclude PII columns from AI requests while still using Clay's AI features on non-PII data.
-   **API keys**: Option to bring your own API keys for supported providers (OpenAI, Anthropic, Google Gemini). Enterprise workspaces can also connect their own Amazon Bedrock account to run Use AI and Claygent on Bedrock models, using short-lived AWS credentials instead of access keys — see [Connect Clay to Amazon Bedrock](connect-clay-to-amazon-bedrock.md).
-   **Data deletion**: Delete individual records, tables, or entire workspaces at any time. To request deletion of your personal data under privacy regulations such as CCPA, contact the Clay support team via the in-app chat — select **Talk to a person** and a team member will process your request and delete all data Clay holds for you.
-   **Access permissions**: Control who in your organization can use AI features.

### What Clay guarantees:

-   Clay does not use your customer data to train or fine-tune any AI models, except when solely for your benefit and use within your own Clay workspace, for example to build your Knowledge Hub (currently in early access for a limited set of workspaces).
-   Your customer data is never used for, or shared with, any other customer.
-   All AI subprocessors have contractual prohibitions against unauthorized use.
-   Industry-standard security and encryption protect your data.

## Available AI Models

Clay provides access to a wide range of AI models from multiple providers. Below is a complete list of available models:

| Provider | Models |
| :------- | :----- |
| Clay | Helium, Neon, Argon, Clay Navigator |
| OpenAI | GPT 6.2 Sol, GPT 6.1 Terra, GPT 6.1 Sol, GPT 6 Sol, GPT 6 Luna, GPT 5.6 Terra, GPT 5.6 Luna, GPT 5.5, GPT 5.4, GPT 5.4 Mini |
| Anthropic | Claude Opus 5.5, Claude Opus 5, Claude 4.8 Opus, Claude Sonnet 5.5, Claude Sonnet 5, Claude 4.6 Sonnet, Claude Haiku 5.5, Claude 4.5 Haiku |
| Gemini | Gemini Helium, 3.1 Pro, 3.8 Flash, 3.7 Flash, 3.5 Flash Lite, 2.5 Pro, Gemini 3.1 Flash Image, Gemini 3.1 Flash-Lite Image |
| Kimi | Kimi K2.6, Kimi K3 |
| Z.ai | GLM 5.3 Flash, GLM 5.3 |
| BlackForestLabs | Flux 1 Schnell, Flux 1 Dev |
| Playground | Playground V2, Playground V2.5 |
| Segmind | SSD 1B |
| Stability | Stable Diffusion XL 1024 |

### Model deprecation policy

Clay periodically retires older models from the same class to keep the model selection dropdown manageable — as newer versions are released, their predecessors are deprecated. When a model is deprecated:

-   **It stays visible in the model picker but can't be selected.** In the AI column model dropdown, the full model browser (**See all models**), and the agent playground model selector, deprecated models are listed after supported models, greyed out, and marked with an orange **Deprecated** badge. Hovering the badge shows "This model is being retired. Choose another model." Deprecated models cannot be selected for new columns or configurations.
-   **A column already set to a deprecated model shows it greyed out.** If a column's current model is deprecated, the model picker still shows that model with the **Deprecated** badge, but it is not highlighted as selected and can't be re-selected. To move off it, pick a currently supported model.
-   **A warning icon appears next to Model when a column uses a deprecated model.** In the settings of an AI column that is set to a deprecated model, a warning icon appears next to the **Model** label. Hovering it shows "This model is deprecated. Please switch to a newer model." The warning doesn't mean the column has stopped working: the column keeps running on the deprecated model. To clear the warning, open the **Model** dropdown and select a currently supported model.
-   **Existing configurations keep running unchanged.** A deprecated model does not break your tables. Any column or configuration already using the deprecated model continues to run as-is — no action is needed to keep it running.
-   **You can't save edits to a column that uses a deprecated model.** If you open the settings of a Use AI or Claygent column that is set to a deprecated model, the save button is disabled and you'll see "Selected model is deprecated. Please choose a different model." To save your changes, select a currently supported model from the **Model** dropdown, then save.
-   **Fully retired models are migrated to a replacement.** Before Clay fully removes a deprecated model, Clay migrates existing Use AI columns and Claygents that still use it to a replacement model that Clay selects for that retired model. If you'd rather choose the replacement yourself, switch the column to a currently supported model before the model is removed.
-   **A Claygent or Use AI configuration that still references a removed model asks you to choose another model.** If a saved model is no longer in Clay's model catalog, the Claygent builder's model selector shows `Unavailable model (<model>)`, and Claygent builder test runs and Use AI preview rows show "This model is no longer available. Choose a different model and try again." In the Claygent template picker, a template that uses a removed model shows "This model is no longer available." with "Choose another template.", and **Apply template** is disabled. To fix it, select a currently supported model, or pick a different template.
-   **Migration applies whether you use Clay credits or your own API key.** Migration is based on the model selected in the column, so Use AI columns and Claygents that run on your own provider API key (for example, a Gemini API key) are migrated to the replacement model the same way as columns that use Clay-managed credits.
-   **Proactive notification applies only to pricing changes.** Clay notifies customers when a model change affects credit pricing. For other deprecations, no advance notification is sent.

## Questions?

For more information about Clay's security and privacy practices:

-   **Trust Center**: [trust.clay.com](http://trust.clay.com)
-   **Privacy Policy**: [privacy.clay.com](http://privacy.clay.com)
-   **Security inquiries**: [security@clay.com](mailto:security@clay.com)
-   **Compliance documentation**: Available upon request through your account team.

Clay is committed to transparent and responsible AI use. If you have specific questions about how AI works with your data, please reach out to our support team.
