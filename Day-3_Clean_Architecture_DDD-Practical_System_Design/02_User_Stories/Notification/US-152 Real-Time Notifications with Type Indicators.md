# US-152 Real-Time Notifications with Type Indicators

| Field | Value |
|---|---|
| ID | US-152 |
| Title | Real-Time Notifications with Type Indicators |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-150, FR-154 |

## Story

As a Job Seeker, I want important events shown to me in real time, with a visual indicator for each notification type, so that I notice what matters as it happens and can tell notifications apart.

## Acceptance Criteria

1. **Real time**
   - **Given** I am signed in
   - **When** an important event happens for me
   - **Then** a notification appears without me reloading the page
2. **Type indicator**
   - **Given** I receive notifications of different types
   - **When** I look at them
   - **Then** each type has its own visual indicator, such as an icon or colour
3. **Unread count**
   - **Given** I have unread notifications
   - **When** I look at the notification icon
   - **Then** it shows the number of unread notifications

## SRS Traceability

- **FR-150** (SHALL): “The system SHALL display real-time notifications for important events and updates.”
- **FR-154** (SHALL): “The system SHALL support different notification types with appropriate visual indicators.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Assumption: an unread count is one of the visual indicators.
- Depends on: [US-151 In-App Notification Centre and History](../Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md), [US-154 In-App Notification Preferences](../Notification/US-154%20In-App%20Notification%20Preferences.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
