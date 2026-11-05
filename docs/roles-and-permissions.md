---
title: Roles and permissions
description: Roles, permissions, and access control tools available in Clay workspaces, including when Viewers can use credits.
last_synced: 2026-10-07T01:55:09.539Z
---

# Roles and permissions

Understand roles and permissions in Clay.

## Roles in Clay

Clay offers three user roles with different permission levels to help manage your workspace effectively.

### Admins

Admins have full control over the workspace with these permissions:

-   Manage all workspace settings and resources.
-   Invite and remove team members.
-   Assign and update user roles.
-   Access billing and workspace configuration.

### Editors

Editors are standard users who can:

-   Create and edit tables, workflows, and integrations.
-   Update records in tables.
-   Delete tables they own.
-   Add or modify columns and data sources.

_They cannot:_

-   Add, remove, or change team members' roles.
-   Modify billing settings or purchase credits.

## Viewers (Enterprise only)

Viewers have limited access to protect sensitive data. By default, they can only view workspace content and **cannot create new tables or workbooks**. Viewer access is available on Enterprise plans only — it cannot be purchased as a separate add-on or added to Starter, Pro, or Growth plan workspaces.

Viewers can also authorize and use Clay's MCP integration to access Clay through AI tools like Claude, ChatGPT, or Glean.

### Granting Viewers additional access

Viewers can be granted Editor access to specific tables or workbooks, or added as workbook collaborators. When given this access, they can:

-   Update records
-   Add and edit columns or sources
-   Create tables within the workbook
-   Run actions and enrichments

**Limitations:**

-   Cannot create workbooks at the workspace level
-   Cannot manage workbook credit spend limits

