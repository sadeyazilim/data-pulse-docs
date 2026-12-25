# Add rules to a suite

A rule describes one thing that must be true about the suite's table, for example *"email is never empty"*. This page shows how to add, edit, switch off and delete rules.

## Prerequisites

- The **Admin** role to add, edit or delete rules. Any user can view them.
- A suite whose data source and target table are set. See [Create a suite](create-suite.md).

## Add a rule

1. Open the suite (**Management → Suites**, then click the suite card).
2. In the **Rules** section, click <span class="ui">Add Rule</span>.
3. **Rule definition** — choose the type of check. Each entry shows its kind: **(Built-in)** for ready-made checks, **(Guided)** for checks you build from conditions, such as **Query Row Count**. Only rules that work with this suite's database are listed.
4. **Rule name** — filled in with the rule definition's name. Give it a name that says what it protects, for example `Email is filled`.
5. **Description** — optional.
6. **Priority** — 1 to 10, default 5.
7. Fill in the rule's settings. They depend on the rule definition; see the [Rule catalogue](../reference/rules/index.md).
8. Click <span class="ui">Save</span>. You see **Saved successfully.**

If a setting is missing or invalid, a message lists the problem, for example `must have required property 'column'`. Fill in the field and save again.

!!! tip "Not sure which rule to use?"
    Browse **Management → Rules Library**. You can search and filter by category type and category, and each card explains the rule with a use case. You cannot add rules from the library itself; use **Add Rule** on the suite.

## The settings form

The fields under the rule name change with the rule definition. These field types are common:

| Field | How to fill it |
|---|---|
| **Column Name**, **Column A**, **Column B** | Pick a column of the target table. The column's data type is shown under its name. |
| **Columns**, **Expected Columns** | Pick several columns. |
| **Success Threshold** | Move the slider between 0 and 1. 1 means every row must comply; 0.95 allows 5% of rows to break the rule. See [Success threshold](../reference/rule-settings.md#success-threshold). |
| **Allowed Values**, **Regex Patterns**, **LIKE Patterns** and other lists | Type a value and press ++enter++. Each value becomes a chip. Click × on a chip to remove it. |
| **Minimum Value**, **Maximum Value** and other numbers | Type a number. |
| Switches such as **Strict Minimum** | Turn on or off. The text under the switch explains the effect. |
| **Row Condition** | Build a condition with the condition builder. See [Conditional rules](conditional-rules.md). |
| **Allowed Value Pairs** | Add pairs of values with the pairs builder. See [Value pairs](../reference/rule-settings.md#value-pairs). |
| **Quantile Ranges** | Add quantiles with their allowed range. See [Quantile ranges](../reference/rule-settings.md#quantile-ranges). |
| **Conditions** (Query Row Count, Query Value Frequency) | Build conditions with the condition builder, as for a row condition. See [Native Query](../reference/rules/consistency.md#native-query). |

Default values are filled in for you. Required fields are marked with **\***.

## The rule card

Each rule in the **Rules** section shows:

- the **rule name**, with an **Inactive** chip if it is switched off,
- the **rule definition** name and what it checks,
- the **Priority** chip and the **version** (`v1`, `v2`, …),
- the **Audit Trail**, **Edit** and **Delete rule** buttons.

## Edit a rule

1. Click **Edit** (pencil) on the rule card.
2. Change the name, description, priority or settings. The **Rule definition** cannot be changed; to use a different check, add a new rule.
3. Click <span class="ui">Save</span>.

Every saved change raises the rule's version by one. Past run results keep showing the version, and the settings, that were used at the time.

!!! warning "Version conflict"
    If someone else saved the same rule after you opened it, saving fails with **Version conflict. Expected: X, Actual: Y**. Close the dialog, open the rule again and repeat your change.

## Switch a rule off and on

To stop a rule from running without deleting it:

1. Click **Edit** on the rule.
2. Set the toggle at the bottom to **Inactive**.
3. Click <span class="ui">Save</span>.

The rule card turns grey and shows **Inactive**. Inactive rules are skipped when the job runs. Set the toggle back to **Active** to switch it on again.

## Delete a rule

Click **Delete rule** (bin) and confirm. The rule is removed from the suite. Past run results are kept.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The column list is empty or disabled | The suite has no data source or target table, or the table list has not been loaded. See [Connect a data source](connect-data-source.md#refresh-metadata). |
| **Connector does not support this rule** | The rule cannot run on this database. Choose another rule. |

## Related pages

- [Rule catalogue](../reference/rules/index.md)
- [Common rule settings](../reference/rule-settings.md)
- [Check only some rows (conditional rules)](conditional-rules.md)
