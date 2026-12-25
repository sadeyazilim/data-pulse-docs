# Run and result statuses

Runs, suites and rules each end with a status. This page explains what each status means and what to do about it.

## Run and suite statuses

| Status | Meaning | What to do |
|---|---|---|
| <span class="chip chip--muted">New</span> | The run has been recorded but has not started. | Wait. |
| <span class="chip chip--warn">Pending</span> | The run is waiting to start. | Wait. |
| <span class="chip chip--info">Processing</span> | The run is in progress. | Wait. |
| <span class="chip chip--ok">Success</span> | Every check passed. A run with nothing to check is also a success. | Nothing. |
| <span class="chip chip--warn">Partial Failed</span> | Some checks passed and some failed. No technical errors. | Review the failed rules and their sample rows. |
| <span class="chip chip--fail">Failed</span> | Checks failed and none passed. No technical errors. | Review the failed rules — often a load or source problem. |
| <span class="chip chip--warn">Partial Error</span> | Some checks passed, some could not be completed. | Read the **Error Log** of the rules in error. |
| <span class="chip chip--fail">Error</span> | Checks could not be completed and none passed. | Read the **Error Log**; check the connection and the rules. |
| <span class="chip chip--fail">Timeout</span> | The run took longer than the maximum run time and was stopped. Counts may be incomplete. | Split large suites into several jobs, or check for slow rules in the *Performance & Latency Diagnostic* report. |

When a run has both failed checks and checks in error, it gets an error status (**Partial Error** or **Error**). Fix the errors first, then review the failures.

## Rule results

| Result | Meaning |
|---|---|
| ✔ **Success** | The data met the rule (within the success threshold). |
| ✖ **Failed** | The check ran; the data did not meet the rule. **Unexpected** and **Show Detail** tell you which rows. |
| ✖ **Error** | The check could not be completed. **Error Log** tells you why. |

## Trigger types

| Trigger type | Started by |
|---|---|
| **Scheduled** | One of the job's schedules. |
| **Manual** | Someone clicking **Run**. |
| **API** | Another system, outside the Data Pulse screens. |

## Summary counters

The **Summary** of a run shows: **Suites**, **Rules**, **passed**, **failed** and **error**. Only non-zero counters are shown.

| Text | Meaning |
|---|---|
| **Incomplete summary** | The run was interrupted (for example by a timeout); the counts cover only what finished. |
| **Incomplete summary — no counters** | The run was interrupted before anything was counted. |
| **No summary** | No counts are available for this run. |

## Statuses in notification templates

In notification templates, `{status}` is replaced with the status code in English capitals:

| Code | Status |
|---|---|
| `SUCCESS` | Success |
| `FAILED` | Failed |
| `PARTIAL_FAILED` | Partial Failed |
| `ERROR` | Error |
| `PARTIAL_ERROR` | Partial Error |
| `TIMEOUT` | Timeout |

## Related pages

- [Review run results](../guides/jobs/review-results.md)
- [Set up notification rules](../guides/notifications/notification-rules.md)
