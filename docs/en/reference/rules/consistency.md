# Consistency rules

Consistency rules answer *"Do values agree with each other?"* — between two columns, across several columns, with the expected table structure, or with other tables.

## Column Pair Comparison

### Column Pair Values A Greater Than B

Checks, on each row, that column A is greater than column B. *Scope: COLUMN_PAIR*

| Setting | Meaning |
|---|---|
| **Column A (Greater)** \* | The column that must be greater. |
| **Column B (Lesser)** \* | The column that must be smaller. |
| **Allow Equal** | On: equal values are accepted (A ≥ B). |
| **Success Threshold** | Share of rows that must comply. |

**Example:** `delivery_date` must be after `order_date`.

### Column Pair Values Equal

Checks, on each row, that two columns hold the same value. Settings: **Column A** \*, **Column B** \*, **Success Threshold**.

**Example:** `invoice_total` equals `payment_total`.

### Column Pair Values In Set

Checks that each combination of two columns is one of the allowed pairs. *Scope: COLUMN_PAIR*

| Setting | Meaning |
|---|---|
| **Column A** \* | First column. |
| **Column B** \* | Second column. |
| **Allowed Value Pairs** \* | The valid combinations. See [Value pairs](../rule-settings.md#value-pairs). |
| **Success Threshold** | Share of rows that must comply. |

**Example:** `country` / `currency` must be one of `TR`/`TRY`, `DE`/`EUR`, `US`/`USD`.

## Table Schema Checks

### Table Columns Match Set

Checks that the table has the expected columns, in any order. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Expected Columns** \* | The columns the table must have. |
| **Exact Match** | On (default): the table must have exactly these columns. Off: it must have at least these columns. |

### Table Columns Match Ordered List

Checks that the table's columns are exactly these, in this order. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Ordered Column List** \* | The columns in their expected order. |

**Example:** a file export depends on a fixed column order.

## Multicolumn Checks

### Compound Columns Unique

Checks that the combination of several columns is unique — no two rows share the same combination. *Scope: COLUMN_LIST*

| Setting | Meaning |
|---|---|
| **Columns** \* | Two or more columns. |

**Example:** `customer_id` + `account_no` must be unique.

### Compound Columns Unique (Conditional)

Like **Compound Columns Unique**, but only among rows that match a [row condition](../rule-settings.md#row-condition). Settings: **Columns** \*, **Row Condition** \*.

### Select Column Values Unique Within Record

Checks that, within each row, the chosen columns all hold different values. *Scope: COLUMN_LIST*

| Setting | Meaning |
|---|---|
| **Columns** \* | Two or more columns. |

**Example:** `primary_phone`, `secondary_phone` and `work_phone` must not repeat the same number.

### Multicolumn Sum Equal

Checks that, on each row, the chosen columns add up to a given value. *Scope: COLUMN_LIST*

| Setting | Meaning |
|---|---|
| **Columns** \* | Two or more numeric columns. |
| **Expected Sum** \* | The total they must add up to. |

**Example:** `share_a` + `share_b` + `share_c` = 100.

## Native Query

### Table Row Count Equal Other Table

Checks that the table has the same number of rows as another table in the same data source. *Scope: TABLE*

| Setting | Meaning |
|---|---|
| **Other Table Name** \* | The table to compare with. |

**Example:** `dwh.fact_orders` must have as many rows as `staging.orders` after the nightly load.

### Query Row Count

Counts the rows of the suite's table that match conditions you build, and compares the count with an expected number. No SQL is needed. *Scope: QUERY*

| Setting | Meaning |
|---|---|
| **Conditions** \* | One or more lines of **Column**, **Operator** and **Value**. They work like a row condition; see [Build a condition](../../guides/conditional-rules.md#build-a-condition). |
| **Combine With** \* | **AND**: a row must match every line. **OR**: a row must match at least one line. Default **AND**. |
| **Aggregation** \* | **COUNT** (fixed). |
| **Operator** \* | How the count is compared with **Expected Count**: `=`, `!=`, `>`, `<`, `>=`, `<=`. Default `=`. |
| **Expected Count** \* | The number of matching rows you expect. |

**Example:** there must be no suspended transfers: `status` `=` `SUSPENDED`, **Operator** `=`, **Expected Count** `0`.

### Query Value Frequency

Works out what share of the table's rows match conditions you build, and compares that share with a threshold. No SQL is needed. *Scope: QUERY*

| Setting | Meaning |
|---|---|
| **Conditions** \* | One or more lines of **Column**, **Operator** and **Value**, as in **Query Row Count**. |
| **Combine With** \* | **AND** or **OR**. Default **AND**. |
| **Aggregation** \* | **FREQUENCY** (fixed). |
| **Operator** \* | How the share is compared with **Frequency Threshold**. Default `<=`. |
| **Frequency Threshold** \* | A share between `0` and `1`, for example `0.05` for 5 %. |

**Example:** failed payments must stay at or below 5 %: `payment_status` `=` `FAILED`, **Operator** `<=`, **Frequency Threshold** `0.05`.

## Related pages

- [Common rule settings](../rule-settings.md)
- [Check only some rows (conditional rules)](../../guides/conditional-rules.md)
