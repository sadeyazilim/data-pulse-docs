# Data sources and suites

Before Data Pulse can check anything, it needs to know **where** your data is and **what** correct data looks like.

| Page | When to use it |
|---|---|
| [Connect a data source](connect-data-source.md) | Add a database connection, test it and load its tables. |
| [Create a suite](create-suite.md) | Choose a table to check and set its priority. |
| [Add rules to a suite](add-rules.md) | Describe what correct data looks like for that table. |
| [Check only some rows (conditional rules)](conditional-rules.md) | Apply a rule only to rows that match a condition. |

The usual order is: **data source → suite → rules**. Then put the suite into a job — see [Jobs and runs](jobs/index.md).
