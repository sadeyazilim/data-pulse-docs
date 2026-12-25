# Review run results

Every run of a job is kept with the result of each suite and each rule. This page shows how to find a run and read its details, down to sample rows that failed a check.

## Prerequisites

- Any role. Results are shown for the selected **Context Domain**.

## Find the job

1. Open **Data Monitoring → Job History**.
2. Each card shows a job with its **Last run**: start time, duration, status and counters such as `3 Suites · 42 Rules · 40 passed · 2 failed`. A job that has never run shows **No runs yet**.
3. Click the job card.

You can also click **View Run History** on a job's **Job Detail** page.

## The run history page

### Filters

| Filter | What it does |
|---|---|
| **Select job** | The job to show. Inactive jobs are listed greyed out. |
| **Status** | Only runs with this status. |
| **Start date**, **End date** | The period. Defaults to the last 7 days; at most 90 days; the end cannot be in the future. |

**Reset filters** returns to the last 7 days. Your filters are kept in the page address, so the browser's Back button and shared links keep them.

### Charts

- **Run Status Distribution** — a ring chart of the statuses of the listed runs. Click a segment to filter by that status; click again to clear.
- **Run Durations** — run time in seconds for recent runs. Use it to spot runs that are getting slower.

### Execution History

The table lists runs, newest first.

| Column | Shows |
|---|---|
| **Trigger type** | **Scheduled**, **Manual** or **API** |
| **Status** | the run's status — see [Run and result statuses](../../reference/statuses.md) |
| **Started**, **Finished**, **Duration** | timing |
| **Summary** | number of suites and rules, and how many rules **passed**, **failed** or ended in **error** |

**Incomplete summary** means the run was interrupted (for example by a timeout), so the counts may be partial. **No summary** means no counts are available.

Click a row to open **Run Detail**.

## Run Detail

**Run Detail** shows the job, the trigger type, status, start time and summary. If the run had a job-level error, it is shown in red.

Below it, **Suites** lists each suite that ran, with its status, data source and table, the number of rows checked and the duration. Click a suite to open its **Suite Detail**.

## Suite Detail and rule results

**Suite Detail** shows the suite's status, rows checked and duration, any suite-level error, and its **Rule Results**. Click **Back to Run Detail** to return.

Each rule result shows:

| Item | Meaning |
|---|---|
| ✔ / ✖ and status chip | Passed, failed or error. |
| Rule name, rule definition | What was checked. |
| **Observed** | The value Data Pulse measured, for example a row count, a mean or a column type. |
| **Unexpected** | How many rows broke the rule, and their share, for example `37 (1.85%)`. |
| **Error Log** | Why the rule could not be completed. Long messages can be expanded with **Show More**. |
| **Show Detail** | For failed checks: start and finish time, **Result Detail**, and **Failed Rows Sample** — example rows that broke the rule. |
| **View Configuration** | The rule's settings at the time of the run. |

### View the configuration used

Click **View Configuration** on a rule result. The **Rule Configuration** dialog shows:

- the rule name — with **(was: *old name*)** if it has been renamed since,
- **Version: v*N*** — the rule version that ran,
- every setting and its value as it was at that moment. Secret values are masked as `••••••`.

This lets you compare a result with the rule's current settings after someone has changed the rule.

## Audit trail

On the run history page, **Audit Trail** shows the change history of the job, so you can see whether a change to the job explains a change in results.

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Select a domain first** | Choose a domain under **Context Domain**. |
| A run is missing | Widen the dates; the default is the last 7 days. Clear the **Status** filter. |
| **Show Detail** is not shown | Samples exist only for rules that failed their data check, not for errors or passes. |
| The run is **Error** | Open each suite, find rules with an **Error Log** and fix the cause. See [Troubleshooting](../../help/troubleshooting.md). |

## Related pages

- [Run and result statuses](../../reference/statuses.md)
- [Read the dashboard](../monitoring/dashboard.md)
- [Set up notification rules](../notifications/notification-rules.md)
