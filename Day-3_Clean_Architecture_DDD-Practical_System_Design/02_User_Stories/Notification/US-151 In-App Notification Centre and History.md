# US-151 In-App Notification Centre and History

| Field | Value |
|---|---|
| ID | US-151 |
| Title | In-App Notification Centre and History |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-149, FR-152 |

## Story

As a Job Seeker, I want an in-app notification centre that keeps a history of my notifications, so that I can review past notifications at any time.

## Acceptance Criteria

1. **Open the centre**
   - **Given** I have notifications
   - **When** I open the notification centre
   - **Then** my notifications are listed newest first
2. **History**
   - **Given** I received notifications last month
   - **When** I scroll the notification centre
   - **Then** the older notifications are still there

## SRS Traceability

- **FR-149** (SHALL): “The system SHALL provide an in-app notification center for users.”
- **FR-152** (SHALL): “The system SHALL maintain a notification history for users to review past notifications.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Open question: how long notification history is kept.
- Depends on: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).
- Needed by: [US-152 Real-Time Notifications with Type Indicators](../Notification/US-152%20Real-Time%20Notifications%20with%20Type%20Indicators.md), [US-154 In-App Notification Preferences](../Notification/US-154%20In-App%20Notification%20Preferences.md), [US-155 Mark, Delete and Act on Notifications](../Notification/US-155%20Mark%2C%20Delete%20and%20Act%20on%20Notifications.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
