# Validity rules

Validity rules answer *"Are values of the right type, and from the allowed set?"*

## Type & Parse Checks

### Column Values Of Type

Checks that the column has the given data type in the database. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Expected Type** \* | The type name as the database reports it, for example `TIMESTAMP`. |

### Column Values In Type List

Checks that the column's data type is one of several. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Allowed Types** \* | One or more type names (press ++enter++ after each), for example `INTEGER`, `BIGINT`. |

## Set Membership

### Column Values In Set

Checks that every value is one of the allowed values. *Scope: COLUMN*

| Setting | Meaning |
|---|---|
| **Column Name** \* | The column to check. |
| **Allowed Values** \* | The allowed values (press ++enter++ after each). |
| **Success Threshold** | Share of rows that must comply. |

**Example:** `status` is one of `ACTIVE`, `PASSIVE`, `CLOSED`.

### Column Values Not In Set

Checks that no value is one of the forbidden values. Settings: **Column Name** \*, **Forbidden Values** \*, **Success Threshold**.

**Example:** `email` is never `test@test.com` or `noreply@company.com`.

### Column Values In Set (Conditional) · Column Values Not In Set (Conditional)

The same as above, but only for rows that match a [row condition](../rule-settings.md#row-condition). Settings: the same, plus **Row Condition** \*.

**Example:** `currency` in `TRY` only, where `country` `=` `TR`.

### Column Distinct Values Equal Set

Checks that the set of different values in the column is **exactly** the given set — nothing missing, nothing extra. Settings: **Column Name** \*, **Expected Values** \*.

**Example:** `region` contains exactly `NORTH`, `SOUTH`, `EAST`, `WEST`.

### Column Distinct Values In Set

Checks that every different value in the column comes from the given set. Not all of them need to appear. Settings: **Column Name** \*, **Valid Values** \*.

### Column Distinct Values Contain Set

Checks that all of the given values appear in the column at least once. Other values may appear too. Settings: **Column Name** \*, **Required Values** \*.

**Example:** every product category must have at least one row in today's load.

## Related pages

- [Common rule settings](../rule-settings.md)
- [Add rules to a suite](../../guides/add-rules.md)
