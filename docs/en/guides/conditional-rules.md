# Check only some rows (conditional rules)

Sometimes a rule only makes sense for part of a table. For example, *"closing_date must be empty"* is true only for **open** accounts. Conditional rules let you add a **Row Condition** so the rule checks only the rows that match it.

## Prerequisites

- Everything in [Add rules to a suite](add-rules.md#prerequisites).

## Which rules have a condition

Rule definitions whose name ends in **(Conditional)** have a **Row Condition** field, for example:

- Column Values Not Null (Conditional), Column Values Null (Conditional)
- Column Values Between (Conditional)
- Column Value Lengths Between (Conditional), Column Value Lengths Equal (Conditional)
- Column Values In Set (Conditional), Column Values Not In Set (Conditional)
- Column Values Unique (Conditional)
- Compound Columns Unique (Conditional)

The [Rule catalogue](../reference/rules/index.md) lists them all.

## Build a condition

1. Add a rule and choose a **(Conditional)** rule definition.
2. In **Row Condition**, fill in the first line:
    - **Column** — the column to test.
    - **Operator** — how to compare (see the table below).
    - **Value** — what to compare with.
3. To add another line, click <span class="ui">Add Condition</span>. To remove one, click × (**Remove Condition**).
4. With two or more lines, choose **Combine With**:
    - **AND** — a row must match **every** line.
    - **OR** — a row must match **at least one** line.
5. Fill in the rest of the rule and click <span class="ui">Save</span>.

### Operators

| Operator | Meaning | Value |
|---|---|---|
| `=` | equal to | one value |
| `!=` | not equal to | one value |
| `>` `<` `>=` `<=` | greater / less than (or equal) | one value |
| `IN` | equal to one of the values | several values — press ++enter++ after each |
| `NOT IN` | equal to none of the values | several values — press ++enter++ after each |
| `IS NULL` | the column is empty | none (**No value needed**) |
| `IS NOT NULL` | the column is not empty | none (**No value needed**) |

## Example

*Every **active** customer must have an email address.*

| Field | Value |
|---|---|
| Rule definition | Column Values Not Null (Conditional) |
| Column Name | `email` |
| Row Condition | `status` `=` `ACTIVE` |
| Success Threshold | `1` |

*Premium or gold customers with a signup after 2024 must have a credit limit between 1,000 and 50,000.*

| Field | Value |
|---|---|
| Rule definition | Column Values Between (Conditional) |
| Column Name | `credit_limit` |
| Row Condition | `segment` `IN` `PREMIUM`, `GOLD` **AND** `signup_date` `>=` `2024-01-01` |
| Minimum Value / Maximum Value | `1000` / `50000` |

## Good to know

- **Empty values never match a comparison.** A row where the condition column is empty is not matched by `=`, `!=`, `IN` or `NOT IN`. If you want to include such rows, add a line with `IS NULL` and combine with **OR**.
- **No matching rows means the rule passes.** If no row meets the condition, there is nothing to check.
- **Success Threshold counts only matching rows.** 0.95 means 95% of the *matching* rows must comply.

## Troubleshooting

| Message | What to do |
|---|---|
| **Column is required** | Choose a column on every condition line. |
| **Value is required** | Enter a value, or switch to `IS NULL` / `IS NOT NULL`. |
| The rule passes but you expected failures | Check whether any rows match the condition; rows with an empty condition column are not matched. |

## Related pages

- [Add rules to a suite](add-rules.md)
- [Common rule settings](../reference/rule-settings.md#row-condition)
