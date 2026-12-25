# Use the reports

Data Pulse has six reports under **Reports** in the left menu. Each looks at quality from a different angle.

## Prerequisites

- Any role.
- A domain selected under **Context Domain**.

## Common controls

Every report has the same controls at the top:

| Control | What it does |
|---|---|
| **Start date**, **End date** | The period. Up to 366 days. |
| **Data Source** | Only on *Asset & Table Health* and *Health Scores by Data Source*: limits the report to one data source. |
| <span class="ui">Download PDF</span> | Saves the report as an A4 PDF, including the domain, the period and the data source filter. |

Several cards have a sort toggle, such as **By frequency / By health** or **By data source / By score**. **By health** and **By score** put the worst items first.

## The reports

### Quality Coverage

*How many checks ran per category, rule and priority.*

- Three tiles by priority: **VERY IMPORTANT** (priority 8–10), **IMPORTANT** (4–7) and **GENERAL** (1–3), each with the number of checks and how many failed.
- **Frequency by Category** — a pie chart of checks per rule category, with each category's share, score and failures.
- **Count by Rule Definition** — the most frequently run rule types. The number is how often it ran; the bar length and colour show its score.

Use it to see whether your important tables are covered, and which kinds of checks you rely on.

### Pass/Fail Distribution

*Completed checks grouped by their final result.*

A bar chart of checks by status: **Success**, **Failed**, **Error** and **Timeout**. Use it for a quick sense of how many problems are data problems and how many are technical.

### Asset & Table Health

*Check results per table for the selected period.*

A table grouped by data source, one row per table, with the columns **Source Table**, **Total**, **Success**, **Failed**, **Error**, **Status** and **Score**. Sort **By data source** or **By score**.

| Table status | Meaning |
|---|---|
| Success | Every check passed. |
| Partial Failed | Some checks passed, some failed. |
| Failed | No check passed; at least one failed. |
| Partial Error | Some checks passed, some ended in an error. |
| Error | No check passed; at least one ended in an error. |

Use it to find the tables that need attention.

### Historical Quality Trends

*Daily quality score, failure and error rate.*

The **Score Trend** chart shows **Overall Score**, **Failed Rate** and **Error Rate** per day. Below it: **Processed Rows**, **Average Score**, average **Failed Rate** and average **Error Rate** for the period.

Use it to see whether quality is improving and to spot the day a problem started.

### Health Scores by Data Source

*Quality score by data source and table.*

- **By data source** — one row per data source with a passed/failed bar, the score and the number of rules. Sort **By name** or **By score**.
- **By table** — tables grouped by data source, with **Rules**, **Passing/Rules** and **Score**.

Use it to compare systems with each other.

### Performance & Latency Diagnostic

*Suites that take the longest to run.*

A bar chart of the ten slowest suites, in seconds, with each suite's score. Use it to find suites that slow your jobs down — for example, rules on very large tables.

## Good to know

- Report figures are updated once a day, overnight. Today's checks usually appear the next day.
- The period you choose is shared by the dashboard and all reports.

## Troubleshooting

| Symptom | What to do |
|---|---|
| **No data available** | Check the **Context Domain**, the period and the **Data Source** filter. |
| **Failed to load report data … Date range cannot exceed 366 days** | Choose a shorter period. |
| **Could not create the PDF file** | Try again; if it persists, contact your support team. |

## Related pages

- [Read the dashboard](dashboard.md)
- [Key concepts — priority](../../getting-started/key-concepts.md#priority)
