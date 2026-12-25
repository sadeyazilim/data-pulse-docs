# Uniqueness rules

Uniqueness rules answer *"Are values unique where they should be, and is the variety of values as expected?"*

## Unique Values

### Column Values Unique

Checks that no value appears more than once in the column. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Success Threshold** | Share of rows that must hold a unique value. |

**Example:** `customer_no` must be unique.

### Column Values Unique (Conditional)

Like **Column Values Unique**, but uniqueness is checked only among rows that match a [row condition](../rule-settings.md#row-condition). *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Row Condition** \* | Only rows matching the condition are checked for uniqueness. |
| **Success Threshold** | Share of matching rows that must hold a unique value. |

**Example:** `email` must be unique among rows where `status` `=` `ACTIVE` (closed accounts may reuse an address).

To check that a **combination** of columns is unique, use [Compound Columns Unique](consistency.md#compound-columns-unique).

## Cardinality

### Column Unique Value Count Between

Checks that the number of different values in the column is within a range. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Min Unique Values** \* | Lowest acceptable number of different values. |
| **Max Unique Values** \* | Highest acceptable number of different values. |

**Example:** `branch_code` has between 50 and 80 different values.

### Column Proportion Unique Values Between

Checks that the share of different values — different values divided by the number of rows — is within a range. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Minimum Proportion** \* | Between 0 and 1. |
| **Maximum Proportion** \* | Between 0 and 1. |

**Example:** `session_id` should be almost always different: between `0.98` and `1`.

## Related pages

- [Common rule settings](../rule-settings.md)
- [Add rules to a suite](../../guides/add-rules.md)
