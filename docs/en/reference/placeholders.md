# Template placeholders

Use these placeholders in the **Subject template** and **Body template** of a [notification template](../guides/notifications/notification-templates.md), or in the parameter values of a [Webhook template](../guides/notifications/notification-templates.md#webhook-templates). Each is replaced with the details of the run that triggered the notification.

In a Webhook template, placeholders are not allowed in the **Request URL** or in parameter names.

| Placeholder | Replaced with | Example |
|---|---|---|
| `{job_name}` | The job's name | `CRM daily checks` |
| `{job_id}` | The job's number | `12` |
| `{status}` | The run's final status, as a code (see below) | `PARTIAL_FAILED` |
| `{run_id}` | The run's number | `4821` |
| `{job_run_id}` | Same as `{run_id}` | `4821` |
| `{trigger_type}` | How the run was started: `SCHEDULED`, `MANUAL` or `API` | `SCHEDULED` |
| `{started_date}` | When the run started, in UTC | `2026-11-19 06:00:00.123456+00:00` |
| `{finished_date}` | When the run finished, in UTC | `2026-11-19 06:00:12.654321+00:00` |
| `{duration_ms}` | Run time in milliseconds | `12531` |
| `{suite_count}` | Number of suites that ran | `3` |
| `{total_rules}` | Number of rules checked | `42` |
| `{passed_rules}` | Rules that passed | `40` |
| `{failed_rules}` | Rules whose data check failed | `2` |
| `{error_rules}` | Rules that could not be completed | `0` |
| `{error}` | Error messages of the run, if any; otherwise empty | `Connection timeout` |
| `{is_incomplete}` | `True` if the run was interrupted and counts may be partial, otherwise `False` | `False` |

## Status codes

| `{status}` | Shown in the application as |
|---|---|
| `SUCCESS` | Success |
| `FAILED` | Failed |
| `PARTIAL_FAILED` | Partial Failed |
| `ERROR` | Error |
| `PARTIAL_ERROR` | Partial Error |
| `TIMEOUT` | Timeout |

## Writing rules

- Use single braces: `{job_name}`.
- Unknown placeholders are replaced with empty text — check the spelling with **Preview**.
- To show a literal brace, type it twice: `{{` and `}}`.
- Times are in UTC. Mention this in the text if your readers expect local time.

## Example

```text
Subject:  Data Pulse — {job_name}: {status}

Body:     Run {run_id} of "{job_name}" finished with status {status}.

          Started:  {started_date} (UTC)
          Duration: {duration_ms} ms
          Rules:    {total_rules} checked · {passed_rules} passed · {failed_rules} failed · {error_rules} errors

          {error}
```

## Related pages

- [Manage notification templates](../guides/notifications/notification-templates.md)
- [Run and result statuses](statuses.md)
