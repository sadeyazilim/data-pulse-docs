# Rule catalogue

This catalogue lists every rule you can add to a suite, grouped as in the **Rules Library** (**Management → Rules Library**). For how to add a rule, see [Add rules to a suite](../../guides/add-rules.md).

| Category type | Categories | Page |
|---|---|---|
| **Completeness** | Column Existence · Null Checks · Table & Row Metrics | [Completeness](completeness.md) |
| **Accuracy** | Range Checks · Pattern Matching · String Validation · Statistical Profiling | [Accuracy](accuracy.md) |
| **Consistency** | Column Pair Comparison · Table Schema Checks · Multicolumn Checks · Native Query | [Consistency](consistency.md) |
| **Validity** | Type & Parse Checks · Set Membership | [Validity](validity.md) |
| **Uniqueness** | Unique Values · Cardinality | [Uniqueness](uniqueness.md) |

## How to read the catalogue

Each rule shows:

- **Scope** — what the rule looks at:

    | Scope | Meaning |
    |---|---|
    | COLUMN | one column, row by row or as a whole |
    | COLUMN_PAIR | two columns, compared on each row |
    | COLUMN_LIST | several columns together |
    | TABLE | the table as a whole (row count, columns); no row condition |
    | QUERY | the rows that match conditions you build, counted across the table |

- **Settings** — the fields in the rule form. **\*** marks required fields.
- **Example** — a typical use.

Settings that many rules share — **Success Threshold**, **Row Condition**, value lists — are explained once in [Common rule settings](../rule-settings.md).

## Searching the Rules Library

In **Management → Rules Library**:

- **Search rules...** matches the name and description.
- **All Types** filters by category type; **All Categories** by category.
- Each card shows the rule name, category, scope, a short description and a longer explanation with a use case.
