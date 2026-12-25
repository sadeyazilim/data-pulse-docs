# Common rule settings

These settings appear in many rules. Each rule page in the [Rule catalogue](rules/index.md) lists which ones it uses.

## Rule name, description and priority

Every rule has:

| Setting | Meaning |
|---|---|
| **Rule name** \* | Shown in results and notifications. Filled in with the rule definition's name; change it to say what the rule protects. |
| **Description** | Optional explanation. |
| **Priority** | 1 (low) to 10 (high). Default 5. Used in the reports. |
| **Active / Inactive** | Shown when editing. Inactive rules are not run. |

## Success threshold

**Success Threshold** is the share of rows that must meet the rule for the rule to pass. It is set with a slider from 0 to 1 in steps of 0.01.

| Value | Meaning |
|---|---|
| `1` (default) | Every row must meet the rule. |
| `0.99` | Up to 1% of rows may break the rule. |
| `0.95` | Up to 5% of rows may break the rule. |
| `0` | The rule always passes; use only to measure. |

For **Column Values Not Null** the threshold is the share that must be filled in; for **Column Values Null** it is the share that must be empty. In conditional rules it counts only the rows that match the condition.

Even when a rule passes thanks to the threshold, the result still shows how many rows broke it under **Unexpected**.

## Row condition

Conditional rules have a **Row Condition** that limits the check to matching rows. Each line has a **Column**, an **Operator** and a **Value**; several lines are joined with **Combine With** **AND** or **OR**.

| Operator | Value |
|---|---|
| `=` `!=` `>` `<` `>=` `<=` | one value |
| `IN` `NOT IN` | several values |
| `IS NULL` `IS NOT NULL` | no value |

Rows where the condition column is empty never match a comparison; add `IS NULL` explicitly if you want them. If no row matches, the rule passes. Full guide: [Check only some rows](../guides/conditional-rules.md).

## Value lists

Fields such as **Allowed Values**, **Forbidden Values**, **Regex Patterns**, **LIKE Patterns** and **Allowed Types** take a list. Type a value and press ++enter++; it becomes a chip. Click × on a chip to remove it. Values are compared as text exactly as typed — check upper and lower case.

## Value pairs

**Allowed Value Pairs** (in *Column Pair Values In Set*) is a table of valid combinations. Each row has a cell for Column A and a cell for Column B, labelled with the chosen column names.

- **Add Pair** adds a row; × (**Remove Pair**) removes one.
- Every cell needs a value. Spaces around values are removed.
- The same pair cannot be listed twice (**This pair is already listed in another row**).

## Quantile ranges

**Quantile Ranges** (in *Column Quantile Values Between*) is a table with one row per percentile:

| Cell | Meaning |
|---|---|
| **Quantile (0-1)** | The percentile, for example `0.5` for the median or `0.95` for the 95th percentile. |
| **Minimum** | Lowest allowed value at that percentile. Leave empty for no lower limit. |
| **Maximum** | Highest allowed value. Leave empty for no upper limit. Must be at least the minimum. |

Each row needs a minimum, a maximum or both; otherwise you see **Enter a minimum or a maximum**. Each quantile can be used once.

## Match strategy

Rules with several patterns have a **Match Strategy**:

- `any` (default) — a value must match at least one pattern,
- `all` — a value must match every pattern.

## Related pages

- [Rule catalogue](rules/index.md)
- [Add rules to a suite](../guides/add-rules.md)
