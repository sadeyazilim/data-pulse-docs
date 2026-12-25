# Signing in and finding your way

This page shows how to sign in to Data Pulse, how the screen is organised, and how to choose the domain you work in.

## Sign in

Data Pulse uses your corporate Single Sign-On (SSO) account. There is no separate Data Pulse password.

1. Open the Data Pulse address your organisation gave you.
2. On the **Welcome Back** screen, click <span class="ui">Continue with SSO</span>.
3. Sign in on your company's sign-in page if you are asked to.
4. You return to Data Pulse automatically and land on the **Dashboard**.

Your Data Pulse account is created the first time you sign in. If you opened a link to a specific page (for example a report someone shared) before signing in, you are taken to that page instead of the Dashboard.

!!! info "No access?"
    If you cannot sign in, or you sign in but see no data, ask your administrator to give you access and to assign you to a domain. See [Domains and users](../administration/domains-and-users.md).

## Stay signed in and sign out

Your session renews automatically while you use Data Pulse. If you leave the application idle for a long time, you are asked to sign in again the next time you do something.

To sign out, click the red <span class="ui">Logout</span> button at the bottom of the left menu. The **You have logged out** page confirms that your session is closed; click <span class="ui">Login</span> to sign in again.

## The screen at a glance

![The Data Pulse dashboard: the left menu, the page header and the page content](../assets/screenshots/screen-overview.png)

The left menu is on the left. Across the top are the page title, notifications and your name and role, with a strip of the most recent runs below them. The page content fills the rest of the screen.

### Left menu

The left menu groups the pages. Only one group is open at a time; the group of the page you are on opens automatically.

| Menu | Pages |
|---|---|
| **Dashboard** | [Dashboard](../guides/monitoring/dashboard.md) |
| **Data Monitoring** | [Job History](../guides/jobs/review-results.md) |
| **Reports** | Quality Coverage · Pass/Fail Distribution · Asset & Table Health · Historical Quality Trends · Health Scores by Data Source · Performance & Latency Diagnostic — see [Use the reports](../guides/monitoring/reports.md) |
| **Management** | [Jobs](../guides/jobs/create-job.md) · [Suites](../guides/create-suite.md) · [Rules Library](../reference/rules/index.md) |
| **System** | [Data Sources](../guides/connect-data-source.md) · [Settings](../administration/settings.md) · [Domains](../administration/domains-and-users.md) · [Audit Logs](../guides/monitoring/audit-logs.md) · [Notification Templates](../guides/notifications/notification-templates.md) · [System Scheduled Tasks](../administration/system-scheduled-tasks.md) |

What you can do depends on your role. See [Roles and permissions](../reference/roles.md).

### Header

- **Page title and description** on the left.
- **Notifications bell** with the number of unread notifications. See [Your notification feed](../guides/notifications/notification-feed.md).
- **Your name, your role and your initials** on the right.

On narrow screens the left menu is hidden; open it with the menu button (☰) in the header.

## Choose your context domain

Everything you see — jobs, suites, data sources, run history, the dashboard and reports — belongs to the domain selected under **Context Domain** at the bottom of the left menu.

1. Open the **Context Domain** list at the bottom of the left menu.
2. Select the domain you want to work in.
3. The page you are on reloads with that domain's data.

Data Pulse remembers your choice on this browser.

!!! warning "Empty pages?"
    If a page says **No data available** or **Select a domain first**, check that the right domain is selected.

## Change language and theme

Below the domain selector:

- Click the language button (🌐 **English** / **Türkçe**) to switch between English and Turkish. The page reloads in the new language.
- Click the sun/moon switch to change between the light and the dark theme.

Both choices are remembered on this browser.

## The system health pulse

The thin strip under the header shows the most recent activity in your context domain — by default the last 30 minutes.

- Each bar is a time slot (by default one minute).
- The **colour** shows the most common outcome of the suite runs that finished in that slot: green for success, amber for failures, red for errors. A grey, faded bar means nothing ran.
- The **height** shows how long the runs took, compared with the slowest slot in the window.
- Hover over a bar to see its time, number of runs, successes, failures, errors and average duration.
- The totals on the right summarise the whole window: **runs**, **ok**, **fail**, **err** and **avg** duration.

The strip refreshes every 30 seconds. Administrators can change the window and the bar width under [General settings](../administration/settings.md).

## Related pages

- [Key concepts](key-concepts.md)
- [Your first quality check](first-quality-check.md)
- [Roles and permissions](../reference/roles.md)
