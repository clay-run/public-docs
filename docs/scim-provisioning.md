---
title: Set up SCIM provisioning in Clay
description: SCIM provisioning syncs Clay workspace membership, roles, and user
  groups with your identity provider through the WorkOS Admin Portal.
last_synced: 2026-12-03T20:44:32.982Z
---

# Set up SCIM provisioning in Clay

Keep your Clay workspace membership and roles in sync with your identity provider.

SCIM provisioning lets you add and remove Clay workspace members and set their roles from your identity provider (IdP). You set up the connection in the WorkOS Admin Portal, the tool Clay uses to connect directories, which carries step-by-step instructions for each provider.

**Note:** SCIM provisioning is available on all Enterprise plans. Workspace admins can set it up themselves in `Settings` → `Workspace` → `SCIM provisioning` — you don't need to contact the Clay team to turn it on.

## Before you begin

Before you open the portal, make sure you have:

-   **Admin access.** The `Admin` role in Clay, plus permission to configure provisioning in your identity provider.
-   **A role mapping planned.** Decide which people and groups to assign to Clay, and which Clay role each group should map to. Include at least one user mapped to `Admin`, so the workspace keeps an administrator.
-   **One SCIM connection per workspace.** Each workspace supports a single connection, so set one up separately for every workspace you manage.

Single sign-on and domain verification aren't required to set up SCIM provisioning. They're only needed if you want to update users' email addresses through SCIM, which **Account emails** below covers.

**Note:** Turning on SCIM provisioning doesn't remove members who aren't assigned in your identity provider. They stay in the workspace and remain manually managed. Existing members you do assign become managed through SCIM, and their roles update to match your group mappings.

## How provisioning works

### Roles

Your identity provider's groups decide each member's workspace role. You map each group to a Clay role in the WorkOS Admin Portal, and all four Clay roles are available.

| Role | What it allows |
| --- | --- |
| Admin | Can edit workspace resources and manage users. |
| Editor | Can edit workspace resources. |
| Viewer | Can view workspace resources, but cannot edit them unless explicitly granted access. |
| Sales Rep | Can use MCP and authorize Clay Sequencer, with no other feature access. |

Users without a mapped role get the `Editor` role. To change the default role, contact the Clay team.

### User groups

