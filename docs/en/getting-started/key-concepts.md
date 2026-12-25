# Key concepts

This page explains the terms you will see throughout Data Pulse. The [Glossary](../help/glossary.md) has a shorter, alphabetical list.

## Domain

A domain is a workspace for one business area, for example *Finance* or *Customer Data*. Data sources, suites, jobs, run results and reports all belong to a domain.

You only see domains you have been assigned to. The **Context Domain** selector at the bottom of the left menu decides which domain you are working in; every list and report follows it. See [Signing in and finding your way](signing-in.md#choose-your-context-domain).

## Data source (source connection)

A data source is a saved connection to one of your databases, such as a PostgreSQL or SQL Server database. It holds the address, the database name and the credentials Data Pulse uses to read your data.

After a data source is saved, Data Pulse reads its list of **tables and columns** (its *metadata*). The table and column pickers in suites and rules are filled from this list. See [Connect a data source](../guides/connect-data-source.md).

## Suite

A suite is a set of checks for **one table**. It records:

- the data source and the **target table**,
- a **priority** from 1 (low) to 10 (high),
- the **rules** to run against that table.

A suite does not run on its own; it runs as part of a job. See [Create a suite](../guides/create-suite.md).

## Rule and rule definition

A **rule definition** is a ready-made type of check from the [Rules Library](../reference/rules/index.md), such as *Column Values Not Null* or *Column Values Between*.

A **rule** is a rule definition added to a suite and filled in with your settings — the column, the limits, the allowed values and so on. Each rule also has a name, a description, a priority and an Active/Inactive status.

Rule definitions are grouped into five **category types**:

| Category type | Answers the question |
|---|---|
| Completeness | Is the data there? (columns exist, values are not empty, row counts) |
| Accuracy | Are the values plausible? (ranges, patterns, lengths, statistics) |
| Consistency | Do values agree with each other? (column pairs, schema, combinations, conditional row counts) |
| Validity | Are values of the right type and from the allowed set? |
| Uniqueness | Are values unique where they should be? |

Every time you save a change to a rule, its **version** goes up by one (v1, v2, …). Run results remember which version was used.

## Job

A job is a group of suites that run together. A job has:

- one or more **assigned suites** (a suite can be assigned to several jobs),
- zero or more **schedules** that start it automatically,
- optional **notification rules** that tell people about its runs.

A job is either **Active** or **Inactive**. Inactive jobs do not run, neither by schedule nor manually. See [Create a job](../guides/jobs/create-job.md).

## Schedule

A schedule tells a job when to run: every N minutes, every N hours, daily, weekly, monthly or yearly, between a start date and an optional end date. A job can have several schedules. See [Schedule a job](../guides/jobs/schedule-job.md).

## Run

A run is one execution of a job. It records:

- how it was started — **Scheduled**, **Manual** or **API**,
- its start time, finish time and duration,
- a **status** (for example <span class="chip chip--ok">Success</span> or <span class="chip chip--fail">Failed</span>),
- the result of every suite and every rule.

See [Review run results](../guides/jobs/review-results.md) and [Run and result statuses](../reference/statuses.md).

## Passed, failed and error

Each rule in a run ends in one of three ways:

| Outcome | Meaning |
|---|---|
| **Passed** | The data met the rule. |
| **Failed** | The check ran, and the data did **not** meet the rule. This is a data problem. |
| **Error** | The check could not be completed, for example because the database could not be reached or a query was invalid. This is a technical problem, not a statement about the data. |

## Success threshold

Many rules have a **Success Threshold** between 0 and 1. It is the share of rows that must meet the rule for the rule to pass. The default, 1, means every row must comply; 0.95 means up to 5% of rows may break the rule. See [Common rule settings](../reference/rule-settings.md#success-threshold).

## Quality score

The quality score is the percentage of checks that passed, out of all checks that produced a pass or fail result in a period. Checks that ended in an error are left out. For periods longer than a day it is the average of the daily scores. It appears on the dashboard and in the reports.

## Priority

Suites and rules have a priority from 1 to 10. The reports group them as:

| Priority | Label in reports | Label in suite filters |
|---|---|---|
| 8–10 | VERY IMPORTANT | High (8-10) |
| 4–7 | IMPORTANT | Medium (4-7) |
| 1–3 | GENERAL | Low (1-3) |

## Related pages

- [Signing in and finding your way](signing-in.md)
- [Your first quality check](first-quality-check.md)
- [Glossary](../help/glossary.md)
