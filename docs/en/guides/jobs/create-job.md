# Create a job and assign suites

A job is a group of suites that run together. This page shows how to create a job, assign suites to it, and switch the job or individual suites on and off.

## Prerequisites

- The **Admin** role to create, change or delete jobs and assignments. Any user can view them.
- The correct domain selected under **Context Domain**. The job is created in that domain.
- At least one suite with rules, or the details to create one. See [Create a suite](../create-suite.md).

## Create a job

1. Open **Management → Jobs** and click <span class="ui">New Job</span>.
2. **Job Name** — required, and unique across the platform. Example: `CRM daily checks`.
3. **Description** — optional.
4. Click <span class="ui">Save</span>.

The new job appears as a card on the **Jobs** page. Click it to open **Job Detail**.

!!! note "Job names must be unique"
    If the name is already used, saving fails with **DQ Job already exists**. Choose another name.

## The Jobs page

| Element | What it does |
|---|---|
| **Search jobs...** | Matches the name or description. |
| **All Status / Active** | By default only **Active** jobs are shown. Choose **All Status** to also see inactive ones. |
| <span class="ui">New Job</span> | Creates a job. |
| Job card | Click to open **Job Detail**. **Edit** and **Delete** are on the card. Inactive jobs are greyed out. |

Your search and filters are kept in the page address, so the browser's Back button and shared links keep them.

## The Job Detail page

The header shows the job name, an **Active** or **Inactive** chip, and these buttons:

| Button | What it does |
|---|---|
| Switch (**Activate** / **Deactivate**) | Turns the job on or off immediately. |
| **Run** (▶) | Starts the job now. See [Run a job now](run-job.md). |
| **View Run History** | Opens the run history of this job. See [Review run results](review-results.md). |
| **Audit Trail** | Shows the job's change history for the past 90 days. |
| **Edit** | Changes the name, description and status. |
| **Delete** | Deletes the job after confirmation. **This cannot be undone.** |

Below the header are three sections: **Associated Suites**, **Schedules** and **Notification Rules**.

!!! info "Inactive jobs"
    When a job is inactive, its page is greyed out, all sections are read-only, the **Run** button is disabled and its schedules do not fire. Activate the job to change it or run it.

## Assign existing suites

1. In **Associated Suites**, click <span class="ui">Add Existing Suite</span>.
2. Search with **Search suites...** (name, table or source). Click **Load more** to see more suites.
3. Tick the suites you want. Only active suites that are not yet in this job are listed.
4. Click <span class="ui">Assign Selected (n)</span>.

## Create a new suite inside the job

1. In **Associated Suites**, click <span class="ui">New Suite</span>.
2. Fill in the suite form (see [Create a suite](../create-suite.md)).
3. Keep **Assign to this job after creating** ticked.
4. Click <span class="ui">Save</span>.

## The suite card in a job

Each assigned suite shows its name, **Priority**, description, data source and target table, plus:

| Control | What it does |
|---|---|
| Switch (**Enable / Disable this suite for this job**) | Skips the suite in **this job only**, without removing it. A **Disabled for this job** chip appears. Other jobs using the suite are not affected. |
| **Unassign** | Removes the suite from the job. The suite itself is kept and can be assigned again. |
| **Rules** | Lists the suite's rules, with their version and priority. You can add or edit rules from here. |

When the job runs, only **active** suites with an **enabled** assignment, and only their **active** rules, are checked.

## Edit, deactivate or delete a job

- **Edit** — change the name or description; in edit mode you can also set **Active / Inactive**.
- **Deactivate** — use the switch in the Job Detail header. The job keeps its suites, schedules and notification rules.
- **Delete** — removes the job. Its suites are not deleted.

## Related pages

- [Schedule a job](schedule-job.md)
- [Set up notification rules](../notifications/notification-rules.md)
- [Run a job now](run-job.md)
