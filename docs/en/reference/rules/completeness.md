# Completeness rules

Completeness rules answer *"Is the data there?"* — columns exist, values are filled in, and tables have the expected size.

## Column Existence

### Column Exists

Checks that a column exists in the table, and optionally that it is at a given position. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column that must exist. |
| **Column Index** | Expected position, counting from 0 (0 = first column). Leave empty to skip the position check. |

**Example:** after a release, check that `interest_rate` exists in `accounts` as the 8th column (**Column Index** `7`).

## Null Checks

### Column Values Not Null

Checks that a column has no empty (NULL) values. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Success Threshold** | Share of rows that must be filled in. Default 1 (all). |

**Example:** `email` must always be filled in. With **Success Threshold** `0.99`, up to 1% may be empty.

### Column Values Null

Checks that a column **is** empty (NULL). *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Success Threshold** | Share of rows that must be empty. Default 1. |

**Example:** a deprecated column `legacy_code` must no longer be filled.

### Column Values Not Null (Conditional)

Like **Column Values Not Null**, but only for rows that match a [row condition](../rule-settings.md#row-condition). *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Row Condition** \* | Which rows to check. |
| **Success Threshold** | Share of matching rows that must be filled in. |

**Example:** `email` must be filled for rows where `status` `=` `ACTIVE`.

### Column Values Null (Conditional)

Like **Column Values Null**, but only for rows that match a row condition. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Row Condition** \* | Which rows to check. |
| **Success Threshold** | Share of matching rows that must be empty. |

**Example:** `closing_date` must be empty where `account_status` `=` `OPEN`.

## Table & Row Metrics

These rules look at the table as a whole and have no row condition.

### Table Row Count Between

Checks that the number of rows is within a range. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Minimum Rows** \* | Lowest acceptable row count. |
| **Maximum Rows** \* | Highest acceptable row count. |

**Example:** the daily load table must have between 10,000 and 500,000 rows.

### Table Row Count Equal

Checks that the table has exactly the given number of rows. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Expected Row Count** \* | The exact row count. |

**Example:** the `currencies` reference table must have exactly 168 rows.

### Table Column Count Between

Checks that the number of columns is within a range. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Minimum Columns** \* | Lowest acceptable number of columns. |
| **Maximum Columns** \* | Highest acceptable number of columns. |

### Table Column Count Equal

Checks that the table has exactly the given number of columns. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Expected Column Count** \* | The exact number of columns. |

**Example:** detect that a column was added to or dropped from a table that feeds a report.

## Related pages

- [Common rule settings](../rule-settings.md)
- [Add rules to a suite](../../guides/add-rules.md)
