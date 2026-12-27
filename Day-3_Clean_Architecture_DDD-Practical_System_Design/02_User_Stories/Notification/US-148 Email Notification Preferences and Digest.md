# US-148 Email Notification Preferences and Digest

| Field | Value |
|---|---|
| ID | US-148 |
| Title | Email Notification Preferences and Digest |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-145, FR-146 |

## Story

As a Job Seeker, I want to configure my email notification preferences, including immediate or digest delivery, so that I get the emails I want, as often as I want.

## Acceptance Criteria

1. **Choose event types**
   - **Given** I open notification settings
   - **When** I turn email off for an event type
   - **Then** I no longer receive emails for it
2. **Immediate**
   - **Given** I chose immediate delivery for an event type
   - **When** such an event happens
   - **Then** an email is sent straight away
3. **Digest**
   - **Given** I chose digest delivery for an event type
   - **When** such events happen during the digest period
   - **Then** I receive one email listing them at the end of the period

## SRS Traceability

- **FR-145** (SHALL): “The system SHALL allow users to configure their email notification preferences.”
- **FR-146** (SHALL): “The system SHALL support both immediate and digest email notifications.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Open question: the digest period (daily, weekly) is not stated.
- Depends on: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).
- Needed by: [US-081 Save Searches with New-Job Alerts](../Job%20Search%20%26%20Discovery/US-081%20Save%20Searches%20with%20New-Job%20Alerts.md), [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md), [US-150 Anti-Spam Compliant Email](../Notification/US-150%20Anti-Spam%20Compliant%20Email.md), [US-153 Weekly Job Recommendations](../Recommendation/US-153%20Weekly%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
