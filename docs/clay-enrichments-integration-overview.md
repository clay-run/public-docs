---
title: Clay enrichments integration overview
description: AI-powered data enrichment for improved outreach and sales automation.
last_synced: 2026-04-27T18:09:34.799Z
---

# Clay enrichments integration overview

AI-powered data enrichment for improved outreach and sales automation.

## Clay Enrichments Overview

### `Action` Find Mobile Number & Social URLs using a social URL or personal email as input.

**Plan requirement:** This action requires a paid plan (Launch or higher). It is not available on Free or Trial plans — attempting to add it shows "Your subscription does not allow this integration to be added." To enable phone and mobile number enrichment, upgrade via **Settings → Plans & billing**.

To run Clay Enrichments:

**Step 1:** Enter a social URL or email address.

**Step 2:** Configure run settings.

By default, new rows within your Clay table will automatically run this enrichment. Learn more about auto-update in [this brief guide](https://docs.clay.com/en/articles/9642165-auto-update-and-auto-dedupe-table).

To run enrichment only under specific conditions, use formulas that trigger the column when the formula is true. Learn more about AI formulas in [this Clay University lesson](https://www.clay.com/university/lesson/ai-formulas-conditional-runs-clay-101).

**Step 3:** Run your enrichment to find mobile number and social URL of your contact.

### Generate email permutations

**Generate email permutations** takes a person's full name and company domain. It applies up to 17 naming patterns and returns a list of candidate addresses. The list follows the order of the patterns. An address's position gives no indication of how likely it is to be correct.

To verify a candidate with an action such as `Kitt Verify Email`, map a single item from **Permutations** to the email input. To check several candidates in one table row, add a separate verifier column for each candidate you want to check. Verification can use credits even when the address is invalid. See [Credit refunds](credit-refunds.md) for provider-specific exceptions.