Groups you push from your identity provider also sync to Clay as SCIM-managed [user groups](https://university.clay.com/docs/user-groups), with group names and membership kept up to date automatically. You can share these user groups with workbooks, connections, and credit budgets, and members added to a group in your identity provider automatically inherit that access in Clay. In Clay, admins can edit a SCIM-managed user group's description, but its name and members are managed in your identity provider.

### What syncs to Clay

Here's what each change in your identity provider does in Clay.

| In your IdP | In Clay |
| --- | --- |
| Assign a user whose email matches an existing Clay account | The user is added to the workspace with their mapped role, and Clay emails them a link to the workspace. |
| Assign a user who doesn't have a Clay account | Clay creates a pending invite for that email and emails the user an invite link. The user joins the workspace as soon as they sign up for Clay with that email. |
| Unassign or deactivate a user | The user is removed from the workspace. Their Clay account isn't deleted. |
| Change a user's name | Not synced. Members can update their own name in Clay Account settings. |
| Change a user's email | See Account emails below. |
| Push a group | Clay creates a SCIM-managed user group with the same name. If the group name is longer than 128 characters, the Clay user group uses its first 128 characters. |
| Rename a group | The user group's name updates to match, up to the first 128 characters. |
| Add or remove a user in a group | The user is added to or removed from the user group, gaining or losing the access granted through it. |
| Delete a group | The user group is deleted from Clay. |

**Note:** SCIM provisioning doesn't send an invite email to people who are already members of the workspace or who already have a pending invite to it, such as one you sent manually. If you change the email of an assigned person who hasn't signed up for Clay yet, Clay moves their pending invite to the new address and emails an invite link there.

## Set up SCIM provisioning

1.  Go to `Settings` → `Workspace` → `SCIM provisioning` and select `Set up SCIM`. The WorkOS Admin Portal opens.

    ![The SCIM provisioning section in Clay workspace settings, with the Set up SCIM button](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1e28a724359924319b_6acfa8e4cccad0c1492bf413_scim-provisioning-settings-section.png)

2.  In the portal, select your identity provider.

    ![Selecting an identity provider in the WorkOS Admin Portal](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1f28a72435992431ac_6acfa8e4cccad0c1492bf460_scim-select-identity-provider.png)

3.  Follow the portal's instructions for that provider to connect your identity provider, assign users and groups to Clay, map groups to Clay workspace roles, and start syncing.

**Note:** Make sure every user you assign has an email address in your identity provider. Clay can't provision a user without one.

## Example: Okta setup

Okta is one of the identity providers the portal supports, and its guide walks you through the steps below.

1.  **Create the Okta application.** Add the `SCIM 2.0 Test App (OAuth Bearer Token)` from the Okta App Catalog. If you already have an Okta app for Clay, select `Use existing application` to add SCIM provisioning to it.

    ![Creating the Okta application for SCIM provisioning](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1e28a72435992431a1_6acfa8e447299baa50c28ddf_scim-okta-create-application.png)

2.  **Configure the API integration.** On the app's `Provisioning` tab, enable API integration and paste the endpoint and bearer token from the portal.
3.  **Configure provisioning actions.** Under `To App`, enable `Create Users`, `Update User Attributes`, and `Deactivate Users`.
4.  **Assign people and groups.** Assign the people or groups who should have access to the workspace.
5.  **Push groups.** On the `Push Groups` tab, push the groups you want to map to Clay roles. Pushed groups also sync to Clay as SCIM-managed user groups.
6.  **Map groups to roles.** In the portal, choose a Clay role for each pushed group.

    ![Mapping identity provider groups to Clay workspace roles in the WorkOS Admin Portal](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1f28a72435992431a9_6acfa8e5937082fd7209fe8e_scim-map-groups-to-roles.png)

7.  **Test the directory connection.** Confirm the portal shows the connection as linked.

## Check workspace access

After you finish the portal steps:

1.  Return to `Settings` → `Workspace` → `SCIM provisioning` and confirm the status is `Connected`.

    ![The SCIM provisioning section showing a Connected status badge](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1e28a724359924319e_6acfa8e5b42a024048470043_scim-connected-status.png)

2.  Open `Settings` → `Team` and confirm assigned users appear with the expected roles. Users without a Clay account appear as pending invites until they sign up.
3.  Once these look correct, assign the remaining people or groups in your identity provider.

The connection card shows the connection's status — `Connected`, `Validating`, `Invalid credentials`, `Not connected`, or `Disconnecting` — along with how many users and groups are syncing and when the last sync ran.

The button beside it follows that status: `Set up SCIM` before any connection exists, `Manage` while the connection is connected, validating, or showing `Invalid credentials`, and `Reconnect` if it isn't connected or is disconnecting.

Sync time depends on your identity provider and the size of your directory.

If a member appears as `Editor` when you expected another role, confirm that the member is assigned to Clay in your identity provider and belongs to the expected group. In the WorkOS Admin Portal, check that the group is mapped to the intended Clay role. Once the directory changes have synced, refresh `Settings` > `Team` and check the member's role again. If the role still differs, contact Clay Support.

## Manage members and roles

After setup, manage SCIM-provisioned memberships in your identity provider. To change group-to-role mappings, open `Settings` → `Workspace` → `SCIM provisioning` → `Manage`, which opens the WorkOS Admin Portal, and update them under `Role assignment` → `Configure role assignment`.

![Updating group-to-role mappings under Role assignment in the WorkOS Admin Portal](https://cdn.prod.website-files.com/687e604972375496b891fe58/6acfab1e28a72435992431a4_6acfa8e6076fd8c2eabc87ef_scim-configure-role-assignment.png)

**Note: SCIM-managed members are managed in your identity provider.** You can't change their role or remove them from the workspace in Clay. Members added outside of SCIM can still be managed directly in Clay.

When a user is deprovisioned through SCIM, the workbooks, workflows, and other resources they created stay in the workspace.

If a user leaves a role-mapped group but remains assigned to Clay in your identity provider, their workspace membership can remain active. To remove their workspace access, unassign or deactivate the user in your identity provider and verify the change after syncing.

## Account emails

Clay initially matches an assigned person to a Clay account by email. Once linked, their workspace membership stays attached to that account. Changing their email in your identity provider doesn't change the user's email in Clay, move the membership to another Clay account, or merge accounts.

To update users' email addresses through SCIM, you need single sign-on configured and verified ownership of the email domains. Contact the Clay team to set this up.

**Note:** Once your SAML connection is active, anyone who signs in with an email on a verified domain goes through single sign-on. Google sign-in, password login and password resets stop working for those addresses, including reset links sent before the connection went live.

## Disconnect SCIM provisioning

**Note:** Disconnecting SCIM provisioning doesn't revoke access. Existing members stay in the workspace and become manually managed, so remove their workspace memberships separately if they should no longer have access.

1.  Open `Settings` → `Workspace` → `SCIM provisioning` → `Manage`.
2.  In the WorkOS Admin Portal, find `Delete directory` in the `Danger zone`.
3.  Enter `DELETE DIRECTORY` when prompted and follow any provider-specific cleanup instructions.
4.  Return to Clay and review the remaining workspace memberships on `Settings` → `Team`.

This deletes the WorkOS connection and its configuration. You can set up SCIM provisioning again at any time.

## Troubleshooting

-   **The setup portal doesn't open, or the link has expired:** Allow pop-ups for Clay. The portal's setup links expire after five minutes, so select `Set up SCIM` or `Manage` again for a fresh one.
