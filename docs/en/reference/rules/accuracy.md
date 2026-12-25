# Accuracy rules

Accuracy rules answer *"Are the values plausible?"* — within range, in the right format, of a sensible length, and statistically normal.

## Range Checks

### Column Values Between

Checks that numeric values are within a range. You may set only a minimum, only a maximum, or both. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Minimum Value** | Lowest allowed value. |
| **Maximum Value** | Highest allowed value. |
| **Strict Minimum** | On: values must be **greater than** the minimum (not equal). |
| **Strict Maximum** | On: values must be **less than** the maximum (not equal). |
| **Success Threshold** | Share of rows that must be within range. |

**Example:** `discount_rate` between `0` and `0.5`.

### Column Values Between (Conditional)

Like **Column Values Between**, but only for rows that match a [row condition](../rule-settings.md#row-condition). Settings: the same, plus **Row Condition** \*.

**Example:** `credit_limit` between 1,000 and 50,000 where `segment` `IN` `PREMIUM`, `GOLD`.

## Pattern Matching

### Column Values Match Regex

Checks that every value matches a regular expression. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Regex Pattern** \* | The regular expression values must match. |
| **Success Threshold** | Share of rows that must match. |

**Example:** `iban` must match `^TR[0-9]{24}$`.

### Column Values Not Match Regex

Checks that no value matches a forbidden regular expression. Settings: **Column Name** \*, **Regex Pattern** \*, **Success Threshold**.

**Example:** `phone` must not contain letters: `[A-Za-z]`.

### Column Values Match Regex List

Checks values against several regular expressions. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Regex Patterns** \* | One or more patterns (press ++enter++ after each). |
| **Match Strategy** | `any`: a value must match at least one pattern. `all`: it must match every pattern. Default `any`. |
| **Success Threshold** | Share of rows that must match. |

**Example:** `phone` matches either a mobile or a landline format.

### Column Values Not Match Regex List

Checks that values match **none** of several regular expressions. Settings: **Column Name** \*, **Regex Patterns** \*, **Success Threshold**.

### Column Values Match Like Pattern

Checks values against a SQL LIKE pattern, where `%` means *any characters* and `_` means *exactly one character*. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **LIKE Pattern** \* | For example `INV-%`. |
| **Success Threshold** | Share of rows that must match. |

**Example:** invoice numbers start with `INV-`.

### Column Values Not Match Like Pattern

Checks that values do **not** match a LIKE pattern. Settings: **Column Name** \*, **LIKE Pattern** \*, **Success Threshold**.

**Example:** `email` must not end in `%@example.com`.

### Column Values Match Like Pattern List

Checks values against several LIKE patterns. Settings: **Column Name** \*, **LIKE Patterns** \*, **Match Strategy** (`any` / `all`). This rule has no Success Threshold.

## String Validation

### Column Value Lengths Between

Checks that the length of text values is within a range. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Min Length** \* | Shortest allowed length. |
| **Max Length** \* | Longest allowed length. |
| **Success Threshold** | Share of rows that must comply. |

**Example:** `customer_name` between 2 and 100 characters.

### Column Value Lengths Equal

Checks that text values have exactly the given length. Settings: **Column Name** \*, **Expected Length** \*, **Success Threshold**.

**Example:** a national ID of exactly 11 characters.

### Column Value Lengths Between (Conditional) · Column Value Lengths Equal (Conditional)

The same as above, but only for rows that match a [row condition](../rule-settings.md#row-condition). Settings: the same, plus **Row Condition** \*.

## Statistical Profiling

These rules check a statistic of the whole column.

| Rule | Checks that… | Settings |
|---|---|---|
| **Column Mean Between** | the average is within a range | **Column Name** \*, **Minimum Mean** \*, **Maximum Mean** \* |
| **Column Median Between** | the median is within a range | **Column Name** \*, **Minimum Median** \*, **Maximum Median** \* |
| **Column Sum Between** | the total is within a range | **Column Name** \*, **Minimum Sum** \*, **Maximum Sum** \* |
| **Column Stdev Between** | the standard deviation is within a range | **Column Name** \*, **Minimum Stdev** \*, **Maximum Stdev** \* |
| **Column Min Between** | the smallest value is within a range | **Column Name** \*, **Min Bound** \*, **Max Bound** \* |
| **Column Max Between** | the largest value is within a range | **Column Name** \*, **Min Bound** \*, **Max Bound** \* |

**Example:** the average `order_amount` per day should stay between 150 and 400; a sudden jump points to a loading error.

### Column Z-Score Below

Flags outliers: values that are more than a given number of standard deviations away from the average. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Z-Score Threshold** \* | How many standard deviations count as an outlier. Default 3. |
| **Double Sided** | On (default): flag values far above **or** below the average. Off: flag only values far above. |
| **Success Threshold** | Share of rows that must not be outliers. |

### Column Quantile Values Between

Checks that chosen percentiles of a column are within given ranges. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Quantile Ranges** \* | One row per percentile with its allowed range. See [Quantile ranges](../rule-settings.md#quantile-ranges). |

**Example:** the median (0.5) of `delivery_days` between 1 and 3, and the 95th percentile (0.95) at most 10.

## Related pages

- [Common rule settings](../rule-settings.md)
- [Add rules to a suite](../../guides/add-rules.md)
