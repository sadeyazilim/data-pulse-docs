# Schedule options

This page describes every **Trigger interval** in the job schedule form and exactly when it fires. For the steps, see [Schedule a job](../guides/jobs/schedule-job.md).

## Time zone

Trigger times use the platform's scheduling time zone — Türkiye time (UTC+03:00) unless your administrator tells you otherwise. **Start date** and **End date** are entered and shown in your computer's local time.

## Trigger intervals

| Trigger interval | Fields | Fires |
|---|---|---|
| **Daily** | **Trigger at time** | every day at that time |
| **Weekly** | **Days of week**, **Trigger at time** | on the chosen weekdays at that time; at least one day must be selected |
| **Monthly** | **Day of month** (one or more of 1–31), **Trigger at time** | on the chosen days at that time |
| **Yearly** | **Month (1-12)**, **Day of month**, **Trigger at time** | on the chosen days of that month, every year |
| **Every minute** | — | every minute |
| **Every N minutes** | **Interval (minutes, 1–59)** | at minutes of each hour that are multiples of N |
| **Every N hours** | **Interval (hours, 1–23)** | on the hour, at hours of the day that are multiples of N |

The default for a new schedule is **Daily** at 09:00.

### How "every N" counts

**Every N minutes** restarts at the top of every hour:

| N | Fires at |
|---|---|
| 5 | :00, :05, :10, … :55 |
| 15 | :00, :15, :30, :45 |
| 7 | :00, :07, :14, … :56, then :00 again |

**Every N hours** restarts at midnight:

| N | Fires at |
|---|---|
| 6 | 00:00, 06:00, 12:00, 18:00 |
| 5 | 00:00, 05:00, 10:00, 15:00, 20:00 |

Choose an N that divides 60 (minutes) or 24 (hours) evenly for equal gaps.

### Days that do not exist

A monthly or yearly schedule for day 29, 30 or 31 does not fire in months without that day.

## Start and end dates

| Field | Rules |
|---|---|
| **Start date** | Required. The schedule fires only after this moment. Defaults to now. |
| **End date (optional)** | Must be after the start date. After this moment the schedule stops firing. Empty means no end. |

## How schedules appear in the table

| Example in the table | Meaning |
|---|---|
| Daily · 07:00 · Every day | every day at 07:00 |
| Weekly · 07:00 · Mon–Fri | weekdays at 07:00 |
| Weekly · 09:00 · Mon, Wed | Mondays and Wednesdays at 09:00 |
| Monthly · 06:00 · Day of month: 1, 15 | 1st and 15th at 06:00 |
| Yearly · 23:00 · Month 12, Day 31 | 31 December at 23:00 |
| Every 5 minutes | every 5 minutes |
| Every 6 hours | 00:00, 06:00, 12:00, 18:00 |

## Related pages

- [Schedule a job](../guides/jobs/schedule-job.md)
- [System scheduled tasks](../administration/system-scheduled-tasks.md)
