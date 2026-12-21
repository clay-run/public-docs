---
title: Legacy plans
description: Comparing legacy plans to our new plans
last_synced: 2026-12-21T17:44:25.982Z
---

# Legacy plans

Comparing legacy plans to our new plans

In March 2026, Clay introduced a new pricing model to give you more flexibility and value. The new model uses two simple usage meters: **Actions** (measures platform usage of enrichments and GTM execution) and **Data credits** (for accessing data from our marketplace).

**What this means for you:** You can stay on your legacy plan and keep its pricing. Some features introduced on modern plans are also available to eligible legacy workspaces.

## Modern features on legacy plans

Feature access on legacy Starter, Explorer, and Pro depends on your plan and workspace. Legacy Enterprise has separate plan terms.

Legacy Starter, Explorer, and Pro workspaces have two usage allowances for these features, counted separately:

-   **Workflows:** up to 15,000 workflow runs per workspace, counted all-time rather than monthly.
-   **Audiences:** up to 15,000 records across all your audiences. Archived records don't count toward the allowance.

Modern plans aren't subject to these legacy allowances. Their own plan limits apply instead.

-   **Audiences:** With legacy access enabled, Starter and Explorer get Launch-level Audiences access. Pro gets Growth-level Audiences access, including daily CRM and data warehouse syncs for up to 250,000 synced records.
-   **Sequencer:** Workspaces with legacy Audiences access can run campaigns from Audiences. Table-based campaigns follow the workspace's underlying legacy plan.
-   **Workflows:** See [which plans include Workflows](workflow-faqs.md#which-plans-include-workflows) for access and plan limits.

The [Clay API and CLI](clay-api-cli.md#plan-availability-and-limits) use the feature access of your workspace. For example, a workflow you run through the CLI depends on the same Workflows access as a run in the app.

## **Key differences between legacy and modern plans**

### **Pricing mechanics comparison**

The table below compares specific pricing mechanics between legacy plans and modern plans.

| Feature | Legacy Plans | Modern Plans |
| --- | --- | --- |
| Usage Meters | Credits only | Actions + Data Credits |
| Action Charges | ❌ No action charges | ✅ Actions charged (~15% cost of a credit) |
| Data Costs (in Credits) | Higher (old pricing) | 50% cheaper on 70+ enrichments |
| Annual Discount | 10% | 20% |
| Credit Top-up Premium | 50% | 30% |
| Cost Per Credit (Launch/Starter tier) | ~$0.07–0.08 | ~$0.05 |
| Cost Per Credit (Pro/Growth tier) | ~$0.012–0.016 | Lower with enrichment discounts |
| Claygent Pricing | Variable | Variable |

### **Feature access comparison**

The table below compares feature availability between legacy plans and modern plans.

| Feature Category | Legacy Plans | Modern Plans |
| --- | --- | --- |
| New Features (post-Feb 2026) | Selected features on [eligible legacy plans](#modern-features-on-legacy-plans) | Access varies by plan |
| Ads (Clay Ads) | Legacy Enterprise only, per plan terms | ✅ Growth and Enterprise (unlimited segment-based ad syncs) |
| New Integrations | ❌ Future integrations blocked | ✅ All new integrations |
| Advanced Orchestration | [Workflows access varies by plan and workspace](workflow-faqs.md#which-plans-include-workflows) | ✅ New releases prioritized |
| Functions (Repeatable Workflows) | ✅ Available | ✅ Available |
| HTTP API | Explorer+ | Growth+ |
| CRM Integrations | Pro+ | Growth+ |
| Webhooks | Explorer+ | Growth+ |
| Priority Support | ❌ Legacy Pro does not qualify | ✅ Growth+ (priority queue), Enterprise (dedicated Slack) |

## Migrating from Starter (Legacy) to Growth

If you are on Starter (Legacy) and considering switching to Growth, here is a breakdown of what changes.

### Features you gain on Growth

These features are available on Growth but not on Starter (Legacy):

-   **Exclude company/people from search** — filter out known contacts when building lists
-   **Web intent signals** — website visitor intelligence data
-   **Automate any signal via webhook** — trigger Clay workflows from external systems
-   **Email campaign integrations** — Clay Sequencer and supported sending tools (Customer.io, LaGrowthMachine, Heyreach, Instantly, Reply.io, Lemlist, Smartlead, Salesloft, Za-zu)
-   **HTTP API integrations**
-   **CRM integrations** — Salesforce, HubSpot, Dynamics 365, Pipedrive, Close, Loxo
-   **Clay Ads** — unlimited segment-based ad syncs
-   **SSO** — available as a paid add-on on annual Growth plans

### No features are removed

Moving from Starter (Legacy) to Growth does not remove any features you currently use.

### What changes

| Feature | Starter (Legacy) | Growth |
| --- | --- | --- |
| Data credits | 2,000–3,000 / month | Starts at 6,000 / month |
| Actions | Not charged | Starts at 40,000 / month |
| Source contacts/accounts per search | 5,000 | 50,000 |
| Credit top-up premium | 50% | 30% |
| Support | Standard queue | Priority queue |

### Key pricing note

Growth charges for **Actions** in addition to Data Credits. Your Starter (Legacy) plan does not charge for actions. However, 70+ enrichments are approximately 50% cheaper on modern plans, meaning your credits go further per enrichment. For a full comparison of all pricing differences between legacy and modern plans, see the tables above.

## **FAQs**

**Can I subscribe to or rejoin a legacy plan if I'm not currently on one?**

No. Legacy plan subscriptions are closed to new and returning subscribers as of April 10, 2026. If you are not currently on an active legacy plan — including customers who previously cancelled their legacy subscription — the legacy plan option is no longer available in the billing UI. To subscribe to Clay, choose from the [current plans](https://www.clay.com/pricing).

**Can I lower my bill by switching to a modern plan?**

Compare your current subscription price and billing interval with the options on the [pricing page](https://www.clay.com/pricing). If your legacy plan costs less than the modern option you need, keeping it preserves your current subscription price. A move to a modern plan is permanent.

**How do I estimate usage before moving to a modern plan?**

Modern plans meter Actions and Data Credits separately. Estimate each from the work you expect to do. Your legacy credit total alone can't tell you how many Actions or Data Credits you'll need.

1.  Open `Settings` → `Usage` to review your recent credit use. Use the volume of your typical enrichments and other billable work to estimate your future usage.
2.  Use the [Clay Pricing Calculator](https://www.clay.com/pricing-calculator) to estimate both allowances. The [Actions & Data Credits guide](actions-data-credits.md#understanding-actions) explains what uses each meter.
3.  If you have an account team, ask them for a workspace-specific renewal estimate based on your usage.

**How long will legacy plans be supported?**

Legacy plans will be supported for the foreseeable future with bug fixes, security updates, and quality of life improvements. We may sunset legacy plans in the long term as they become a smaller part of our customer base.

**Can legacy customers get new features if they pay extra?**

Some [modern features](#modern-features-on-legacy-plans) are included for eligible legacy workspaces. Access to other features depends on your subscription. See [current plans](https://www.clay.com/pricing) for feature availability by plan.

**What happens if a legacy customer changes their plan?**

After April 10, 2026 11:59pm PDT, any plan change forces migration to modern plans. Legacy customers cannot switch between legacy plans or return to legacy plans once they leave.

**How are unused credits handled when I move to a modern plan?**

If your immediate move to a higher-priced modern plan qualifies for proration, the checkout summary can include an `Unused plan credit` for eligible unused Data Credits. After payment, your Data Credit balance resets to the modern plan's allowance. Moving from annual to monthly billing does not qualify for this credit. Check [upgrade proration eligibility and calculation](plans-and-billing.md#is-upgrading-my-plan-prorated) before confirming.

**What specifically changes if I move from Explorer (Legacy) to the Launch plan?**

Here is a breakdown of what you gain, lose, and what changes when migrating from Explorer (Legacy) to the modern Launch plan.

**Features you will lose:**

- **Webhooks (automate any signal via webhook):** Explorer (Legacy) includes webhooks. On modern plans, webhooks require **Growth or higher** — they are not included on Launch.
- **HTTP API integrations:** Explorer (Legacy) includes HTTP API access. On modern plans, HTTP API requires **Growth or higher** — Launch does not include it.

**Features you will gain:**

- **Audiences and Sequencer:** Launch includes Audiences and campaigns from Audiences. If your workspace already has [legacy access](#modern-features-on-legacy-plans), compare the features available on each plan before switching.
- **~50% cheaper enrichments:** Data from 70+ providers costs approximately 50% less on modern plans, so your credits go further.
- **Better credit top-up pricing:** One-time credit top-ups cost a 30% premium on modern plans, compared to 50% on your current Explorer (Legacy) plan.
- **Better annual discount:** Annual plans on modern plans carry a 20% discount, compared to 10% on Explorer (Legacy).

**What changes:**

- **You are now charged for Actions:** Modern plans introduce action charges — each enrichment, AI run, or GTM export counts as one Action. Explorer (Legacy) does not charge for actions. The Launch plan starts at 15,000 actions per month.
- **Credit volume:** The Launch plan starts at 2,500 credits per month. Because enrichment costs are ~50% lower on modern plans, your credits typically cover more records than the same nominal credit count on a legacy plan.
- **Credit rollover:** On a monthly Launch plan, unused Data Credits roll over up to a total balance of 2× your monthly credit limit at renewal (for example, a 2,500/mo plan can carry up to 5,000 credits). On an annual Launch plan, unused credits can carry over up to 15% of the annual allotment at an eligible renewal on the same or a higher tier. The percentage is a cap based on the allotment, not a percentage of the unused balance.

For a full side-by-side comparison, see the [Pricing mechanics comparison](#pricing-mechanics-comparison) and [Feature access comparison](#feature-access-comparison) tables above.

**Do legacy customers benefit from the 50% credit price reduction?**

No. Only customers on modern plans see the data cost savings in-product. Rule of thumb: If you're charged for actions, you're on new pricing and see credit savings. If you're NOT charged for actions, you're on legacy pricing and do NOT see credit savings.

**How do I purchase additional credits on a legacy plan?**

To buy a one-time credit top-up:

1.  Go to `Settings` → `Usage`.
2.  Click **Add one-time data credits**.
3.  Select the amount you need and confirm.

Legacy plans carry a **50% premium** on top-up purchases (compared to 30% on modern plans). Enterprise customers on annual plans should contact their account manager to purchase additional credits. For full details on credits and rollover limits, see [Actions & Data Credits](./actions-data-credits.md).

**Can legacy annual customers renew early?**

For early renewal of an annual Starter, Explorer, or Pro plan, contact [Clay support](https://app.clay.com) or your Growth Strategist. See [early renewal on current plans](plans-and-billing.md#can-i-renew-my-annual-plan-early).

**What's the difference between priority support on Growth vs. legacy Pro?**

Legacy Pro plan economics (higher CPC, no action charges) cannot support the same level of priority support investment as modern Growth plans. Only modern Growth+ plans qualify for priority queue support.

**What changes when I migrate from Explorer (Legacy) to Enterprise?**

If you're on Explorer (Legacy) and considering a move to Enterprise, here is a summary of what changes.

**Features you gain on Enterprise** (not available on Explorer Legacy):

-   **Web intent signals** — access website visitor activity data
-   **CRM integrations** — connect to Salesforce, HubSpot, Marketo, and other CRMs
-   **Data warehouse connections** — sync with Snowflake and other data warehouses
-   **Audiences** — Enterprise adds CRM and data warehouse syncs and lets you send segments to ad platforms. Explorer can build segments when [legacy Audiences access](#modern-features-on-legacy-plans) is enabled.
-   **SSO and advanced user group controls (RBAC)**
-   **Workbook-level credit budgets**
-   **Ads platform syncs**
-   **Dedicated Growth Strategist, managed onboarding, and bi-annual business reviews**
-   **Dedicated Slack support channel**

**Features you lose:** None. All capabilities available on Explorer (Legacy) continue to work on Enterprise.

**What changes:**

| Feature | Explorer (Legacy) | Enterprise |
| --- | --- | --- |
| Monthly data credits | 10,000 / mo (up to 20,000 with rollover) | 100,000+ / mo (custom, annual only) |
| Actions billing | Not charged | Charged (~15% cost of a credit per enrichment or execution) |
| Credit top-up premium | 50% | 30% |
| Annual discount | 10% | 20% |
| Source search limit | 25,000 contacts / accounts per search | 50,000 contacts / accounts per search |
| Scheduled source frequency | Daily | Up to hourly |
| Table version history | 30 days | 180 days (see [Table versions](./table-versions.md)) |
| Support | Standard support queue | Dedicated Slack channel |

Modern plans also include ~50% cheaper data costs on 70+ enrichments compared to legacy pricing — your data credits go further on Enterprise.
