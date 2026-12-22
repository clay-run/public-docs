---
title: AI column behaves strangely when generating content (wrong Use case)
description: Check the Use case when a Use AI column returns unexpected writing, and test content generation on a small set of cells.
---

# AI column behaves strangely when generating content (wrong Use case)

If a **Use AI** column returns unexpected text for a writing task, check the **Use case** in the **Configure** tab. For drafting a personalized email from data you already have, choose **Create or modify content**.

## The short version

Use **Create or modify content** when your prompt and existing inputs have enough information to write the output. Use **Web research (Claygent)** when the task calls for web research.

## Why this happens

Web research gives Claygent access to web tools. For a writing task, start with the data you want the model to use and state the output format in your prompt. If the output is still unexpected, check [which row values your prompt references](use-ai-integration-overview.md#ai-column-running-but-producing-unexpected-output).

## How to resolve it

1.  Open the AI column and go to the **Configure** tab.
2.  At the top, open the **Use case** dropdown.
3.  Select **Create or modify content**.
4.  Save the column. Select a few affected cells in that column, right-click, and choose **Run [N] cells** to test the change, including on cells that already have output.

Review the sample output before updating more cells. Rerunning existing results can use credits.

## Choosing the right Use case

See [Use AI configuration](use-ai-integration-overview.md#using-the-configure-tab-advanced) for the use cases and how to provide scraped page text to a content column.

## Related

-   [Use AI](use-ai-integration-overview.md) — full overview of use cases, models, prompts, and outputs.
