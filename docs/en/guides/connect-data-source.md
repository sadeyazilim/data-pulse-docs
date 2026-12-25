# Connect a data source

A data source is a saved connection to one of your databases. This page shows how to add one, test it, and load its tables and columns so you can build suites on it.

## Prerequisites

- The **Admin** role to create, edit or delete connections. Any user can test a connection.
- The correct domain selected under **Context Domain**. The connection is created in that domain.
- Connection details from your database team. Use a database user with **read-only** permissions.

## Supported databases

| Category | Connector |
|---|---|
| RDBMS | PostgreSQL, MySQL, Oracle, SQL Server |
| Data_Warehouse | ClickHouse |

The fields each connector asks for are listed in [Connector types and fields](../reference/connectors.md).

## The Data Sources page

Open **System → Data Sources**. The page lists the connections of the current domain.

- **Filter by connector type** — show only one connector, for example PostgreSQL.
- **Search by connection name...** — find a connection by name.
- <span class="ui">Refresh</span> — reload the list.
- <span class="ui">New Connection</span> — add a connection.

Each row shows the **Name**, the **Connector Definition** and the **Type** (category), plus these actions:

| Action | What it does |
|---|---|
| **Audit Trail** (clock icon) | Shows the change history of the connection for the past 90 days. |
| **Refresh Metadata** (database icon) | Reloads the list of tables and columns. |
| **Edit** (pencil) | Changes the connection. |
| **Delete** (bin) | Removes the connection. |

## Add a connection

1. Click <span class="ui">New Connection</span>. The **Source Connections** dialog opens.
2. Select the **Source Categories**: `RDBMS` or `Data_Warehouse`.
3. Select the **Source Connector Definitions**, for example `PostgreSQL`. The form below changes to match the connector.
4. Enter a **Name** that people will recognise, for example `CRM production`.
5. Fill in the connection fields. Fields marked with **\*** are required; the text under a field explains it.
6. Under **SSL/TLS**, choose the encryption setting your database team recommends.
7. Under **CREDENTIALS**, enter the user name and password.
8. Click <span class="ui">Test Connection</span> and wait for the result (see below).
9. Click <span class="ui">Create</span>.

After you save, you see **Saved successfully.** and Data Pulse starts reading the table list straight away.

!!! tip "Changing the connector clears the form"
    If you change the connector after filling in the fields, the connection and credential fields are cleared. Choose the connector first.

## Test a connection

<span class="ui">Test Connection</span> tries to connect with exactly what is in the form. It does not save anything.

- While the test runs, the button reads **Testing...**. A test gives up after 30 seconds.
- On success: **Connection successful! — Server Version: …**
- On failure: **Connection failed. — *message* [*CODE*]**

| Code | Meaning | What to check |
|---|---|---|
| `TIMEOUT` | The database did not answer in time. | Host, port, firewall, VPN. |
| `UNREACHABLE_HOST` | The host could not be reached or refused the connection. | Host name and port. |
| `AUTH_FAILED` | The user name or password was rejected. | Credentials. |
| `DATABASE_NOT_FOUND` | The database does not exist. | Database name. |
| `SSL_ERROR` | The encryption settings do not match the server. | SSL/TLS options. |
| `CONNECTION_ERROR`, `DATABASE_ERROR`, `UNKNOWN_ERROR` | Another problem; the message gives details. | Message text. |

## Edit or delete a connection

- **Edit**: click the pencil, change the fields and click <span class="ui">Update</span>. Leave the credential fields empty to keep the saved credentials, or fill them in to replace them.
- **Delete**: click the bin and confirm. This cannot be undone.

## Refresh metadata

Data Pulse keeps a list of the tables and columns of each connection. The **Target Table** and column pickers in suites and rules use this list. Refresh it when tables or columns are added, renamed or removed in your database.

1. On **Data Sources**, click **Refresh Metadata** in the connection's row.
2. A spinner shows while the refresh runs.
3. When it finishes, the icon turns into a green tick and a message summarises the changes, for example: **Metadata sync completed — tables added: 3, columns added: 25**. If nothing changed: **Metadata sync completed — no changes detected**.

Refreshing requires the **Admin** or **DomainManager** role. The table lists are also refreshed automatically every night.

| Message | Meaning |
|---|---|
| **Metadata sync skipped — another sync is already running.** | Someone else started a refresh for this connection. Wait and check again. |
| **Metadata sync failed.** (red ✗) | The refresh did not complete. Test the connection; if credentials have changed, edit the connection and enter them again. Then click **Refresh Metadata** again. |

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Missing required roles: ['Admin']** when saving | Only administrators can create or change connections. |
| The connection is not in the suite form | Check that the right **Context Domain** is selected. |
| A new table does not appear in **Target Table** | Click **Refresh Metadata** for the connection. |

## Related pages

- [Connector types and fields](../reference/connectors.md)
- [Create a suite](create-suite.md)
- [Troubleshooting](../help/troubleshooting.md)
