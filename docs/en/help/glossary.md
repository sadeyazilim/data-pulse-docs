# Glossary

**Active / Inactive**
:   Whether a job, suite, rule, schedule or notification rule is in use. Inactive items are kept but do not run or send anything.

**Audit Trail**
:   The change history of one item, such as a job or a rule.

**Audit Logs**
:   The full record of events on the platform. See [Review audit logs](../guides/monitoring/audit-logs.md).

**Category / Category type**
:   How rule definitions are grouped. Five category types (Completeness, Accuracy, Consistency, Validity, Uniqueness) contain categories such as *Null Checks* or *Range Checks*.

**Channel**
:   The way a notification is delivered, such as **In-app** or **Email**.

**Conditional rule**
:   A rule with a **Row Condition** that checks only matching rows. See [Conditional rules](../guides/conditional-rules.md).

**Context Domain**
:   The domain you are working in, chosen at the bottom of the left menu.

**Data source / Source connection**
:   A saved connection to one of your databases.

**Domain**
:   A workspace for one business area. People see only the domains they are assigned to.

**Error (result)**
:   A check that could not be completed for technical reasons. It says nothing about the data.

**Failed (result)**
:   A check that ran and found data that does not meet the rule.

**Failed Rows Sample**
:   Example rows that broke a rule, shown under **Show Detail** in the run result.

**Health pulse**
:   The strip under the header showing recent run activity.

**Job**
:   A group of suites that run together, on a schedule or on demand.

**Metadata**
:   The list of tables and columns of a data source, used by the pickers in suites and rules.

**Notification rule**
:   A job setting that decides when and to whom notifications are sent.

**Observed**
:   The value Data Pulse measured for a rule, for example a row count or an average.

**Priority**
:   Importance from 1 to 10 for suites and rules. 8–10 is *VERY IMPORTANT*, 4–7 *IMPORTANT*, 1–3 *GENERAL*.

**Quality score**
:   The percentage of checks that passed in a period, leaving out checks that ended in an error.

**Rule**
:   One check in a suite, built from a rule definition and your settings.

**Rule definition**
:   A ready-made type of check from the Rules Library.

**Run**
:   One execution of a job, with the result of every suite and rule.

**Schedule**
:   A setting that starts a job automatically at given times.

**Scope**
:   What a rule looks at: a column, a pair of columns, a list of columns, the whole table or a query.

**Success Threshold**
:   The share of rows (0–1) that must meet a rule for it to pass.

**Suite**
:   A set of rules for one table.

**Target table**
:   The table a suite checks.

**Template**
:   The subject and text of a notification, with placeholders.

**Trigger type**
:   How a run was started: Scheduled, Manual or API.

**Unexpected**
:   The number and share of rows that broke a rule.

**Version**
:   A rule's revision number. It increases every time the rule is saved.
