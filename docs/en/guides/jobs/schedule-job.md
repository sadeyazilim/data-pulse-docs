# Schedule a job

A schedule runs a job automatically. A job can have several schedules, for example one every hour during the day and one at night.

## Prerequisites

- The **Admin** role.
- An **active** job with at least one suite. See [Create a job and assign suites](create-job.md).

## Add a schedule

1. Open the job (**Management → Jobs**, then click the job card).
2. Go to the **Schedules** section.
3. Choose the **Trigger interval** and fill in the fields that appear (see below).
4. Set the **Start date**. It is required and defaults to now.
5. Optionally set an **End date (optional)**. It must be after the start date. Leave it empty for no end.
6. Click <span class="ui">Add</span>.

The new schedule appears in the **Previous schedules** table and takes effect within about a minute.

### Trigger interval options

| Trigger interval | Fields | Example |
|---|---|---|
| **Daily** | **Trigger at time** | every day at 07:00 |
| **Weekly** | **Days of week**, **Trigger at time** | Mon–Fri at 07:00 |
| **Monthly** | **Day of month** (one or more), **Trigger at time** | on the 1st and 15th at 06:00 |
| **Yearly** | **Month (1-12)**, **Day of month**, **Trigger at time** | on 31 December at 23:00 |
| **Every minute** | — | every minute |
| **Every N minutes** | **Interval (minutes, 1–59)** | every 15 minutes |
| **Every N hours** | **Interval (hours, 1–23)** | every 6 hours |

Full details, including exactly when the "every N" options fire, are in [Schedule options](../../reference/schedule-options.md).

!!! info "Time zone"
    **Trigger at time** uses the platform's scheduling time zone (Türkiye time, UTC+03:00, unless your administrator tells you otherwise), whatever time zone your computer uses. **Start date** and **End date** are shown in your computer's local time.

!!! tip "Several times a day"
    A job can have several schedules. To run a job at, say, 08:00 and 18:00, add two **Daily** schedules.

## When a schedule fires

A schedule starts the job only when **all** of these are true:

- the schedule is active (its **Status** switch is on),
- the job is active,
- the current time is between the **Start date** and the **End date** (if any).

## The Previous schedules table

| Column | Shows |
|---|---|
| **Trigger interval** | Daily, Weekly, … or *Every 5 minutes*, *Every 6 hours* |
| **Trigger time** | for example `07:00` |
| **Trigger day** | *Every day*, *Mon–Fri*, *Day of month: 1, 15*, *Month 12, Day 31* |
| **Start date**, **End date (optional)** | the active period |
| **Status** | switch to pause or resume the schedule |
| **Actions** | **Edit** and **Delete** |

## Change, pause or delete a schedule

- **Pause / resume** — click the **Status** switch in the row. The change is saved immediately.
- **Edit** — click **Edit**. The schedule is loaded into the form and highlighted. Change it and click <span class="ui">Update</span>, or <span class="ui">Cancel</span>.
- **Delete** — click **Delete** and confirm. **This cannot be undone.**

## Troubleshooting

| Symptom | What to do |
|---|---|
| **Enter a number between 1 and 59 for the minute interval.** | Use 1–59 for **Every N minutes**. For longer gaps, use **Every N hours**. |
| **Please fill required fields.** | Set the **Start date**. |
| The job did not run at the expected time | Check that the job and the schedule are active, the start date has passed, the end date has not, and the time is in the platform time zone. |

## Related pages

- [Schedule options](../../reference/schedule-options.md)
- [Run a job now](run-job.md)
- [Review run results](review-results.md)
