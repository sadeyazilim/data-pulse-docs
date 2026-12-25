# Run a job now

You can start a job at any time, without waiting for its schedule — for example after fixing data, or to try out new rules.

## Prerequisites

- The **Admin** role.
- An **active** job with at least one enabled suite.

## Steps

1. Open the job (**Management → Jobs**, then click the job card).
2. Click the **Run** button (▶) in the header.
3. Confirm with <span class="ui">Run</span> in the **Are you sure you want to run this job now?** dialog.
4. You see **Job run started**. Stay on the page to follow the run.
5. When the run ends you see one of these messages:
    - **Job run completed successfully** — the run ended with status **Success**.
    - **Job run failed** — the run ended with any other status (for example **Failed**, **Partial Failed**, **Error** or **Timeout**). Open the run to see why.

The run is recorded with the trigger type **Manual**.

## Good to know

- **One run at a time.** If the job is already running (by schedule or by someone else), you see **A run is already in progress for this job**. Wait for that run to finish.
- **Leaving the page is fine.** The run continues. Find the result in [Job History](review-results.md).
- **Maximum run time.** A run that takes longer than the platform's maximum run time is stopped and gets the status **Timeout**.
- **Notifications** are sent for manual runs exactly as for scheduled runs.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The **Run** button is disabled | The job is inactive, or a run is in progress. |
| **Missing required roles: ['Admin']** | Only administrators can start runs. |
| The run ends in **Success** but checks nothing | No active suite or rule is assigned. Check the suite switches and rule status. |

## Related pages

- [Review run results](review-results.md)
- [Run and result statuses](../../reference/statuses.md)
