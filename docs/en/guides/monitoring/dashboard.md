# Read the dashboard

The dashboard is the first page you see after signing in. It summarises the quality of the selected domain for a period you choose.

## Prerequisites

- Any role.
- A domain selected under **Context Domain**.

## Choose the period

At the top of the page:

- **Start date** and **End date** — the period. By default, the last 7 days including today. The start cannot be after the end.
- <span class="ui">Download PDF</span> — saves the dashboard as an A4 PDF with the domain and the period printed on it.

The period you choose is also used by the reports.

## What the dashboard shows

### Overall Data Health

*Passed vs. failed checks across the selected period.*

- The large number is the **quality score** for the period — the percentage of checks that passed.
- The bar shows **Passed** against **Failed** checks, and the total (`of 1,240 checks`). Here *Failed* includes checks that ended in an error.

### Key figures

| Tile | Meaning |
|---|---|
| **Active Rules** | Rules currently active in the domain. This does not depend on the period. |
| **Checks in Period** | All checks that ran in the period. |
| **Issues Flagged** | Checks that failed or ended in an error. |

### Quality by Category

One row per rule category (for example *Null Checks*, *Range Checks*), **sorted by score**, worst first. Each row shows a passed/failed bar, the score and the number of checks. Use it to see which kind of problem is most common.

### Quality Trend

A daily line chart with three lines:

- **Overall Score** — the daily quality score,
- **Failed Rate** — the share of checks that failed,
- **Error Rate** — the share of checks that ended in an error.

Days without any runs are shown as gaps.

## Reading the score colours

Score badges get warmer in colour as the score falls. The colour changes when the score drops below 100, and again at 80, 50 and 20 or less. A cool badge means healthy; the warmest badge needs attention first.

## Troubleshooting

| Symptom | What to do |
|---|---|
| **No data available** | Check the **Context Domain** and the period. Today's checks usually appear tomorrow. |
| **Failed to load report data** | Reload the page. If it persists, contact your support team. |
| **Download PDF** is disabled | There is no data to export, or the page is still loading. |

## Related pages

- [Use the reports](reports.md)
- [Key concepts — quality score](../../getting-started/key-concepts.md#quality-score)
