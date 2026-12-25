# Introduction to Data Pulse

Data Pulse is a data quality monitoring platform. You tell it which tables matter and what correct data looks like; Data Pulse checks those tables regularly and reports what it finds.

## What you can do with Data Pulse

- **Describe correct data as rules.** For example: *"customer_id is never empty"*, *"amount is between 0 and 1,000,000"*, *"every order date is before its delivery date"*. More than 50 ready-made rules are available, and you can count rows that match your own conditions without writing SQL.
- **Run checks automatically.** Group rules into suites and suites into jobs, then run jobs on a schedule — every few minutes, daily, weekly, monthly or yearly — or on demand.
- **See exactly what failed.** Every run keeps the result of each rule: the measured value, how many rows broke the rule and a sample of those rows.
- **Notify the right people.** Send an in-app notification or an email when a run fails, succeeds, or crosses a threshold you set.
- **Follow quality over time.** The dashboard and six reports show quality scores, trends, slow suites and problem tables, and can be exported as PDF.
- **Keep an audit trail.** Every change to jobs, suites, rules and connections is recorded and can be reviewed.

## Who uses Data Pulse

| Role | Typical work |
|---|---|
| Data owners and analysts | Review results, follow the dashboard and reports, receive notifications. |
| Data stewards / domain managers | Refresh table information, set up notification rules and templates. |
| Administrators | Connect data sources, build suites, rules and jobs, manage schedules, settings and domains. |

What you can change depends on your role. See [Roles and permissions](../reference/roles.md).

## How the pieces fit together

```mermaid
flowchart LR
  DS[Data source] --> S["Suite<br>(one table)"] --> R["Rules<br>(what to check)"]
  S --> J["Job<br>(group of suites)"] --> T[Schedule / Run now]
  J --> RR[Run results] --> O[Notifications · Dashboard · Reports]
```

1. A **data source** is a connection to one of your databases.
2. A **suite** points at one table in that data source and holds the **rules** for it.
3. A **job** groups one or more suites and decides **when** they run.
4. Every time a job runs, Data Pulse records a **run** with the result of every rule.
5. Run results feed **notifications**, the **dashboard** and the **reports**.

The [Key concepts](key-concepts.md) page explains each of these in more detail.

## Related pages

- [Key concepts](key-concepts.md)
- [Your first quality check](first-quality-check.md)
