# Create a suite

A suite is a set of rules for one table. This page shows how to create, find, edit and delete suites.

## Prerequisites

- The **Admin** role to create, edit or delete suites. Any user can view them.
- A data source in the current domain whose tables have been loaded. See [Connect a data source](connect-data-source.md).

## Create a suite

1. Open **Management → Suites** and click <span class="ui">New Suite</span>.
2. **Source connection** — select the connection. The list shows the connections of the current **Context Domain**.
3. **Target Table** — select the table, shown as `schema.table`. The list is available once a connection is chosen.
4. **Suite Name** — filled in with the table name; change it if you like (up to 100 characters).
5. **Description** — optional; explain what the suite protects.
6. **Priority** — 1 (low) to 10 (high); default 5. Values outside 1–10 are corrected automatically.
7. Click <span class="ui">Save</span>.

The suite is created in the current domain. Next, open it and [add rules](add-rules.md).

!!! tip "Create a suite from a job"
    On a job's **Job Detail** page, **Associated Suites → New Suite** opens the same form with an extra option, **Assign to this job after creating**. See [Create a job and assign suites](jobs/create-job.md).

## Find a suite

The **Suites** page shows suites as cards, highest priority first. Use the filters at the top:

| Filter | What it does |
|---|---|
| **Search suites...** | Matches the name or description. |
| **All Sources** | Shows suites of one data source. Type at least 2 characters to search. |
| **All Tables** | Shows suites of one table. Available after you choose a source. |
| **All Priorities** | **High (8-10)**, **Medium (4-7)** or **Low (1-3)**. |

**Reset filters** clears them. Inactive suites are shown greyed out.

Your filters are kept in the page address. When you open a suite and come back with the browser's Back button, the list shows the same filters and page, and a copied link opens the list with the same filters.

## The Suite Detail page

Click a suite card to open **Suite Detail**.

- **Header** — suite name, **Priority** chip, and the **Audit Trail**, **Edit** and **Delete** buttons.
- **Data Source**, **Target Table**, **Created** — summary cards.
- **Rules** — the rules of this suite. See [Add rules to a suite](add-rules.md).
- **Associated Jobs** — the jobs this suite belongs to. Click a job name (**Go to job**) to open it. A **Disabled for this job** chip means the suite is switched off in that job; an **Inactive** chip means the job itself is inactive.

If the suite is not assigned to any job, you see **This suite is not assigned to any job**. Suites only run as part of a job; assign it from the job's page.

## Edit or delete a suite

- **Edit** (pencil on the card or on Suite Detail) opens the same form as **New Suite**. If you change **Source connection**, choose the **Target Table** again. The new database must be able to run every rule in the suite, inactive rules included.
- **Delete** (bin) asks for confirmation. **This cannot be undone.**

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Source connection** says **Select a domain first** | Choose a domain under **Context Domain**. |
| **Target Table** is empty | Refresh the connection's metadata on **Data Sources**. |
| **Request validation failed.** when saving | Choose both a **Source connection** and a **Target Table**. |
| **Source connection cannot run the suite's rules; remove them before changing the source: ...** | The new database cannot run the rules named in the message. Delete those rules from the suite, then change the source connection. |

## Related pages

- [Add rules to a suite](add-rules.md)
- [Create a job and assign suites](jobs/create-job.md)
