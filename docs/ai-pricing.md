---
title: How AI is priced
description: This guide explains how each works, which models they apply to, and
  how credits are calculated.
last_synced: 2026-11-24T02:59:16.533Z
---

# How AI is priced

This guide explains how each works, which models they apply to, and how credits are calculated.

_Clay uses two pricing structures for AI models—fixed and variable—so you pay based on actual usage. This guide explains how each works, which models they apply to, and how credits are calculated._

## **Two pricing structures**

**Fixed AI pricing** charges a flat number of data credits per task. It applies to 80% of models in Clay, including all of Clay's own models (Neon, Helium, Argon). The cost is exact and known before you run.

**Variable AI pricing** charges data credits based on the actual cost of each run, with **0% markup**. It applies to 20% of models—the most advanced reasoning models available in Clay, typically used for sophisticated web-research tasks with multi-step reasoning—where the underlying compute cost can vary significantly from one prompt to the next. You'll see the exact cost per row in your Clay table once the run is completed. Rather than setting a flat rate high enough to cover the most expensive use cases—which would overcharge most users—variable pricing ensures each task is priced according to what it actually costs to run. This blended model of fixed and variable pricing results in customers paying less overall for AI in Clay.

You can always see which pricing structure applies when selecting a model in the product.**‍**

### **How Auto is priced**

Where `Auto` is available for web research, Clay chooses a model for each row before starting the task. The Data Credit cost uses that model's rates, so rows in the same column can cost different amounts. Clay withholds an estimate and reconciles it against the final charge using [variable pricing](#how-variable-pricing-works). See [Use AI](./use-ai-integration-overview.md#using-auto-for-web-research) for setup.

### **How Classify is priced**

Classify, the Use AI `Use case` and Workflows node that sorts each record into one of the categories you define, is free for a limited time during alpha. Unlike other AI prompts, a Classify run doesn't use data credits or count as an action. Usage limits still apply.

Classify is currently in alpha and may not be enabled in every workspace yet. There's no model to pick for Classify, so it isn't in the pricing reference table below. For more on setting up Use AI and Workflows, see [Use AI](https://university.clay.com/docs/use-ai-integration-overview) and [Workflows](https://university.clay.com/docs/workflows).

## **Select model pricing reference**

The table below lists the data credit cost per task for select AI models available in Clay, organized by provider and use case (Content Generation or Web Research).

| Provider | Model | Content Generation | Web Research |
| --- | --- | --- | --- |
| Clay | Helium | — | 1 |
| Clay | Neon | — | 2 |
| OpenAI | GPT 5.4 Mini | 1 | 2.5 |
| Clay | Argon | — | 3 |
| Anthropic | Claude 4.5 Haiku | 1 | variable |
| Anthropic | Claude 4.6 Sonnet | 1 | variable |
| Anthropic | Claude Sonnet 5 | 0.7 | variable |

_Costs are in data credits._

## **How variable pricing works**

**_Data credit formula:_** _Credit Charge = Actual LLM Cost ($) ÷ Workspace Cost Per Credit ($)_

The actual LLM cost is the cost charged by the AI provider of the model you've selected. Clay applies 0% markup on variable AI pricing for the most sophisticated reasoning models. Your cost per credit (CPC) is determined by your subscription plan.

**What happens during a run**

1.  **Withhold.** Clay withholds an estimated number of data credits upfront—based on the 75th percentile of past runs for that model—multiplied by the number of rows.
2.  **Execute.** The model processes your task.
3.  **Calculate.** Clay calculates the actual LLM cost for each row.
4.  **Reconcile.** The withheld amount is compared to the actual cost. Any surplus is returned to your balance; any additional cost is deducted. You only pay for what was used.

Every AI prompt counts as **one action**. The variable component affects only the data credit cost of that action.

**Balance protection**

If your data credit balance reaches zero during a run, processing stops. You will never be charged beyond your available balance. Rows that haven't started will not run, and results from completed rows are retained.

## **Fixed vs. variable: a comparison**

The example below details a fixed vs variable AI model being run on 100 rows in Clay. The fixed rate model is priced at 1 credit per row. The variable rate model withholds 1 credit per row as an estimate, but after running the realized cost is only 0.8 credits.

|  | Fixed Pricing | Variable Pricing |
| --- | --- | --- |
| Starting balance | 100 credits | 100 credits |
| Start of run | Charges 100 credits | Withholds 100 credits |
| End of run | — | Returns 20 credits |
| Ending balance | 0 credits | 20 credits |

In this scenario, the variable model's withholding mechanism protects both the customer and Clay from unexpected cost overruns—while returning unused credits at the end.

## **Using your own API keys**

For models from OpenAI, Anthropic, Google, and other third-party providers, you can use your own API keys instead of Clay data credits. That said, many customers prefer Clay's built-in AI for two reasons:

-   **Model selection.** Clay gives you access to a broader set of models than any single provider.
-   **Speed.** Actual usage data shows that AI tasks run through Clay's APIs run up to 2× faster than tasks run through customers' own API keys because Clay has negotiated significantly higher rate limits than most customers have independently.

**Note:** Clay's proprietary models—Neon, Helium, and Argon—run on Clay's own infrastructure and are only available via Clay credits. Because they don't have an external provider API, there is no personal API key option for these models.

For more on token counts and provider cost estimates, see [AI Tokens](./ai-tokens.md#why-web-research-can-use-more-input-tokens-than-your-prompt).

## **FAQs**

**How do I know if a model uses fixed or variable pricing?**

The product displays the pricing type when you select a model. Fixed-price models show a flat credit cost (e.g., `3/row`). Variable-price models display `/ model` instead of a fixed number, with a tooltip indicating that credits vary per run. In the pre-run cost estimate and during active runs, a `~` prefix on the cost (e.g., `~2/row`) indicates an approximate amount — the actual charge is calculated after each row completes and may be higher or lower.

**Will I always know what a task will cost before I run it?**

For fixed-price models, the cost shown is exact. For variable-price models, Clay withholds the estimated amount before the run and reconciles it against the final charge.

**Could a variable-priced task cost significantly more than the estimate?**

Yes. The estimate reflects the 75th percentile of past runs for that model. A row can cost more, especially if the model does more work, such as running more searches or reading more pages. The [Clay Credit Budget](./use-ai-integration-overview.md#cells-showing-this-request-exceeds-your-budget-limit-clay-credit-budget) sets a separate per-row limit.

For a Clay-managed account, test your prompt on 10 representative rows before running the full table. Open each completed cell and look for **Charged** in **Cell details** to see what that row cost. If a running row shows **Withheld**, that amount is what Clay set aside for the run.

**What happens if I run out of data credits mid-run?**

Processing stops when your balance reaches zero. You won't be charged beyond your available credits. Rows that haven't started will not run; rows that completed successfully retain their results.

**Why not just use fixed pricing for everything?**

Advanced reasoning models have high cost variability from task to task. A fixed rate would need to be high enough to cover the most expensive use cases—overcharging the majority of users on simpler work. Variable pricing ensures every task is priced according to its actual cost.

**Does Clay charge a markup on variable AI pricing?**

No. Clay charges 0% markup on variable AI pricing for reasoning models. You pay exactly what Clay pays the AI provider, making this the most fair and customer-friendly pricing possible.
