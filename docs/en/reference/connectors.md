# Connector types and fields

This page lists the fields each connector shows in the **Source Connections** dialog. **\*** marks required fields; defaults are shown in brackets. For the steps, see [Connect a data source](../guides/connect-data-source.md).

!!! tip "Use a read-only database user"
    Data Pulse only reads your data. Ask your database team for a user that can read the tables you want to check and nothing more.

## RDBMS

=== "PostgreSQL"

    | Field | Notes |
    |---|---|
    | **Host** \* | Server name or IP address. |
    | **Port** | [5432] |
    | **Database** \* | Database name. |
    | **Schema** | [public] |
    | **SSL Mode** | [SSL Required (Recommended)]. Options: **Disabled** (local/test only), **SSL Required (Recommended)**, **Verify CA Certificate**, **Verify Full Certificate Chain** (most secure). |
    | **Username** \*, **Password** \* | Credentials. |

=== "MySQL"

    | Field | Notes |
    |---|---|
    | **Host** \* | |
    | **Port** | [3306] |
    | **Database** \* | |
    | **Enable SSL/TLS** | [off] |
    | **Verify SSL Certificate** | [on] |
    | **Username** \*, **Password** \* | Credentials. |

=== "Oracle"

    | Field | Notes |
    |---|---|
    | **Host** \* | |
    | **Port** | [1521] |
    | **Service Name** | For example `ORCL`. |
    | **SID** | Alternative to the service name. |
    | **Username** \*, **Password** \* | Credentials. |

=== "SQL Server"

    | Field | Notes |
    |---|---|
    | **Host** \* | |
    | **Port** | [1433] |
    | **Database** \* | |
    | **Encrypt Connection** | [on] |
    | **Trust Server Certificate** | [off] — turn on only for development or test servers. |
    | **Username** \*, **Password** \* | Credentials. |

## Data_Warehouse

=== "ClickHouse"

    | Field | Notes |
    |---|---|
    | **Host** \* | |
    | **Port** | [8123] — 8123 for HTTP, 8443 for HTTPS. |
    | **Database** \* | |
    | **Secure HTTPS/TLS Connection** | [off] |
    | **Verify SSL Certificate** | [on] |
    | **Read-Only Username** \* | The user **must** have a read-only profile in ClickHouse. |
    | **Password** \* | |

## Credentials when editing

Saved credentials are never shown. When you edit a connection, leave the credential fields empty to keep the saved ones, or fill them in to replace them.

## Related pages

- [Connect a data source](../guides/connect-data-source.md)
