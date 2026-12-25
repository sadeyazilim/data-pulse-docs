# Domains and users

A domain is a workspace for one business area. People only see the domains they are assigned to. This page shows how to create domains and assign users.

## Prerequisites

- Any signed-in user can create, edit and delete domains.
- The **Admin** role is needed to assign users to a domain or remove them.

## Create a domain

1. Open **System → Domains** and click <span class="ui">New Domain</span>.
2. **Domain Name** — required and unique, for example `Finance`.
3. **Description** — optional.
4. Click <span class="ui">Save</span>.

If the name is already used, you see **Domain already exists**.

## Find a domain

- **Search domains...** — matches the name or description.
- Each card shows the name, an **Active** chip, the description, and the **Created** and **Last Updated** dates.

## Assign a user to a domain

1. On the domain card, click **Assign User** (person with +).
2. The **Assigned users** list shows who already has access, with their role.
3. **User** — search for the person (**Search users...**).
4. **Role** — optional; the person's role in this domain, for example `DOMAIN_OWNER` or `DOMAIN_MEMBER`.
5. Click <span class="ui">Assign</span>.

The person can then select the domain under **Context Domain**.

To remove access, click the red **Unassign** button next to the person in **Assigned users**. This takes effect immediately, without a confirmation.

!!! info "Users who are not listed"
    People appear in Data Pulse after they sign in for the first time. Ask them to sign in once, then assign them.

## Edit or delete a domain

- **Edit** (pencil) — change the name or description.
- **Delete** (bin) — removes the domain after confirmation. **This cannot be undone.** All user assignments of the domain are removed with it.

!!! warning
    Delete a domain only when it no longer holds data sources, suites or jobs that people need.

## Troubleshooting

| Message | What to do |
|---|---|
| **User already assigned to this domain** | The person already has access. |
| **Missing required roles: ['Admin']** | Only administrators can assign users. |

## Related pages

- [Roles and permissions](../reference/roles.md)
- [Signing in and finding your way](../getting-started/signing-in.md#choose-your-context-domain)
