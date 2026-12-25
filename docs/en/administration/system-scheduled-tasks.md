# System scheduled tasks

Besides your jobs, Data Pulse runs its own maintenance tasks on a schedule — for example the nightly refresh of table lists and the nightly update of report figures. On this page administrators can see these tasks and change when they run.

!!! warning "Change with care"
    These tasks keep the platform working. Change their timing only if you know why, or when your Data Pulse support team asks you to. Do not delete the tasks that came with the platform.

## Prerequisites

- The **Admin** role.

## The task list

Open **System → System Scheduled Tasks**.

| Column | Shows |
|---|---|
| **Task name** | The task. Hover to see its description. **Inactive (set outside UI)** means it was switched off outside this page. |
| **Queue** | The processing group the task belongs to. |
| **Trigger interval**, **Trigger time**, **Trigger day** | When it runs, for example *Daily · 02:00 · Every day*. |
| **Last run** | When it last ran. |
| **Enabled** | Switch to pause or resume the task. |
| **Actions** | **Edit** and **Delete**. |

## Pause or resume a task

Click the **Enabled** switch. You see **Task paused.** or **Task enabled.** A paused task keeps its settings and runs again as soon as you enable it.

## Change when a task runs

1. Click **Edit** on the task.
2. Under **Cron expression**, choose the **Trigger interval** and fill in the fields. They work like [job schedules](../reference/schedule-options.md), with one addition: for daily, weekly, monthly and yearly tasks you can add several times with **Add time** (up to 24).
3. Optionally edit the **Description** (up to 1000 characters).
4. Click <span class="ui">Save</span>. You see **Task updated.**

### Rebuild report figures for one day

The report update task has a **Target day** field. Leave it empty to update the previous day (the normal behaviour). To rebuild the figures of a specific day, for example after correcting data, set **Target day** and save.

## Create or delete a task

Deleting a task removes it from the schedule and cannot be undone.

## Related pages

- [Schedule options](../reference/schedule-options.md)
- [Monitoring and reporting](../guides/monitoring/index.md)
