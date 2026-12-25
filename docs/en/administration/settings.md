# General settings

General settings apply to every user of the platform.

## Prerequisites

- The **Admin** role.

## Change the settings

1. Open **System → Settings**.
2. In **General Settings**, change the values:

    | Setting | Meaning | Range | Default |
    |---|---|---|---|
    | **Health Pulse window (minutes)** | How much recent time the [system health pulse](../getting-started/signing-in.md#the-system-health-pulse) shows. | 1–1440 | 30 |
    | **Health Pulse bucket width (minutes)** | How many minutes one bar covers. It cannot be larger than the window. | 1–1440 | 1 |

3. Click <span class="ui">Save</span>. You see **Settings have been saved successfully.**

Values outside the range are corrected automatically when you save. The text under the form shows who made the last change and when.

### Choosing values

| Goal | Window | Bucket width |
|---|---|---|
| Watch live activity closely | 30 | 1 |
| See the last few hours | 240 | 10 |
| See the whole day | 1440 | 60 |

## Related pages

- [Signing in and finding your way](../getting-started/signing-in.md)
