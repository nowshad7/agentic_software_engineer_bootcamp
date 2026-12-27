# US-146 Email Notifications for Important Events

| Field | Value |
|---|---|
| ID | US-146 |
| Title | Email Notifications for Important Events |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-143 |

## Story

As a Job Seeker, I want email notifications for important events and updates, so that I do not miss things that need my attention.

## Acceptance Criteria

1. **Important event**
   - **Given** an important event happens for me, such as a new matching job or a verification result
   - **When** the event is raised
   - **Then** an email about it is sent to my registered email address
2. **Preferences respected**
   - **Given** I turned off email for that event type
   - **When** the event is raised
   - **Then** no email is sent

## SRS Traceability

- **FR-143** (SHALL): “The system SHALL send email notifications for important events and updates.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Open question: the list of important events is not stated; examples come from the context map.
- Depends on: [US-148 Email Notification Preferences and Digest](../Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md), [US-147 Customisable Email Templates](../Notification/US-147%20Customisable%20Email%20Templates.md).
- Needed by: [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md), [US-052 Suspend or Remove Inappropriate Job Offerings](../Administration%20%26%20Moderation/US-052%20Suspend%20or%20Remove%20Inappropriate%20Job%20Offerings.md), [US-056 Verify Email Address](../Identity%20%26%20Access/US-056%20Verify%20Email%20Address.md), [US-136 Performance and Anomaly Alerts](../System%20Performance%20Monitoring/US-136%20Performance%20and%20Anomaly%20Alerts.md), [US-141 Schedule Recurring Reports with Automated Distribution](../Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
