---
title: Plans & billing
description: We'll walk through each of our pricing plans and information around
  billing your workspace.
last_synced: 2026-12-08T16:33:53.128Z
---

# Plans & billing

We'll walk through each of our pricing plans and information around billing your workspace.

Clay offers plan tiers that differ by features, capacity, and pricing. For a detailed comparison of all plans, visit our [pricing page](https://www.clay.com/pricing).

You can adjust your yearly or monthly credit limits on most plans to match your usage needs, either during sign-up or by contacting our team.

## Understanding actions and data credits

-   **Actions** measure the orchestration you do in Clay: enriching data, running AI research, and sending data to other tools (like posting to Slack or generating Notion briefs). Each enrichment or execution task consumes 1 action. Each action costs a few tenths of a penny. Actions are a background meter included in your Clay plan. 90% of customers will never hit their actions limit.
-   **Data credits:** Used to buy data or AI from 3rd-party vendors in Clay's data marketplace—costs vary by data type. Each credit costs a few pennies.

This separation gives you transparency and control over exactly what you're paying for.

### AI usage

Every AI prompt counts as **one action**. The exception is Classify, which sorts records into categories you define: while it's free for a limited time during alpha, a Classify run doesn't count as an action or use data credits. Data credits are consumed based on the model you select—Clay offers both fixed and variable AI pricing. For details on how AI pricing works, see our guide on [how AI is priced](https://university.clay.com/docs/ai-pricing).

For more details on actions and data credits, see our comprehensive guide on [actions and data credits](actions-data-credits.md).

## **Upgrade your plan**

To upgrade your Clay workspace plan:

1.  Click your profile picture in the bottom-left corner of the sidebar and select `Settings`.
2.  In the left sidebar, navigate to `Plan & billing`, then click `Switch plan`.
3.  Select the plan you want to upgrade to and review the details.
4.  Confirm your selection by clicking `Review changes` → `Continue to payment`.

**How upgrade billing works:**

-   An immediate upgrade takes effect after payment succeeds. Your billing cycle resets to the upgrade date.
-   You receive the **full** Actions and Data Credits for your new plan after the upgrade payment succeeds.
-   **Self-serve upgrades are prorated:** if you're on a paid self-serve plan that is charged automatically, the first invoice of your new plan includes a credit for the unused Actions and Data Credits from your current billing period. See [Is upgrading my plan prorated?](#is-upgrading-my-plan-prorated) for how the credit is calculated.
-   Unused Actions never carry over to the new plan — on a prorated upgrade, their value is credited to your invoice instead.
-   On a prorated upgrade, your Data Credit balance is reset to your new plan's allotment — unused credits are credited to your invoice rather than carried over.

**Upgrading from Free or a trial:** Your remaining Free or trial plan Data Credits expire. Your balance is set to your new paid plan's Data Credit allotment.

### Free plan

-   **Best for:** Exploring the platform and experimenting with small-scale workflows
-   **Actions:** 500 per month
-   **Data credits:** 100 per month (rollover cap: 200 credits)
-   **Monthly pricing:** $0
-   **Table limit:** 200 rows per table
-   **Features:** List building, multi-provider waterfalls, and Claygent enrichment
-   **Key limitations:**
    -   Source record limit: up to **100 records total** per source across all runs (compared to 15,000+ on paid plans). Once a source reaches this limit, it stops adding new records — create a new source to continue.
    -   Scheduled source runs are not available
    -   Phone number enrichments are not available (see [Trials](#trials) for details)
    -   CRM integrations (e.g., HubSpot, Salesforce, Pipedrive) require Growth plan or higher
    -   The Free plan does not include Sequencer or email sequencing tools such as Outreach and Salesloft. See [plans that include Sequencer](sequencer-faqs-and-best-practices.md#which-plans-include-segment-based-sequences).
    -   HTTP API and webhooks require Growth plan or higher
    -   Custom API keys for certain third-party providers require a paid plan; the Free plan uses Clay-managed accounts for those providers

When your 14-day trial ends, your workspace automatically moves to the Free plan — you won't be charged unless you upgrade. See [Trials](#trials) for what happens to your trial data credits at that point.

Existing Starter, Explorer, and Pro subscribers can keep their plans. See [Modern features on legacy plans](legacy-plans.md#modern-features-on-legacy-plans) for Audiences, Sequencer, and Workflows access and limits. For plans available to new subscribers, see [current pricing](https://www.clay.com/pricing).
### Flex plan

-   **Best for:** Individuals and small teams doing search and enrich, or small campaigns under 1,000 records
-   **Actions:** 3,000 per month
-   **Data credits:** 500 per month
-   **Monthly pricing:** $50/month, monthly billing only
-   **Table limit:** 50,000 rows per table
-   **Search results:** 50,000 per rolling 30 days
-   **Sequences:** Segment-based sequences, for up to 1,000 active leads per month
-   **Features:** Data marketplace, waterfalls, Claygent, the global agent, bring your own API key, phone enrichment, CLI/API, MCP, workflows, functions

### Launch plan

-   **Best for:** Teams enriching less than 1,000 records per month
-   **Actions:** 15,000 per month
-   **Data credits:** 2,500 to 10,000 per month
-   **Monthly pricing:** Starting at $185/month (includes 2,500 credits and 15,000 actions)
-   **Table limit:** 50,000 rows per table
-   **Features:** Basic enrichment, list building, custom API keys for data enrichment integrations

### Growth plan

-   **Best for:** Teams enriching 1,000 to 10,000 records per month
-   **Actions:** 40,000 per month
-   **Data credits:** 6,000 to 100,000 per month
-   **Monthly pricing:** Starting at $495/month (includes 6,000 credits and 40,000 actions)
-   **Table limit:** 50,000 rows per table
-   **Features:** Webhooks, CRM integrations, HTTP API, web intent signals, advanced automation, audiences

The [HTTP API integration](http-api-integration-overview.md) sends requests from Clay to external services. To call Clay programmatically, see [Clay API and CLI](clay-api-cli.md#plan-availability-and-limits).

### Enterprise plan

-   **Best for:** Teams enriching 10,000+ records per month
-   **Actions:** 100,000+ per month (custom)
-   **Data credits:** 100,000+ per month (custom)
-   **Table limit:** 50,000 rows per standard table (this limit applies by default and is not automatically removed on Enterprise); use [Workflows](https://university.clay.com/docs/workflows) to process larger datasets
-   **Benefits:** Volume discounts on data credits at higher tiers, dedicated Growth Strategist, managed onboarding, data warehouse integrations, SSO, RBAC

### Downgrade your plan

To downgrade your Clay workspace plan:

1.  Click your profile picture in the bottom-left corner of the sidebar, then select `Settings`.
2.  Navigate to `Plan & billing` and click `Switch plan`.
3.  Choose the plan you'd like to downgrade to and confirm your selection.

**How downgrade billing works:** When you confirm a downgrade, you choose when it takes effect:

-   **At the end of my current billing period:** No charge today. Your current plan stays active — with its full Actions and Data Credit allocation — until the billing period ends. At renewal, your workspace automatically switches to the new plan and your Actions and Data Credit allocation resets to the new plan's level. After scheduling this change, you can cancel it at any time by going to `Settings` → `Plans & billing` and clicking `Restore plan`.
-   **Immediately (today):** A new subscription starts at the new plan's price and you are charged today. Your current subscription ends immediately — there is no refund for unused time on the old plan.

The confirmation step defaults to **Immediately (today)**. To avoid a charge when downgrading, select **At the end of my current billing period** before confirming.

**What happens to your Data Credits:** When the plan change takes effect, your credit balance is reduced to the applicable rollover cap of your new plan. For a monthly plan, that is 2× its monthly credit limit. For the free plan (100 credits/month), that cap is 200 credits. Any credits above the cap are forfeited. If you have a large balance, spend it down before the change takes effect.

To move a self-serve workspace to the Free plan, use [Cancel plan](#cancel-your-plan). The paid plan stays active until the end of the current billing period, when the workspace moves to Free.

### Cancel your plan

Clay subscriptions **auto-renew by default** — if you do not cancel before your renewal date, your plan renews and you are billed for the next period.

To cancel your Clay subscription:

1.  Click your profile picture in the bottom-left corner of the sidebar and select `Settings`.
2.  Navigate to `Plan & billing`.
3.  Click the `Plan options` dropdown and select `Cancel plan`.

**If your plan is billed by invoice:** An invoice-billed plan can't be canceled from `Plan & billing`. When you select `Cancel plan`, a **Cancel your plan** dialog appears with the message "Your workspace is billed by invoice. To cancel your plan, please contact our support team." Click `Contact support` to open a chat with Clay support and request the cancellation, or click `Go back` to close the dialog without making changes. Plans paid by automatic payment continue to the usual cancellation confirmation.

**How cancellation billing works:** Cancellation takes effect at the end of your current billing cycle. Your plan remains active — with full feature access and credit allocation — until the cycle ends. At that point, your workspace moves to the free plan.

**What happens to your Data Credits:** Your credit balance is capped at the free plan's rollover limit — 200 credits. Any credits above 200 are forfeited. If you have a large balance, spend it down before the cancellation takes effect.

**What happens to your tables and data:** Cancelling does not delete your tables or the data you've previously enriched — everything in your workspace remains visible. Your saved connections and credentials are preserved as well. However, connections that require a paid plan — such as CRM integrations (e.g., HubSpot, Salesforce) and certain provider-specific API keys — cannot be used to run enrichments on the free plan. They become available again when you upgrade to a plan that includes those features.

To request a refund for a recent charge, contact [Clay support](https://app.clay.com). For refund timing, see the FAQs section below.

## Table row limits

| Plan | Default rows per table |
| --- | ---: |
| Free | 200 |
| Standard free trial | 1,000 |
| Paid plans | 50,000 |

A table’s capacity counts all rows in the table. Filters and the [Row limit setting](run-progress.md#setting-a-row-limit) change which rows a view includes. An import can also stop at its own [source record limit](sources.md#what-are-the-row-limits-for-clay-tables-and-sources). For column capacity and waterfall allowances, see [Column limits](table-columns-overview.md#column-limits).

## Workspace row limit

Clay workspaces have a default limit of **10 million rows** across all tables. If you reach your workspace limit, adding rows can fail even when the destination table has room. You may see **Your plan does not allow any more records**.

Deleting a table removes its rows from your workspace row count immediately — rows are freed as soon as the table is moved to Trash, without requiring permanent deletion from Trash.

**Finding tables to delete**

If you are approaching the workspace row limit, take stock of tables that are no longer needed:

-   On the Home page, sort by **Created at** or **Last opened by me** to surface older or less-recently-accessed tables that may no longer be in use.
-   Open `Settings` > `Usage` to view the credit usage dashboard. Filter by a recent time period and sort by `Credits used` ascending to identify tables with little or no recent credit activity — these are often good candidates for deletion.

For instructions on deleting tables and permanently removing them from Trash, see [Delete content within your workspace](delete-content-within-your-workspace.md).

## Billing

To update your billing address or payment method:

1.  Click your profile picture in the bottom-left corner of the sidebar and select `Settings`.
2.  In the sidebar, navigate to `Plan & billing`.
3.  Click the `Edit` dropdown.
    -   Select `Edit billing info...` to update your name and country. If your billing address is in the United States, this modal also lets you edit your address, city, state, and ZIP code.
    -   Select `Edit payment method...` to update your credit card or payment method. If you are outside the United States and need to update your billing address, use this option to open the Stripe-hosted page.
4.  Enter the updated information and confirm your changes.

#### Checkout and invoice email

In `Plan & billing`, check the email in the `Billing info` card under `Payment method`. This card shows the email on your Stripe customer record. If checkout or an invoice shows the wrong email, contact [Clay support](https://app.clay.com) with the workspace name and the email you want to use for billing.

### Trials

Clay offers a 14-day free trial with 1,000 data credits and 5,000 actions, giving you access to webhooks, CRM integrations, email sequencers, and HTTP API capabilities.

Phone number enrichments aren't available on free or trial plans — this restriction applies even if you have unused data credits. To access this feature, upgrade to a paid plan. This also affects some waterfall templates: if a waterfall includes a provider that can return phone numbers (such as PDL or Bytemine), free and trial users will see "Your subscription does not allow this integration to be added" even if the goal of the waterfall is something other than a phone number (for example, a profile URL). To work around this, remove the phone-number providers from the waterfall sequence. See [Waterfalls](https://university.clay.com/docs/building-a-data-waterfall) for details.

If phone number enrichment doesn't appear immediately after upgrading, refresh the page and re-add the phone-number enrichment column to reload the available providers.

If your team wants to do a trial, each team member can create their own trial account to explore Clay independently.

On the standard free trial, tables can hold up to **1,000 rows each**. The table view displays the first **50 rows** and blurs the rest. When you export to CSV, only these first 50 rows are included in the download. Sending data through third-party integrations (such as Google Sheets) is not subject to this row limit.

If Clay has enabled a trial of a paid plan for your workspace, the paid plan’s table-view limits apply while those features are active. If you expect paid access and still see the 50-row cap, use the [workspace switcher](workspace-settings.md#switching-between-workspaces) to check the workspace that owns the table.

When your standard free trial ends, your workspace automatically moves to the Free plan — you won't be charged unless you actively choose to upgrade to a paid plan. Clay does not auto-upgrade you. For details on what happens to your trial data credits at that point, see [Actions and data credits](actions-data-credits.md).

**Trial extension:** Clay offers a one-time self-serve extension for workspaces on a trial or free plan. While logged in, visit [https://app.clay.com/extend-my-trial/](https://app.clay.com/extend-my-trial/) to start a new 14-day trial period and receive 500 additional Data Credits. If your workspace doesn't immediately reflect the extension, refresh your browser. Each workspace can use this self-serve extension once — if you've already used it and need additional time, contact [Clay support](https://app.clay.com).

## FAQs

### How do I track my actions and data credits usage?

You can track both actions and data credits usage in `Usage`, which you can access from the `Settings` menu in the app. You can also track usage at the table level via `Table history`.

People and company search results from the Public API and CLI count toward a shared workspace limit, separate from Actions and Data Credits. See [how to check your search usage](clay-api-cli.md#checking-your-search-usage).

### Does Clay charge for seats?

Clay plans include unlimited seats. See [pricing](https://www.clay.com/pricing) for current plan and usage allowances.

### How do I send data to a CRM without a native integration?

Use the [HTTP API integration](http-api-integration-overview.md#send-leads-to-a-crm-without-a-native-integration). On current paid plans, the integration is available on Growth and Enterprise.

### Do credits roll over?

**Monthly plans:** When your plan refreshes, unused data credits will roll over and accumulate. The maximum accumulation is capped at 2× your plan's monthly credit limit — and this cap includes the newly added renewal credits. For example, if your plan includes 50,000 credits per month, your maximum balance is 100,000. If you already have 82,000 credits when your plan renews, you will end up with 100,000 credits, not 132,000.

**Annual plans:** On annual plans, your full year's Data Credits are deposited into your account immediately at purchase — they are not distributed in monthly installments. You can start enriching records right away without waiting for credits to accumulate. At a standard eligible renewal on the same or a higher-tier plan, unused credits carry over up to a cap of 15% of the annual credit allotment, in addition to the new grant. This is a cap based on the allotment, not 15% of the unused balance. Enterprise and other custom contracts can have different rollover terms; check your contract and renewal details.

**Confirm the billing interval:** These rules apply to both current and legacy paid plans. A plan name such as Pro or Growth does not tell you whether billing is monthly or annual. Check your workspace billing details before using a rollover example.

**Missing rollover after renewal:** Check the invoice for the renewal you expected. A future period-end date alone does not establish whether the previous payment succeeded or credits were granted. If payment failed, update the payment method; contact support to confirm the related grant and rollover. If the invoice is paid but credits are still missing, support can investigate the credit history.

**If you cancel or downgrade your plan:** When the plan change takes effect, your Data Credit balance is reduced to the applicable rollover cap of your new plan. The 2× monthly cap applies only when the new plan is monthly. For example, canceling to the free plan (100 credits/month) caps your balance at 200 credits; any credits above 200 are forfeited. You can continue spending your existing credits up until the plan change takes effect.

For more details, see our guide on [actions and data credits](actions-data-credits.md).

### Is upgrading my plan prorated?

Yes, for self-serve plans. When you upgrade a paid self-serve plan in the middle of a billing period — for example, from Launch to Growth, or to a higher Actions or Data Credits tier — Clay applies a credit to the first invoice of your new plan for the unused Actions and Data Credits from your current billing period. You don't lose the value of Actions you already paid for, even if you upgrade only to get more Data Credits.

**Who gets a prorated upgrade credit:** Monthly and annual self-serve paid plans (including legacy plans) that are charged automatically and have a paid latest invoice. No prorated credit is applied when:

-   You upgrade from the Free plan or a trial.
-   You upgrade to or from an Enterprise plan, or your subscription is paid by invoice.
-   You switch from an annual plan to a monthly plan.
-   The new plan doesn't cost more in total than your current plan.

**How the upgrade credit is calculated:**

-   **Unused Data Credits:** your remaining Data Credit balance, counted up to one billing period's credit allotment of your current plan, multiplied by your current plan's price per credit.
-   **Unused Actions:** your remaining Actions for the current billing period, multiplied by your current plan's price per Action. Plans with uncapped or unpriced Actions don't receive an Actions credit.
-   **Cap:** the credit can't reduce your new plan's first invoice below $1. On annual plans, the credit is also capped at the unused share of your current contract period multiplied by your current subscription price (base plan plus Actions).

For example, if your current Actions tier costs $200 per month for 40,000 Actions (0.5 cents per Action) and you have 33,000 Actions left when you upgrade, the first invoice of your new plan is reduced by $165 for unused Actions (33,000 × $0.005), plus the value of any unused Data Credits.

If you are on a legacy plan, see [Legacy plans](legacy-plans.md#faqs) for how this applies when you move to a modern plan.

**What happens to your balance after a prorated upgrade:**

-   After the upgrade payment succeeds, you receive the **full** Actions and Data Credits for your new plan.
-   Your Data Credit balance is reset to your new plan's allotment. This includes rolled-over plan credits, one-time top-ups, and referral credits — only the unused credits up to one billing period's allotment are credited to your invoice, and the rest of the balance is not carried over. If you have a large balance (for example, from a top-up), consider spending it before you upgrade.
-   Unused Actions from your previous plan don't carry over; their value is credited to your invoice instead.

Upgrading also resets your billing cycle to the date of the upgrade — for example, if you upgrade on the 15th, your plan will renew on the 15th of the following month.

If you only need more Data Credits for the current billing period, you can buy a one-time top-up without changing your plan — see [What if I need more actions or data credits?](#what-if-i-need-more-actions-or-data-credits).

If you're unsure whether you need a higher tier, check your current usage in `Settings` → `Usage` to see how many Actions and Data Credits you've consumed this billing cycle before committing to an upgrade.

### What if I need more actions or data credits?

**Actions:** Actions cannot be purchased as one-time top-ups — they represent fixed platform capacity tied to your action tier. To increase your Actions limit, you must upgrade to a higher action tier in `Settings` → `Plan & billing`.

**Data Credits:**

-   **Upgrade your Data Credits tier** (recommended for ongoing needs) — no premium charged.
-   **Purchase a one-time top-up** — available on paid plans only; not available on the free plan. For emergency needs during your billing cycle at a 30% premium (50% on legacy plans), subject to rollover limits. Go to `Settings` → `Usage` and click `Add one-time data credits`.
-   **Set up automatic top-ups** — Workspace admins on eligible paid self-serve plans can [configure automatic top-ups](actions-data-credits.md#set-up-automatic-top-ups) in `Settings` → `Usage`.

### How many actions and data credits do I need?

-   **Flex plan:** Suitable for search and enrich on small lists, or campaigns under 1,000 records
-   **Launch plan:** Suitable for enriching less than 1,000 records per month
-   **Growth plan:** Suitable for enriching 1,000 to 10,000 records per month
-   **Enterprise plan:** Suitable for enriching 10,000+ records per month

Each fully enriched record typically costs 6-20 data credits (including company and person profile, email, phone number, and custom AI enrichments). The more private API keys you use, the fewer data credits you'll spend per record.

### Can I pause a self-serve subscription?

The billing menu has no pause option. To stop your next renewal, [cancel your plan](#cancel-your-plan). You can use your current plan until the end of the billing period.

### How do I cancel my subscription?

There is no minimum contract commitment — you can cancel at any time. To cancel:

1.  Click your profile picture in the bottom-left corner of the sidebar and select `Settings`.
2.  Navigate to `Plan & billing`.
3.  Click `Cancel plan` and follow the prompts to confirm.

If your plan is billed by invoice, `Cancel plan` asks you to contact Clay support instead — see [Cancel your plan](#cancel-your-plan).

Cancellations take effect at the end of your current billing cycle. Until then, you retain access to your paid plan's features and credit allocation. At the end of the cycle, your workspace moves to the Free plan and your Data Credit balance is reduced to the Free plan's rollover cap (200 credits — see [Do credits roll over?](#do-credits-roll-over) for how the credit cap works). Any credits above that cap are forfeited.

Your tables and previously enriched data are not deleted when you cancel — see [Cancel your plan](#cancel-your-plan) for details on what changes.

For information on payment refunds after canceling, see [How long does a refund take?](#how-long-does-a-refund-take) below.

### Can I renew my annual plan early?

On eligible annual Launch and Growth plans, go to `Settings` → `Plan & billing` → `Plan options` → `Renew current plan`. Review the credit and Action amounts and the rollover cap, select `Continue to renew`, and complete payment in checkout. Early renewal starts a new annual term. Unused Data Credits can roll over up to your plan's annual rollover cap.

The option requires automatic payment, a Data Credit balance below your rollover cap, and a plan without a pending cancellation or scheduled change. An overdue invoice can also block checkout. If the option is unavailable, contact [Clay support](https://app.clay.com) or your Growth Strategist. Legacy annual plans require assisted renewal.

### How long does a refund take?

Payment refunds take up to **10 business days** to appear in your account after Clay initiates them. If 10 business days have passed and the refund still hasn't appeared:

1.  Confirm the funds haven't already been credited to your account.
2.  Contact [Clay support](https://app.clay.com) and share any available transaction details — an Acquirer Reference Number (ARN) is especially helpful for tracing the payment.

Note that this applies to payment refunds only. Clay generally does not offer credit refunds — for example, for accidental credit spend or data quality issues. In some cases, a data provider may not charge when no data is found — in those cases, your credits will be refunded automatically.

### Why haven't my Actions or Data Credits updated after an upgrade?

For an immediate self-serve upgrade, Clay adds the new allocation after the upgrade invoice is paid. If you see a failed payment notice in `Settings` → `Plan & billing`, use the notice to update your payment method or retry the payment. If the invoice is paid and the new allocation is still missing, contact [Clay support](https://app.clay.com).

### Why might my payment fail?

Several common issues can prevent a payment from going through:

-   **Card issuer block:** Your card issuer may flag or decline the transaction due to security concerns. Contact your card issuer to authorize the charge, or try a different payment method.
-   **3D Secure authentication:** Some cards require an additional authentication step when completing a purchase. If you don't complete this step when prompted, the payment won't process. Retry the payment and complete the 3D Secure prompt when it appears, or try a card that doesn't require it.
-   **Card velocity limit:** If your card has been charged too frequently in a short window, your card provider may block further charges. Wait before retrying, or contact your card provider to increase or reset the limit.
-   **Mismatched card details:** Even after updating your payment method, the details you entered may not match what's on file with your card issuer. Double-check the information you entered under `Settings` → `Plan & billing` and verify with your issuer if the problem persists.

If your payment continues to fail after addressing these issues, contact [Clay support](https://app.clay.com).

### What happens if my payment fails?

If a payment fails, Clay retries the charge automatically before canceling your subscription:

-   **Credit card billing (Launch, Growth):** Clay retries for up to **14 days**. If the payment is not resolved within that window, your workspace is downgraded to the Free plan.
-   **Invoice billing (Enterprise):** Clay retries for up to **30 days** before canceling.

Once downgraded to the Free plan, your Data Credit balance is capped at **200 credits** (the Free plan's rollover limit) — any credits above that cap are forfeited at the end of your billing cycle.

To avoid an interruption, keep your payment information current in `Settings` → `Plan & billing`.

### I redeemed a promo link, but Plan & billing still shows Trial. Was it applied?

You might redeem a promotional link, such as an offer for 90 days of the Growth plan, and see a confirmation message, but `Settings` → `Plan & billing` still shows your workspace on the **Trial** plan. That's expected. A promotional plan offer doesn't change the plan shown on the Plan & billing page. A redeemed promotional offer does the following:

-   Unlocks the offered plan's features (for example, Growth plan features) for the length of the offer, counted from when you redeemed the link.
-   Adds bonus data credits and actions on top of your standard trial balance. The bonus amounts depend on the offer.

To confirm a promotional offer was applied, open `Settings` → `Usage`:

-   Promotional data credits appear on a separate **Bonus credits** line, below your trial data credits. Bonus credits expire one year after they're granted.
-   Promotional actions are included in your **Trial actions** balance. After your 14-day trial ends, the same balance is labeled **Monthly actions**.

**Dates and plan labels during a promotional offer:** The date shown on `Plan & billing` reflects your standard 14-day trial, not the end of the promotional offer. When the 14-day trial ends, `Plan & billing` shows the **Free** plan. However, the offered plan's features stay available until the promotional period ends, and your Bonus credits remain in your balance. The end date of a promotional offer isn't shown in the app; to confirm it, contact [Clay support](https://app.clay.com).

**Redeeming a promo code more than once:** Each promo code can be redeemed once per person and once per workspace. If you try to redeem a code again, you'll see "This promo code has already been redeemed, either by you or on this workspace."

### Why was my account locked?

Clay automatically flags accounts suspected of fraud or abuse of free trial credits. If your account has been locked, you'll see a message on the sign-in screen indicating your account has been temporarily locked for fraud protection.

To request a review and have your account unlocked, email [verification@clay.com](mailto:verification@clay.com).

### Why am I being charged sales tax?

For customers in the United States, Clay is required to charge and collect taxes in jurisdictions that have laws taxing our products and where Clay has either a physical presence or has met certain economic thresholds — such as sales volume or number of customers in a region. These taxes vary by jurisdiction and include sales taxes and excise or privilege taxes.

If you are in a US jurisdiction where Clay's products are taxable but Clay has not yet established a presence or met the relevant thresholds, no sales tax will be charged — though this may change as Clay continues to grow and establish a presence in additional states.

As Clay's revenue grows, it establishes a tax nexus in additional states. A tax nexus means Clay has a sufficient business presence in a state — based on sales volume, customers, or other economic thresholds — that requires it to collect and remit sales tax. If you were a customer before Clay started collecting sales tax in your state, Clay has accounted for any prior tax obligations on your behalf.

### What address does Clay use to calculate my sales tax?

Clay uses the shipping address saved on your account to determine your tax jurisdiction. If no shipping address is on file, it falls back to the billing address saved on your account.

Sales tax is calculated based on the taxability of the products you purchased, your address on file, and the tax rate of the applicable jurisdiction. To update your address, contact [support@clay.com](mailto:support@clay.com).

### What if my business is tax-exempt?

Certain organizations — such as non-profits and educational institutions — may qualify for sales tax exemptions. If your organization has an exemption certificate, contact [support@clay.com](mailto:support@clay.com) and provide a copy of the certificate.

### Do you offer a nonprofit discount?

Clay offers a 25% discount for eligible 501(c)(3) nonprofits. The [discount FAQ](https://www.clay.com/faq/do-you-offer-any-discounts) explains where to send your 501(c)(3) documentation. For sales tax exemptions, see [What if my business is tax-exempt?](#what-if-my-business-is-tax-exempt).
