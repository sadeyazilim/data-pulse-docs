# Your first quality check

This page walks you through a complete quality check: connecting a database, describing what correct data looks like, running the check and reading the result. The example checks a `customers` table and makes sure every customer has an email address and a valid birth year.

## Prerequisites

- You can sign in to Data Pulse and you have the **Admin** role. (Other roles can follow along and read the results, but cannot create items.)
- You are assigned to the domain you want to work in, and it is selected under **Context Domain**.
- You know the connection details of the database: host, port, database name, and a user name and password with **read-only** access.

## Steps

### 1. Connect the database

1. In the left menu, open **System → Data Sources**.
2. Click <span class="ui">New Connection</span>.
3. Choose the **Source Categories** (for example `RDBMS`) and the **Source Connector Definitions** (for example `PostgreSQL`).
4. Enter a **Name**, such as `CRM production`, and fill in the connection fields (**Host**, **Port**, **Database**, **Username**, **Password**).
5. Click <span class="ui">Test Connection</span>. Wait for **Connection successful!**
6. Click <span class="ui">Create</span>.

Data Pulse now reads the list of tables and columns. When it finishes, you see **Metadata sync completed** and a green tick in the row. Details: [Connect a data source](../guides/connect-data-source.md).

### 2. Create a suite for the table

1. Open **Management → Suites** and click <span class="ui">New Suite</span>.
2. **Source connection**: select `CRM production`.
3. **Target Table**: select `public.customers`. The **Suite Name** is filled in for you.
4. Set **Priority** to `8` — this table is important.
5. Click <span class="ui">Save</span>.

Details: [Create a suite](../guides/create-suite.md).

### 3. Add two rules

1. Click the new suite card to open **Suite Detail**.
2. Click <span class="ui">Add Rule</span>.
3. **Rule definition**: choose **Column Values Not Null (Built-in)**.
4. **Rule name**: `Email is filled`. **Column Name**: `email`. Leave **Success Threshold** at `1`.
5. Click <span class="ui">Save</span>.
6. Click <span class="ui">Add Rule</span> again and choose **Column Values Between (Built-in)**.
7. **Rule name**: `Birth year is plausible`. **Column Name**: `birth_year`. **Minimum Value**: `1900`. **Maximum Value**: `2026`.
8. Click <span class="ui">Save</span>.

Details: [Add rules to a suite](../guides/add-rules.md).

### 4. Create a job and assign the suite

1. Open **Management → Jobs** and click <span class="ui">New Job</span>.
2. **Job Name**: `CRM daily checks`. Click <span class="ui">Save</span>.
3. Click the job card to open **Job Detail**.
4. In **Associated Suites**, click <span class="ui">Add Existing Suite</span>, tick the `customers` suite and click <span class="ui">Assign Selected (1)</span>.

Details: [Create a job and assign suites](../guides/jobs/create-job.md).

### 5. Run the job

1. On **Job Detail**, click the **Run** button (▶).
2. Confirm with <span class="ui">Run</span>.
3. You see **Job run started**, and when it finishes, **Job run completed successfully** or **Job run failed**.

To run it automatically every morning, add a schedule in the **Schedules** section. See [Schedule a job](../guides/jobs/schedule-job.md).

### 6. Read the result

1. On **Job Detail**, click **View Run History**, or open **Data Monitoring → Job History** and click the job.
2. In **Execution History**, click the newest row. The **Run Detail** panel opens.
3. Click the `customers` suite to see its **Rule Results**.

## Example result

=== "Rule passed"

    ![A passed rule card](../assets/screenshots/rule-passed.png)

    Every row had an email address.

=== "Rule failed"

    ![A failed rule card with the failed rows sample open](../assets/screenshots/rule-failed.png)

    60 of the checked rows (6.00%) had no email address. **Show Detail** lists a sample of those rows; here each sampled value is `null`.

=== "Rule error"

    ![A rule card with an error](../assets/screenshots/rule-error.png)

    The check could not be completed: the rule points to a column, `customer_no`, that the table does not have. This says nothing about the data; fix the cause and run again.

## Reading the result

- **Status** of the run shows the overall outcome. <span class="chip chip--ok">Success</span> means every rule passed. <span class="chip chip--warn">Partial Failed</span> means some rules failed. <span class="chip chip--fail">Error</span> means something technical went wrong. All statuses are listed in [Run and result statuses](../reference/statuses.md).
- **Summary** counts suites and rules: for example `1 Suites · 2 Rules · 1 passed · 1 failed`.
- **Observed** is the value Data Pulse measured, for example the row count or the column average.
- **Unexpected** is the number and share of rows that broke the rule.
- **Failed Rows Sample** (behind **Show Detail**) shows example rows that broke the rule, so you can find them in your database.

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Connection failed. — Authentication failed [AUTH_FAILED]** | Check the user name and password. |
| The **Target Table** list is empty | The table list has not been read yet. On **Data Sources**, click **Refresh Metadata** for the connection. |
| **Missing required roles: ['Admin']** | Your role does not allow this action. Ask an administrator. |
| The **Run** button is disabled | The job is inactive, or a run is in progress. Activate the job or wait. |
| The run status is **Error** | Open the run, find the rule with an **Error Log** and fix the cause (often connection or permission problems). |

More help: [Troubleshooting](../help/troubleshooting.md).

## Related pages

- [Connect a data source](../guides/connect-data-source.md)
- [Add rules to a suite](../guides/add-rules.md)
- [Schedule a job](../guides/jobs/schedule-job.md)
- [Set up notification rules](../guides/notifications/notification-rules.md)
