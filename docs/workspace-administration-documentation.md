---
title: Account and workspace settings
description: How to manage your Clay account and workspace settings, team member roles, integration connections, plans and billing, and referrals.
last_synced: 2026-12-08T16:34:14.887Z
---

# Account and workspace settings

Manage account and workspace settings, integration accounts, and billing.

## Sign up for Clay with a personal email

You can use a work email or a personal address such as Gmail to create a Clay account. If you already have an account, sign in using the method you originally chose.

If Clay shows `Please use a work email` during sign-up, check that you entered the right email address. Try another address you can access if the error persists. Some domains are restricted for new accounts, and a workspace invitation cannot override that restriction. If you still need help, [contact Clay support](https://www.clay.com/contact) with the address you tried and the error message.

# **Account settings**

Your account settings allow you to keep your personal data up to date and ensure your account remains secure. Below are the steps for updating key details like your profile picture, name, and password.

## **Update your profile picture**

To update your profile picture:

-   Go to `Settings` and select `Account` from the left-hand menu.
-   In the `Your details` tab under `Your profile`, click `Upload new picture` to upload an image or choose an icon.
    -   Please ensure the image is in png, jpg, jpeg, or gif format with a max size of 5MB.
-   Use the `Delete` button if you wish to remove your current profile picture.
-   Click `Save` to confirm your changes.

## **Update your name**

To update your account name:

-   Go to `Settings` and select `Account`.
-   Under the `Your details` tab, edit your name in the `Name` field.
-   Click `Save` to ensure your changes are updated.

## Google asks for a passkey when you sign in to Clay

When you choose `Sign in with Google` in Clay, Google handles any passkey prompt for your Google account. If Google offers `Try another way`, select it and use one of the verification methods Google offers. If your company manages your Google account, ask your Google Workspace admin for help. See [Google's passkey troubleshooting guide](https://support.google.com/accounts/answer/13548313?hl=en) for help with a missing or unrecognized passkey.

If you still have an active Clay session, you can [switch to email and password](#switch-how-you-sign-in) from Account settings. If Google blocks you from signing in and you have no active Clay session, [contact Clay support](https://www.clay.com/contact) for help with your Clay account.

## **Change your password**

To change your account password:

-   Visit your `Settings` and head to the `Account` section.
-   Open the `Security` tab under `Your profile`.
-   Click `Change password`. A magic link will be sent to your registered email address.
    -   _Note: This option is available only if you signed in using a password and not via an authentication service such as Google or SSO._
-   Follow the instructions in the email to securely update your password.

## Change your account email address

The email field in `Your details` is read-only. To update it, go to `Settings` > `Account` > `Security` and click `Change sign-in`.

-   **Email and password:** Select `Change your login email`, then verify the code sent to your current inbox. Enter your new email address and verify the code sent there. Select `Also change your password` if you want to set a new password at the same time. Review the change and click `Continue to sign in`.
-   **Google:** Select `Change your Google account` and verify the code sent to your current inbox. Click `Continue with Google` and choose the Google account you want to use.

Your workspace data stays with your account. Clay signs you out of your current sessions. Sign back in with your updated credentials.

If you see `This email can't be used.`, try a different address or [contact Clay support](https://www.clay.com/contact). If you lose access to your current inbox, contact Clay support. If your organization manages your sign-in, contact your organization admin.

## Switch how you sign in

In `Settings` > `Account` > `Security`, click `Change sign-in` and select `Switch to email and password` or `Switch to Google sign-in`, depending on how you currently sign in. Verify the code sent to your current inbox.

-   To switch to email and password, keep your current email or enter a new one, then set a password. If you enter a new email, verify that inbox too. Click `Continue to sign in` and sign in with your email and password.
-   To switch to Google, click `Continue with Google` and choose the Google account you want to use. When the change is complete, sign in with that Google account.

## **Clay API key access**

Some older integrations, such as Zapier, use your legacy personal Clay API key. To manage it, go to **Settings** → **Account** → **API key (legacy)**.

Clay shows the full key only when you create or regenerate it. Copy it to a secure location before closing the dialog. After you close it, Clay shows a masked value. If you need the full key again, use a copy you already saved. If you have no saved copy, select **Regenerate key** and confirm.

Regenerating the key immediately invalidates the previous one. Before you regenerate, identify any integrations or API requests that use the old key. Update them with the new key afterward. If a connection in **Settings** → **Connections** uses the old key, use **Reconnect** on that connection.

## **Delete your account**

You can permanently delete your Clay account through your account settings. Before proceeding, please note:

**Requirements:**

-   You must be a **member** (not admin) of all your workspaces, OR
-   You must be the **only member** in your workspace

**To delete your account:**

-   Go to `Settings` and select `Account` from the left-hand menu.
-   Scroll to the `Account deletion` section at the bottom of the page.
-   Click the `Delete account` button.
-   Complete the email verification step to confirm your request.
    -   Clay emails you a 6-digit verification code. Enter the code within 15 minutes of receiving it, then finish deleting your account within 15 minutes of confirming the code.
    -   If either 15-minute window passes, Clay shows `Your code has expired`. Click `Restart verification` to get a new code and start the verification step again.

**What happens when you delete your account:**

-   Your deletion request is processed and logged for audit purposes.
-   Your API keys are deleted.
-   Your account email is updated to a deleted variant.
-   For any workspaces affected by your account deletion, workspace admins will receive email notifications.
-   Your private app account and Stripe customer information are deleted to prevent unexpected charges.

**Important:** Account deletion is permanent and cannot be undone. While your data is marked for deletion and critical billing/authentication records are removed immediately, full data removal from our database may take additional time.

# **Workspace settings**

Workspace settings give you control over key aspects of your workspace, such as its name, profile picture, and billing email. These settings ensure your workspace is easily identifiable and that billing communications reach the correct contact. Below are the steps for updating key workspace details.

## **Workspace picture**

To update your workspace picture:

-   Navigate to `Settings` > `Workspace settings`.
-   Click `Upload new picture` to upload an image or choose an icon.
    -   Please ensure the image is in png, jpg, jpeg, or gif format with a max size of 5MB.
-   Use the `Delete` button if you wish to remove your current profile picture.
-   Click `Save` to apply your changes.

## **Workspace name**

To update your workspace name:

-   Go to `Settings` > `Workspace settings`.
-   Update the `Workspace name` field with your desired name.
    -   This name will be displayed across your workspace and should be accessible for team identification.
-   Click `Save` to confirm your changes.

## **Billing email**

To update your billing email:

-   In `Workspace settings`, edit the `Billing email` field to update the email address used for all billing-related communication.
-   Click `Save` to ensure the new email is recorded.

## Disable an enrichment provider or action

Workspace admins can control which enrichment providers and actions are available across their workspace. Providers that Clay keeps enabled have locked switches.

1.  Go to **Settings** → **Enrichments** → **Enablement**.
2.  Find the provider. If you see **Manage provider**, open it. Turn off **Provider enabled** to disable its actions, or turn off **Enabled in workspace** for an individual action. Click **Save changes**. If controls appear inline, use the provider's switch or expand the provider to switch off a single action.

Clay blocks disabled actions before calling the provider. Any Actions and Data Credits charged for a run that ends with **Action disabled** are [refunded](credit-refunds.md#run-outcomes-that-refund).

## **Delete your workspace**

You can permanently delete your Clay workspace through workspace settings. This action is permanent and cannot be undone.

**Requirements:**

-   The workspace must have **no pending invites**.
-   You must be the **only member** in the workspace.

**To delete your workspace:**

-   Navigate to `Settings` > `Workspace settings`.
-   Scroll to the `Delete workspace` section at the bottom of the page.
-   Click the `Delete workspace` button.
-   Complete the email verification step to confirm your request.
    -   Clay emails you a 6-digit verification code. Enter the code within 15 minutes of receiving it, then finish deleting your workspace within 15 minutes of confirming the code.
    -   If either 15-minute window passes, Clay shows `Your code has expired`. Click `Restart verification` to get a new code and start the verification step again.

**What happens when you delete your workspace:**

-   Your deletion request is processed and logged for audit purposes.
-   The workspace owner is updated to prevent access.
-   Your private app account and Stripe customer information for the workspace are deleted to prevent unexpected charges.
-   Workspace admins receive email notifications about the deletion.

**Important:** Workspace deletion is permanent and cannot be undone. All workspace data, tables, and configurations will be permanently removed.

## Set up and manage single sign-on

Contact Clay Support to set up single sign-on (SSO). Include the workspace and the work email domains you want to use. To check who already has workspace access, review the member list in `Settings` > `Team`.

1.  Clay Support sends your IT contact a WorkOS setup link.
2.  In WorkOS, follow the instructions for your identity provider, verify your email domains, and test the connection. WorkOS provides provider-specific instructions, including [OneLogin SAML](https://workos.com/docs/integrations/onelogin-saml).
3.  Clay activates SSO automatically for verified domains after the identity provider connection becomes active. To check activation, open Clay in a private browser window and enter your work email. Clay should redirect you to your identity provider. If it doesn't, confirm that your domain is verified and the connection is active in WorkOS, then contact Clay Support if the issue persists.

The WorkOS setup link expires. Contact Clay Support for a fresh link if you need to revisit the configuration, for example to renew a SAML certificate. Manage app assignments directly in your identity provider.

After SSO is active for your domain, password sign-in, password resets, and Google sign-in (including Google One Tap) are unavailable for that domain. Sign in by entering your work email on the Clay login page or opening the Clay app from your configured identity provider dashboard. If an identity provider outage prevents sign-in, contact Clay Support for help restoring access.

# **Managing team members**

## **Roles and permissions**

Clay offers three user roles with different permission levels to help manage your workspace effectively.

### **Admin**

**Admins** have full control over the workspace and can manage both resources and team membership.

**Capabilities:**

-   Manage all workspace settings and resources.
-   Invite and remove team members.
-   Assign and update user roles.
-   Access billing and workspace configuration.

### **Editor**

**Editors** are standard users focused on building and working within workspace resources.

**Capabilities:**

-   Create and edit tables, workflows, and integrations.
-   Update records in tables.
-   Delete tables they own.
-   Add or modify columns and data sources.

**Editors cannot:**

-   Add, remove, or change team members' roles.
-   Modify billing settings or purchase credits.

### **Viewer**

**Viewers** have read-only access to workspace content.

**Note:** The Viewer role is available on the Enterprise plan only.

## **Add a team member to your workspace**

In `Settings` → `Team`, click `Invite`. See [Add workspace members](https://university.clay.com/docs/roles-and-permissions#add-workspace-members) for typed and CSV invitations and how to assign roles, groups, or budgets.

With single sign-on (SSO), a first sign-in can create a Clay account. Workspace access is separate. For manual invitations, assign the Clay app to each user in your identity provider if required, then ask them to open the email invite and sign in with the address you invited. Enterprise workspaces can also use [Trusted domain access](https://university.clay.com/docs/trusted-domain-access) for eligible teammates to join, or [SCIM provisioning](https://university.clay.com/docs/scim-provisioning) to sync workspace membership.

If a teammate already signed in and landed in a personal workspace, send or resend the company workspace invite. They can open it and select `Accept invite` while signed in with the invited address. Clay opens the workspace when they accept. They can also select it from the workspace switcher after accepting.

## **Change a team member's role**

To update a member's role:

-   Navigate to `Settings` > `Team`.
-   Locate the team member whose role you want to update.
-   Use the dropdown menu next to their name to select the desired role.
-   Changes are applied immediately.

For a member managed by [SCIM provisioning](https://university.clay.com/docs/scim-provisioning), the role dropdown is disabled. Change their role through your identity provider.

## **Remove a team member**

To remove a member from your workspace:

-   Go to `Settings` > `Team`.
-   Find the member you wish to remove.
-   Click the `…` menu next to their name and select `Remove member`.
-   In the `Remove member?` dialog, click `Remove` to confirm.

# **Connections**

The `Connections` settings allow you to manage integrations with external services. Each integration is represented as an `account` with its own authentication and configuration.

You can connect multiple accounts to the same integration for added flexibility, designate default accounts for specific integrations, and modify, reconnect, or remove accounts as needed.

## **What is an integration account?**

An **integration account** is a configured connection between your workspace and an external service, such as an API or data provider. Each account enables your workspace to authenticate and interact with the service to perform specific tasks or access features.

-   `Account / Key Name`: A user-defined name to identify the account, such as "Marketing HubSpot Account" or "Development Anthropic Key." This helps distinguish it from other accounts in the same service.
-   `Account Credentials`: The authentication details (e.g., API keys or OAuth tokens) required to connect securely to the external service. Credentials can be tested or updated if they become invalid.
-   `Default Status`: An optional setting that makes the account the default choice for its service, streamlining its use in workflows.

## **Types of accounts**

**User-managed accounts:**

-   Configured by users with their own credentials, such as personal API keys or OAuth tokens.
-   Ideal for integrations that require team- or project-specific access.

**Clay-provided accounts:**

-   Provided by Clay and configured for public use.
-   These accounts use workspace credits instead.
-   Labeled `Clay-provided` in the `Account type` column of the `Connections` page, and often pre-set as default.

## **Add a new integration account**

To add a new account for an integration:

-   Navigate to `Settings` > `Connections`.
-   Click `+ Add connection` in the top-right corner.
-   Use the search bar to locate the service you want to integrate with.
-   Follow the on-screen instructions to authenticate and configure the connection.
-   Once completed, the account will appear under the corresponding service in the `Connections` list.

## **Managing existing accounts**

### **View your integration accounts**

-   Navigate to `Settings` > `Connections`.
-   Select a service (e.g., HubSpot or Anthropic) to see all associated accounts.
-   Use the search bar to quickly locate a specific account.

### **Edit your integration accounts**

-   Select the service and click the `…` menu next to an account.
-   Choose `Edit` to:
    -   Update the `Key Name`.
    -   Modify or re-enter credentials.
-   Toggle `Set as Default` to make this account the default.
-   Click `Save` to apply changes.

### **Testing credentials**

To ensure your account credentials are valid and the integration is functioning correctly:

-   Navigate to `Settings` > `Connections`.
-   Select the service (e.g., Anthropic) to view its associated accounts.
-   Locate the account you want to test.
-   Click the `…` menu next to the account and select `Test Connection`.

### **Setting default accounts**

A **default account** is automatically selected for workflows or integrations where no specific account is specified. To set an account as default:

-   Navigate to `Settings` > `Connections` and select the desired service (e.g., Anthropic).
-   Locate the account you wish to set as the default.
-   Click the `…` menu next to the account, and select `Set as Default`.
-   The account will now display a `default` label to indicate its status.

### **Deleting accounts**

-   Navigate to the service in the `Connections` section.
-   Click the `…` menu next to the account and select `Delete`.
-   Confirm the deletion.

### **Clay-provided accounts**

Clay-provided accounts simplify access to external services by providing pre-configured integrations that use workspace credits instead of requiring individual credentials.

For some integrations, only Clay-provided accounts are supported. For others, you will need to provide your own API key.

# **Plans and billing**

## **Understanding actions and data credits**

Clay's pricing is built on two separate usage meters:

-   **Actions** measure the work Clay orchestrates on your behalf — enriching data, running AI research, syncing to a CRM, exporting to CSV, sending to a sequencer, and more. Each enrichment or execution task consumes 1 action. Actions are a background meter included in your plan; 90% of customers will never hit their actions limit.
-   **Data credits** are used to purchase data from Clay's marketplace of 150+ third-party providers — finding emails, phone numbers, company data, and AI enrichments. Costs vary by data type and provider. Bringing your own API key for a third-party provider costs actions but does not consume data credits.

## **Plans**

Clay's paid plans scale with how many records you enrich each month. For current pricing, the actions and data credits each plan includes, and the full list of plans, visit our [**pricing page**](https://www.clay.com/pricing).

### **Flex plan**

-   **Best for:** Individuals and small teams doing search and enrich, or occasional campaigns under 1,000 leads
-   **Billing:** Monthly only
-   **Table limit:** 50,000 rows per table
-   **Features:** Data marketplace, waterfalls, Claygent, bring your own API key, phone enrichment, Clay from the CLI, API or MCP, workflows, functions, and segment-based sequences

### **Launch plan**

-   **Best for:** Teams enriching fewer than 1,000 records per month
-   **Table limit:** 50,000 rows per table
-   **Features:** Basic enrichment, list building

### **Growth plan**

-   **Best for:** Teams enriching 1,000 to 10,000 records per month
-   **Table limit:** 50,000 rows per table
-   **Features:** Everything in Launch, plus CRM integrations, HTTP API, web intent signals, and advanced automation

### **Enterprise plan**

-   **Best for:** Teams enriching 10,000+ records per month
-   **Actions and data credits:** Custom
-   **Benefits:** Volume discounts on data credits, dedicated Growth Strategist, managed onboarding, data warehouse integrations, bulk enrichment, SSO, RBAC, and more

## **Managing your plan**

To upgrade or downgrade your Clay workspace plan:

1.  Click on your profile picture in the top-right corner of the screen, and select `Settings`.
2.  In the left-hand sidebar, navigate to `Plan & billing`, then click the `Switch plan` button.
3.  Select the plan you want to switch to and review the details.
4.  Confirm your selection by clicking `Review change → Continue to payment`.

Your plan changes will be activated immediately, and any applicable charges will be applied.

## **Billing**

### **Update your payment method and billing email**

To update your billing and payment information:

1.  Click on your profile picture in the top-right corner and select `Settings`.
2.  In the sidebar, navigate to `Plan & billing`.
3.  Click `Update credit card` to edit your payment method or `Update email` to change your billing email.
4.  Enter the updated information for your payment method or billing email.
5.  Confirm your changes and click `Update`.

### **Trials**

Clay offers a 14-day free trial with 1,000 data credits and 5,000 actions, giving you access to key features like webhooks, CRM integrations, email sequencers, and HTTP API capabilities.

**Note:** Phone number enrichments are not available during the trial period. To access this feature, upgrade to a paid plan.

If your team wants to do a trial, each team member can create their own trial account to explore Clay independently.

# **Referrals**

Clay's referral program allows you to invite others to join and earn rewards. When someone signs up using your referral link and activates a **paying workspace**, both of you will earn **3,000 Clay credits**. Referral credits are not subject to the usual rollover rules — they stay in your account until you use them.

To access and share your referral link:

1.  Click on your profile picture in the top-right corner and select `Settings`.
2.  Navigate to `Referrals` in the sidebar.
3.  Copy your unique referral link displayed in the Referrals section.
4.  Share the link with friends, colleagues, or teams who might benefit from using Clay.

You can monitor your referral activity, including the number of leads, converted users, and credits earned, directly in the Referrals section.
