# Roles and permissions

What you can do in Data Pulse depends on your role. Roles come from your corporate account; ask your administrator if you need a different role.

| Role | Summary |
|---|---|
| **User** (any signed-in person) | Views everything in their domains and receives notifications. |
| **DomainManager** | Like User, and can refresh table lists and manage notification rules and templates. |
| **Admin** | Can create and change everything. |

If your role does not allow an action, you see a message such as **Missing required roles: ['Admin']** when you try it.

## What each role can do

| Action | User | DomainManager | Admin |
|---|:---:|:---:|:---:|
| View dashboard, reports and health pulse | ✔ | ✔ | ✔ |
| View jobs, suites, rules, schedules and the Rules Library | ✔ | ✔ | ✔ |
| View run history and run details | ✔ | ✔ | ✔ |
| View data sources; **Test Connection** | ✔ | ✔ | ✔ |
| Read and dismiss own notifications | ✔ | ✔ | ✔ |
| Create, edit and delete domains | ✔ | ✔ | ✔ |
| **Refresh Metadata** of a data source | | ✔ | ✔ |
| Create, edit and delete notification rules | | ✔ | ✔ |
| Manage notification templates | | ✔ | ✔ |
| Create, edit and delete data source connections | | | ✔ |
| Create, edit and delete suites and rules | | | ✔ |
| Create, edit, activate and delete jobs; assign suites | | | ✔ |
| Create and change schedules | | | ✔ |
| **Run** a job | | | ✔ |
| Assign users to domains | | | ✔ |
| View **Audit Logs** and **Audit Trail** | | | ✔ |
| Change **Settings** and **System Scheduled Tasks** | | | ✔ |

## Domains

Independently of the role, you only see the data of domains you are assigned to. The role shown under your name in the header is your role in the selected domain. The **Activity Log** tab of the audit log also requires that you are assigned to the domain.

## Related pages

- [Domains and users](../administration/domains-and-users.md)
- [Signing in and finding your way](../getting-started/signing-in.md)
