# Set up notification rules

A notification rule belongs to a job. It says **when** a run of that job should notify someone, **who** is notified and **through which channel**.

## Prerequisites

- The **Admin** or **DomainManager** role.
- An **active** job. See [Create a job and assign suites](../jobs/create-job.md).

## Create a notification rule

1. Open the job (**Management → Jobs**, then click the job card).
2. In the **Notification Rules** section, click <span class="ui">New Rule</span>.
3. **Rule name** — required, up to 100 characters. Example: `Tell the CRM team about failures`.
4. **Description** — optional.
5. **Trigger condition** — when to notify (see below). Default: **On failure**.
6. If you chose **On threshold**, set **Threshold type** and **Threshold (≥)**.
7. Under **Targets**, fill in at least one target:
    1. **Channel** — for example *In-App*, *Email SMTP* or *Default Webhook*. Each option shows its type.
    2. **Recipient** — **User**, **Group** or **Custom email**. A Webhook channel has no recipient: the call is defined in the template.
    3. Pick the user (type at least 2 characters to search), pick the group, or type the email address.
    4. **Template (optional)** — leave empty to use the **Default template** of the channel type. Only templates of the channel's type are listed. For a Webhook channel this field is called **API call template** and is required; see [Webhook templates](notification-templates.md#webhook-templates).
8. Click **+ Add target** to notify more recipients, or × (**Remove target**) to remove one.
9. Click <span class="ui">Save</span>.

## Trigger conditions

A rule is checked once for every run of the job, when the run has finished — whether it was started by a schedule, by **Run**, or from outside the application.

| Trigger condition | Notifies when the run status is |
|---|---|
| **On failure** | Failed, Partial Failed, Error, Partial Error or Timeout |
| **Only error** | Error, Partial Error or Timeout (technical problems only — not data check failures) |
| **On success** | Success |
| **Always** | any final status |
| **On threshold** | the chosen count is at least the threshold (see below) |

### Threshold types

| Threshold type | Counts |
|---|---|
| **Failed rules** | rules whose data check failed |
| **Error rules** | rules that could not be completed because of a technical problem |
| **Total problems** | failed rules plus error rules |

Example: **Threshold type** *Failed rules*, **Threshold (≥)** `5` notifies only when five or more rules fail in one run.

## Recipients

| Recipient | Who receives it | Channels |
|---|---|---|
| **User** | that user | In-app and Email |
| **Group** | every member of the group, each separately | In-app and Email |
| **Custom email** | the email address you type | Email only |
| — (no recipient) | the other system called by the **API call template** | Webhook only |

Users without an email address in their profile do not receive email notifications.

## The notification rule card

Each rule shows its name, a coloured trigger chip (**On failure**, **On success**, **Only error**, **On threshold**, **Always**), its description and the number of targets (`2 target(s)`).

- **Switch** — turns the rule on or off immediately. Inactive rules send nothing.
- **Edit** — opens the rule. Saving replaces the whole target list with what is in the form.
- **Delete** — removes the rule after confirmation.

## Validation messages

| Message | What to do |
|---|---|
| **Rule name is required.** | Enter a name. |
| **A threshold value is required for the threshold condition.** | Enter a whole number of at least 1. |
| **At least one target is required.** | Add a target. |
| **Each target needs a channel.** / **Each target needs a recipient.** | Complete every target row. |
| **Enter a valid email address.** | Correct the custom email address. |
| **Custom email recipients aren't supported on the In-app channel.** | Choose an Email channel, or a User or Group recipient. |
| **Webhook targets need an API call template.** | Select a Webhook template in **API call template**. |

## Related pages

- [Manage notification templates](notification-templates.md)
- [Your notification feed](notification-feed.md)
- [Run and result statuses](../../reference/statuses.md)
