# Manage notification templates

A template decides what a notification says. For a webhook, the template defines the call that is made: the web address, the parameters and how to sign in. Templates contain placeholders, such as `{job_name}`, that are replaced with the details of the run.

## Prerequisites

- The **Admin** or **DomainManager** role.

## The Notification Templates page

Open **System → Notification Templates**.

- **Search templates...** — find a template by name.
- **All types** — show templates of one channel type: **Email**, **In-app** or **Webhook**.
- <span class="ui">New Template</span> — create a template.

The table shows **Name**, **Channel type**, **Default** and **Created**, with **Edit** and **Delete** actions.

Two templates are provided: **Default Email Template** and **Default In-App Template**. There is no default Webhook template; create one before you add a webhook target to a notification rule.

## Create or edit a template

1. Click <span class="ui">New Template</span>, or **Edit** on a row.
2. **Template name** — required, up to 100 characters.
3. **Channel type** — **Email**, **In-app** or **Webhook**. You cannot change it after the template is created. For **Webhook**, continue with [Webhook templates](#webhook-templates).
4. **Subject template** — the email subject. Shown only for **Email**.
5. **Body template** — required; the text of the notification.
6. To insert a placeholder, put the cursor where you want it and click a chip under **Available placeholders**.
7. Turn on **Default template for this channel type** if this template should be used whenever a notification rule target has no template selected. Webhook templates do not have this option; a webhook target always names its template.
8. Check the result in **Live preview** (see below).
9. Click <span class="ui">Save</span>.

### Example

```text
Subject:  [Data Pulse] {job_name} finished with {status}

Body:     Job "{job_name}" finished with status {status}.
          Rules checked: {total_rules}
          Passed: {passed_rules} · Failed: {failed_rules} · Errors: {error_rules}
          Run ID: {run_id}
          {error}
```

All placeholders are listed in [Template placeholders](../../reference/placeholders.md).

## Preview a template

The right side of the dialog is a **Live preview**.

1. Edit the example values in **Sample context (JSON)** if you like, for example change `"status"` to `"FAILED"`.
2. Click **Preview**.
3. The rendered **Subject** (Email only) and **Body** appear below.

If the sample is not valid JSON, you see **Sample context must be valid JSON.**

## Webhook templates {#webhook-templates}

A Webhook template describes a call to another system, for example a ticketing tool or a chat bot, made each time a notification rule fires. Instead of **Subject template** and **Body template**, the dialog shows the fields of the call.

### Define the call

1. **Template name**, and **Channel type** **Webhook**.
2. Choose the method with the **GET** / **POST** switch next to the address. Default: **GET**.
3. **Request URL** — the full address, starting with `http://` or `https://`, for example `https://api.example.com/hook`. Placeholders are not allowed here. The address and the parameters are stored in plain text, so never put a token or password in them; enter it under **Authentication**.
4. Under **Parameters**, click <span class="ui">Add parameter</span> and fill in **Name** and **Value** for each piece of information to send. Values may contain placeholders, for example `{job_name}`. Click × (**Remove parameter**) to remove a row; completely empty rows are ignored.
    - With **GET**, the parameters are added to the address as a query string.
    - With **POST**, the parameters are sent as a JSON body, one field per parameter.
5. Under **Authentication**, choose how Data Pulse signs in to the other system (see below).
6. To add a placeholder, click a chip under **Available placeholders**. If the cursor is in a parameter **Value**, the placeholder is inserted there; otherwise a new parameter is added, named after the placeholder.
7. Check the call in **Live preview**, then click <span class="ui">Save</span>. **Save** stays disabled until the address, the parameters and the authentication are valid.

### Example

*Open a ticket in another system when a job fails.*

| Field | Value |
|---|---|
| Method | **POST** |
| Request URL | `https://tickets.example.com/api/incidents` |
| Parameters | `title` = `Data Pulse: {job_name} {status}` · `run` = `{run_id}` · `failed` = `{failed_rules}` |
| Authentication type | **Bearer token** |

### Authentication

| Authentication type | What you enter | Sent to the other system as |
|---|---|---|
| **None** | nothing | — |
| **Bearer token** | **Token** — paste the token only | `Authorization: Bearer <token>` |
| **Basic auth** | **Username** and **Password** | `Authorization: Basic …` |
| **API key** | **Header name** (default `X-API-Key`) and **API key** | the header you named |
| **Custom headers** | one or more rows of **Header** and **Value**; <span class="ui">Add secret header</span> adds a row | the headers you entered |

Tokens, passwords and keys are stored encrypted and are never shown again, not even to you.

### Edit a template that has saved secrets

When you open a Webhook template that already has authentication saved, the saved headers are shown masked, for example `Authorization: ••••`. Choose what to do with them:

- **Keep saved** — keep them unchanged (the starting choice).
- **Replace** — enter new values. Choosing **None** here removes the saved values.
- **Remove all** — delete them when you save.

Saved secrets belong to the exact **Request URL** they were saved with. If you change the address, choose **Replace** or **Remove all**.

### Preview the call

Click **Preview** to see the call that would be made with the sample values:

- **Request · GET** or **Request · POST** — the full address, with the query string for GET.
- **Secret headers** — the header names, with their values masked.
- **JSON body** — the body, for POST only.

**Sample context (JSON)** is collapsed at the bottom of the preview; open it to change the example values.

### What the other system receives

- The call counts as delivered when the other system answers with a `2xx` status. Redirects are not followed and count as a failure.
- If the other system is temporarily unavailable or answers too slowly, the call is tried again a few times. Other errors are not retried.
- Each call carries an `X-DataPulse-Delivery-Id` header. If the same notification arrives twice, it has the same delivery id, so the other system can ignore the repeat.

### Webhook messages

| Message | What to do |
|---|---|
| **Request URL is required.** / **Enter a valid http or https URL.** | Enter the full address, starting with `http://` or `https://`. |
| **Placeholders aren't allowed in the URL; use them in parameter values.** | Move the placeholder into a parameter. |
| **Don't put a username or password in the URL; use a secret header.** | Remove them from the address and use **Basic auth** or another authentication type. |
| **Each parameter needs a name.** / **Parameter names must be unique.** | Give every parameter its own name. |
| **Parameter names may only contain letters, digits, '_', '.' and '-'.** | Rename the parameter. |
| **Parameter values can be at most 1000 characters.** / **At most 50 parameters are allowed.** | Shorten the values or send fewer parameters. |
| **Each secret header needs a name and a value.** / **Secret header names must be unique.** / **Invalid header name.** | Complete or correct the header rows. |
| **This header is set by the system and can't be used.** | Use another header name. Names such as `Host`, `Content-Type` and `User-Agent` are reserved. |
| **Header values may only contain printable ASCII characters (no accented letters or line breaks) and can't exceed 4096 characters.** | Remove accented letters and line breaks from the value. |
| **At most 20 secret headers are allowed.** | Remove headers you do not need. |
| **Enter the token.** / **Enter both username and password.** / **Enter the header name and the API key.** | Complete the authentication fields. |
| **The username can't contain ':'.** | Use a username without a colon. |
| **Saved secret headers cannot be kept when the URL changes. Replace or remove them.** | Choose **Replace** or **Remove all**. |

## Rules for writing templates

- Placeholders use single braces: `{job_name}`.
- An unknown placeholder is replaced with empty text.
- To show a literal brace, type it twice: `{{` or `}}`. A single unmatched `{` or `}` stops the template from rendering.
- In Webhook templates, placeholders work only in parameter values, not in the address or in parameter names.
- The default template cannot be deleted. Make another template the default first if you want to remove it.
- A Webhook template that a notification rule uses cannot be deleted.

## Delete a template

Click **Delete** on the row and confirm. **This cannot be undone.**

If you see **Şablon bir bildirim kuralında kullanılıyor; önce kuraldan kaldırın.** (*the template is used by a notification rule*), open every notification rule that uses the Webhook template, inactive rules included, and choose another template or remove the target. Then delete the template.

## Related pages

- [Template placeholders](../../reference/placeholders.md)
- [Set up notification rules](notification-rules.md)
