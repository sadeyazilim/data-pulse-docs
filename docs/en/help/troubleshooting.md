# Troubleshooting

Find the message or symptom you see, then follow the advice.

## Access and navigation

| Symptom | Cause | What to do |
|---|---|---|
| Signing in brings you back to the sign-in page | SSO sign-in did not complete. | Try again; if it persists, contact your administrator. |
| Pages show **No data available** or **Select a domain first** | No domain, or the wrong domain, is selected. | Choose the domain under **Context Domain** at the bottom of the left menu. |
| A domain is missing from **Context Domain** | You are not assigned to it. | Ask an administrator to assign you. |
| **Missing required roles: […]** | Your role does not allow the action. | See [Roles and permissions](../reference/roles.md); ask an administrator. |
| **404 Not Found!** | The address is wrong or the item no longer exists. | Open Data Pulse from its start address. |
| A link to a suite, job or data source shows an access error | The item belongs to a domain you are not assigned to. | Ask an administrator to assign you to that domain. |

## Data sources

| Symptom | What to do |
|---|---|
| **Connection failed. — … [AUTH_FAILED]** | Check user name and password. |
| **Connection failed. — … [TIMEOUT]** or **[UNREACHABLE_HOST]** | Check host and port; ask your network team whether Data Pulse can reach the database. |
| **Connection failed. — … [SSL_ERROR]** | Change the SSL/TLS settings to match the server. |
| **Metadata sync failed.** | Test the connection. If the password changed, edit the connection and enter the credentials again. |
| A new table or column is missing in the pickers | Click **Refresh Metadata** on the connection. |

## Suites and rules

| Symptom | What to do |
|---|---|
| **Target Table** or column list is empty | Choose a source connection first; refresh its metadata. |
| **Request validation failed.** when saving a suite | Choose both **Source connection** and **Target Table**. |
| `/: must have required property '…'` | A required rule setting is empty. Fill it in. |
| **Version conflict. Expected: X, Actual: Y** | Someone else changed the rule. Close and reopen it, then repeat your change. |

## Jobs, schedules and runs

| Symptom | What to do |
|---|---|
| **DQ Job already exists** | Job names must be unique; choose another name. |
| The **Run** button is disabled | Activate the job. |
| **A run is already in progress for this job** | Wait for the current run to finish. |
| A scheduled run did not happen | Check that the job and schedule are active, the start date has passed and the end date has not. Remember that trigger times use the platform time zone. |
| The run is **Timeout** | The run took too long. Split suites across jobs or review slow rules. |
| The run is **Error** / **Partial Error** | Open the run, find rules with an **Error Log** and fix the cause. |
| A rule passes but you expected failures | Check the **Success Threshold** and, for conditional rules, whether any rows match the condition. |

## Notifications

| Symptom | What to do |
|---|---|
| No notification arrived | Check that the notification rule is active and its trigger condition fits the run's status. |
| No email arrived | Check that your profile has an email address and the target uses an **Email** channel. |
| **Custom email recipients aren't supported on the In-app channel.** | Use an Email channel for custom addresses. |
| A webhook call does not reach the other system | Check the **Request URL** and authentication in **Live preview** of the Webhook template. The other system must answer with a `2xx` status and must not redirect. See [Webhook templates](../guides/notifications/notification-templates.md#webhook-templates). |
| A placeholder shows nothing | Check its spelling in [Template placeholders](../reference/placeholders.md). |

## Dashboard and reports

| Symptom | What to do |
|---|---|
| Today's checks are not in the figures | Figures are updated overnight; check tomorrow, or use **Job History** now. |
| **Date range cannot exceed 366 days** | Choose a shorter period. |
| **Could not create the PDF file** | Try again. |

## Still stuck?

Contact your Data Pulse support team. Include the page, the exact message, the time it happened, and — for runs — the job name and run time.