To give a Viewer edit access to a workbook, [add them as a workbook collaborator](#edit-access-levels-in-a-workbook-enterprise-only).

If you get a workspace access error when using a search source, see [troubleshoot Find People and Find Companies](https://university.clay.com/docs/finding-companies-and-people-in-clay#troubleshooting).

### Do Viewers use credits?

Adding a Viewer to your workspace doesn't use any credits. By default, a Viewer can't spend credits in the Clay web app: Viewers can't create tables or workbooks, and they can't run enrichments or actions in tables owned by other workspace members.

A Viewer can use credits in two cases:

-   **Editor access to a specific table or workbook.** If you give a Viewer Editor access to a table or workbook, or add them as a workbook collaborator, they can run actions and enrichments there.
-   **Clay MCP.** The Viewer role doesn't block Clay's MCP integration. A Viewer who connects Clay to an AI tool like Claude, ChatGPT, or Glean can run enrichments and functions from that tool.

In both cases, credits come from your workspace's shared credit balance. To keep a Viewer view-only in the Clay web app, don't give them Editor access to tables or workbooks. To cap how many credits a Viewer can spend through AI tools, a workspace admin can set a per-user MCP credit limit for them on the `MCP` settings page. See [MCP settings](https://university.clay.com/docs/mcp-settings).

## Sales rep

The sales rep role is designed for team members who need to set up email accounts for the Clay Sequencer and/or access Clay through AI tools (Claude, ChatGPT, or Microsoft Copilot) via the Clay MCP integration. Users with this role **cannot access the standard Clay workspace** — they have no access to tables, workbooks, or other workspace resources. When a Sales Rep user logs in, they see a setup page prompting them to connect an AI platform (Claude, ChatGPT, or Microsoft Copilot) and manage their email accounts for the Sequencer. This is the expected experience — the page does not include navigation to the standard Clay interface.

**Sales reps can:**

-   Set up and manage their own email accounts for use in the Clay Sequencer
-   Look up company and contact information on demand through their AI tool
-   Call Functions built centrally by Ops teams (for example, "find LinkedIn from email" or "generate outbound messages")
-   Run Ops-built workflows directly from their AI chat interface

**They cannot:**

-   Access tables, workbooks, or any other part of the standard Clay interface
-   Create or edit workflows directly in Clay
-   Open the workspace [Usage dashboard](https://university.clay.com/docs/credit-usage)

Admins control which Functions reps can access (via the Functions settings page) and can set per-user credit limits. See [MCP settings](https://university.clay.com/docs/mcp-settings) for details.
**If you were assigned the Sales Rep role but need access to the standard Clay workspace**, contact your workspace admin and ask them to change your role. Admins can update roles at `Settings` → `Team`.

**Note:** Currently, we do not support table-level view restriction. Members can view all tables/workbooks once invited to a workspace.

## Add workspace members

To invite a new member to your workspace:

-   Go to `Settings` → `Team`.
-   Click the `Invite` button, enter the email address of the person you want to invite, then press **Enter** (or type a comma) to confirm it. You can add multiple addresses this way.
-   Choose a `Role` in each invitee's row and click the send button, for example `Send 3 invites`.
-   Each invitee receives an email to join the workspace with the chosen role.

### Assign roles, groups, and budgets to several invitees at once

On the `Invite` tab or the CSV review step, use the checkboxes to select invitees. To select everyone, check the header checkbox before selecting individual rows.

Use the header dropdowns to set a `Role` or change `Groups` and `Budgets` for the selected invitees. The `Groups` dropdown appears when user groups are enabled. The `Budgets` dropdown requires credit budgets and permission to manage credit controls. You can still change assignments in individual rows. To remove the selected people from the invite list before sending, click the `X` in the header.

### **Invite members from a CSV file**

Workspace admins can invite up to 1,000 people at once by uploading a CSV file, instead of typing email addresses one by one. This is useful when you have a list of reps exported from another tool. The only requirement is that the file has a column of email addresses.

1.  Go to `Settings` → `Team` and click the `Invite` button.
2.  In the `Invite members` window, switch from the `Invite` tab to the `Upload CSV` tab.
3.  Upload a `.csv` file. The file must be under 1 MB and contain at most 1,000 rows. A header row is optional — Clay detects it automatically.
4.  Choose the column that contains email addresses. Clay pre-selects the column with the most email addresses and shows example values. Click `Continue`.
5.  Review the invite list and assign a role to each person. To make changes for several invitees at once, [select their rows and use the header dropdowns](#assign-roles-groups-and-budgets-to-several-invitees-at-once).
6.  Click `Send invites` (the button shows the number of invites, for example `Send 47 invites`). A progress counter shows how many have been sent.

**Which rows a CSV invite skips:** On the review step, Clay leaves out invalid email addresses, duplicates, people who are already in your workspace, your own email, and any email that isn't on your own email domain. A summary line shows how many rows were skipped and why.

**CSV invites only work for your own email domain.** For example, if your email is on `@acme.com`, a CSV upload only invites `@acme.com` addresses. To invite people on other domains (such as contractors or a second company domain), invite them individually from the `Invite` tab.

**If sending stops partway through:** Clay stops at the failed batch and shows a `Retry` button with the number of invites still to send — click it to send the rest. If you close the window while invites are sending, the remaining invites are not sent and Clay shows how many were invited (for example, "Invited 30 of 100. The rest were not sent."). You can re-upload the same file — people who were already invited are skipped as existing members.

### Grant budget access when inviting members

You can enter up to 15 email addresses at a time on the **Invite** tab. If your workspace has credit budgets and you can manage credit controls, use the **Budgets** dropdown in each invitee's row to grant access to one or more restricted budgets. If you also add the invitee to a group from the **Groups** dropdown, budgets they inherit appear selected and show the group name.

**None available** means there are no restricted budgets to choose from. Budgets open to everyone are already available to workspace members. To offer a restricted budget, create one in `Settings` → `Budgets` with **Specific people and groups** access, then reopen the invite. The invitee gets access when they join. Assign their workbooks and workflows separately.

In a workspace with credit budgets, admins can review budget access in the **Budgets** column on `Settings` → `Team` → **Members**. Hover over the budget count to see the names. **None assigned** means the member has access to no budgets. To update an existing member's access, edit the budget in `Settings` → `Budgets`.

### **Change a team member's role**

To update a member's role:

-   Go to `Settings` → `Team`.
-   Find the member's name and use the dropdown menu next to their name to select the desired role.
-   Changes are applied immediately.

### **Remove a team member**

To remove a member from your workspace:

-   Go to `Settings` → `Team`.
-   Find the member you wish to remove.
-   Click the `…` (three-dot) menu at the end of their row.
-   Select `Remove member`.
-   Confirm the removal by clicking `Remove` in the dialog that appears.

**What happens when you remove a member:**

-   All tables, workbooks, and groups owned by the removed member are automatically transferred to the longest-tenured admin in the workspace (the admin whose admin role was granted earliest).
-   You cannot remove the last admin from a workspace — at least one admin must remain at all times.
-   Access is revoked immediately. If the removed member has an active browser session open, they are not logged out of the current page right away — but their workspace permissions are invalidated instantly, so any new action, page refresh, or navigation will return an access-denied error.

## Move your team to a new email domain

`Settings` → `Team` has no option for changing members’ login emails, either individually or in bulk. Plan the move while teammates can still access their old inboxes. Keep at least one active admin on the original workspace throughout the move.

1.  If `Change sign-in` is available on the admin’s `Settings` → `Account` → `Security` tab, have them [change their Clay login email](./workspace-administration-documentation.md#change-your-account-email-address) and confirm they can still open `Settings` → `Team` in the original workspace. For an organization that uses SSO or SCIM, coordinate the change with your identity provider admin and Clay support. See [Account emails in SCIM provisioning](./scim-provisioning.md#account-emails).
2.  Have teammates with eligible accounts use the same sign-in change while they can verify both addresses. This keeps their existing Clay accounts. If `Change sign-in` is unavailable or a teammate has lost access to their old inbox, contact Clay support for help keeping the existing account. To use a separate account, a workspace admin can [invite the new address](#add-workspace-members) to the original workspace, including if the teammate has already signed in to a personal workspace. Assign the intended role and have them accept the invite while signed in with the invited address.
3.  If you added a separate account, verify its workspace access and review any resources or integrations tied to the old account before removing the old membership. Removal can reassign resources to a workspace admin. See [what happens when you remove a member](#remove-a-team-member).

If no admin can get into the original workspace, [contact Clay support](https://www.clay.com/contact) for help recovering access or managing the original workspace's [subscription](./plans-and-billing.md#cancel-your-plan). Include the original workspace name or ID if you know it.

## Transfer ownership of a workbook or standalone table

In an Enterprise workspace with `Access permissions` available, workspace admins can transfer ownership of any workbook or standalone table. The current owner can also transfer it. The new owner must already be a workspace member.

1.  Open the settings panel. For a workbook, open **Workbook Overview** at the bottom left and click `Workbook settings`. For a standalone table, open `Table settings`.
2.  Under `Access permissions`, use the menu for the current `Edit access` setting:
    -   **Admins and editors in this workspace.** Open the menu on the `Owner` row, select `Transfer ownership`, choose a workspace member, then click `Transfer ownership` in the dialog.
    -   **Admins and invited collaborators only.** Open the menu on the new owner's collaborator row and select `Transfer ownership`. If the person is missing, add them as an individual collaborator first. The previous owner stays on as an Editor collaborator.
3.  Click `Save changes`. The panel shows who will become the owner while the transfer is pending. After saving, the new owner appears on the `Owner` row.

Transferring a workbook also transfers the tables inside it. Manual transfers apply to one workbook or standalone table at a time. When you remove a member, Clay automatically reassigns their resources as described in [Remove a team member](#remove-a-team-member).

## Edit access levels in a workbook _(Enterprise only)_

**Note:** Workbook-level access restriction is available on Enterprise plan workspaces only. Non-Enterprise workspaces do not have the `Edit access` settings shown below.

Workspace admins and workbook owners can manage who can edit a workbook.

1.  Open **Workbook Overview** at the bottom left of the workbook and click `Workbook settings`.
2.  Under `Access permissions` → `Edit access`, select one of these access levels:
    -   **Admins and editors in this workspace** gives all workspace admins and editors edit access.
    -   **Admins and invited collaborators only** gives admins, the owner, and the collaborators you add edit access.
3.  For `Admins and invited collaborators only`, click `Add collaborators`. Select one or more workspace members or, if enabled in your workspace, user groups. The picker filters out members and groups listed individually as collaborators and the workbook owner. Click `Add collaborators` in the dialog.
4.  Click `Save changes` in workbook settings.

If someone has yet to join the workspace, [invite them to the workspace](#add-workspace-members) first.

**These settings control edit access only, not visibility.** All workspace members can see every workbook once they are invited to the workspace — there is no way to hide specific workbooks from specific users. If your goal is to prevent certain users from seeing a workbook entirely, that is not currently supported in Clay.

### Manage workbook edit access for teams or folders

Edit access is set one workbook at a time. Workbooks don't inherit folder permissions. When you create or move a workbook into a folder, set its edit access separately.

In an Enterprise workspace with user groups enabled, [create a user group](https://university.clay.com/docs/user-groups) for each team. In each workbook you want the team to edit, set `Edit access` to `Admins and invited collaborators only` and add the group as a collaborator. Group membership changes also update access to the workbooks shared with that group. To grant access to an individual Viewer, add them directly as a collaborator.

An admin or editor can create a workbook and add a Viewer who needs a place to build. The Viewer can then edit that workbook and create tables inside it.

If [trusted domain access](https://university.clay.com/docs/trusted-domain-access) is enabled in your Enterprise workspace, an admin can choose Viewer as the default role for people who join through an allowed domain. For direct invitations, the inviter chooses the role.

## Related access controls

Beyond roles, workspace admins have additional tools to control what users can do:

**User groups** _(Enterprise, currently in beta)_

Group workspace members (for example, by team) to manage access at scale. Granting a group access to a connection or workbook instantly gives every group member that access — no need to add people one by one. See [User groups](https://university.clay.com/docs/user-groups).

**Connection restrictions** _(Enterprise, currently in beta)_

Restrict which users or groups can configure workflows using specific integrations (for example, limit who can build with your Salesforce or Google Sheets connection). Admins can also require approval before any member adds a new connection to the workspace. See [Access settings for connections](https://university.clay.com/docs/access-settings-for-connections).

**IP access restrictions** _(Enterprise)_

Restrict which IP addresses can connect to the workspace — control browser sessions and API/MCP access independently using named allowlists. See [IP access restrictions](https://university.clay.com/docs/ip-access-restrictions).

**Credit spend limits** _(Enterprise)_

Set workbook-level credit caps to prevent overspending. Admins can configure a workspace default limit that automatically applies to all new workbooks. For members accessing Clay through AI tools (Claude, ChatGPT, or Glean) via the MCP integration, admins can also set per-user credit limits. See [Credit spend limits FAQ](https://university.clay.com/docs/credit-spend-limits-faq) and [MCP settings](https://university.clay.com/docs/mcp-settings).

**Credit budgets** _(Enterprise)_

Create named credit spending pools and assign them to users or groups, so spend can be tracked and governed by team or cost center. Workbooks are assigned to a budget, and any Data Credits they consume count against that budget's limit. Access via `Settings` → `Budgets`. See [Credit budgets](credit-budgets.md).

**Audiences**

Admins and Editors can create and edit Audience segments and create enrichment workflows. Viewers have read-only access. Managing data sources and Salesforce exports requires Admin access. See [Audiences roles and permissions](https://university.clay.com/docs/audiences#roles-and-permissions) for the permission table and [Adding enrichments](https://university.clay.com/docs/audiences#adding-enrichments) for workflow setup.
