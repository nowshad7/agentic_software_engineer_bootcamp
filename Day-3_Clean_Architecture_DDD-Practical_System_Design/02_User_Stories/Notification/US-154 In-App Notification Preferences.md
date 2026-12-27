# US-154 In-App Notification Preferences

| Field | Value |
|---|---|
| ID | US-154 |
| Title | In-App Notification Preferences |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-153 |

## Story

As a Job Seeker, I want to configure my in-app notification preferences, so that I see only the in-app notifications I care about.

## Acceptance Criteria

1. **Turn off a type**
   - **Given** I open notification settings
   - **When** I turn off in-app notifications for a type
   - **Then** I no longer get in-app notifications of that type
2. **Turn back on**
   - **Given** a type is turned off
   - **When** I turn it on
   - **Then** I get notifications of that type again

## SRS Traceability

- **FR-153** (SHALL): “The system SHALL allow users to configure their in-app notification preferences.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Depends on: [US-151 In-App Notification Centre and History](../Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md).
- Needed by: [US-081 Save Searches with New-Job Alerts](../Job%20Search%20%26%20Discovery/US-081%20Save%20Searches%20with%20New-Job%20Alerts.md), [US-152 Real-Time Notifications with Type Indicators](../Notification/US-152%20Real-Time%20Notifications%20with%20Type%20Indicators.md), [US-153 Weekly Job Recommendations](../Recommendation/US-153%20Weekly%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
