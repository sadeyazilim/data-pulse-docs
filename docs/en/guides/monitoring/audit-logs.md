# Review audit logs

The audit log records what happened on the platform and who did it: changes to jobs, suites, rules, connections, domains and settings, sign-ins, manual runs and more.

## Prerequisites

- The **Admin** role.
- For the **Activity Log** tab, you must also be assigned to the selected domain.

## Open the audit log

Open **System → Audit Logs**. There are two tabs:

| Tab | Shows |
|---|---|
| **Activity Log** | Events in the domain selected under **Context Domain**, such as a job being created or a rule being changed. |
| **System Events** | Events that do not belong to one domain, such as sign-ins, user and role changes, and settings changes. |

## Filter the events

All filters apply immediately.

| Filter | What it does |
|---|---|
| **All users** | Events by one user. Type at least 2 characters to search. |
| **All event types** | One kind of event, for example *Domain Created* or *Job Triggered Manual*. |
| **All severities** | **Debug**, **Info**, **Warning**, **Critical** or **Security**. |
| **All sources** | Where the event came from: **API**, **Worker**, **Scheduler** or **System**. |
| **From**, **To** | The period. By default, the last 7 days up to the moment you opened the page. |

**Reset filters** returns to the defaults.

## Read an entry

Each entry has a coloured edge for its severity and shows:

- the severity, the event name and the source,
- the user who did it, the item it concerns and the IP address,
- the date and time (hover for the exact time).

Entries with more details have an arrow. Click the entry (or press ++enter++) to expand the details as a list of fields and values.

More entries load as you scroll. Use **Back to top** to return to the top.

## Audit trail of one item

You do not always need the full log. Jobs, suites, rules and data source connections have an **Audit Trail** button that shows the history of that one item.

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Select a domain to view its activity log** | Choose a domain under **Context Domain**. |
| **No audit logs found** | Widen the period or clear filters. If an error message appeared, check that you have the **Admin** role and are assigned to the domain. |

## Related pages

- [Roles and permissions](../../reference/roles.md)
- [Domains and users](../../administration/domains-and-users.md)
