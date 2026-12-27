# US-158 Opt In to SMS Notifications

| Field | Value |
|---|---|
| ID | US-158 |
| Title | Opt In to SMS Notifications |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-157 |

## Story

As a Job Seeker, I want to opt in to SMS notifications and give the mobile number to use, so that I receive SMS only when I have agreed to.

## Acceptance Criteria

1. **Opt in**
   - **Given** I have not opted in to SMS notifications
   - **When** I opt in and give my mobile number
   - **Then** I start receiving SMS notifications at that number
2. **Opt out**
   - **Given** I opted in
   - **When** I opt out
   - **Then** I stop receiving optional SMS notifications

## SRS Traceability

- **FR-157** (SHALL): “The system SHALL allow users to opt-in to SMS notifications and provide their mobile number.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Open question: account activation and password reset SMS (FR-156) are assumed to be sent without opt-in, as they are part of the account process.
- Depends on: [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md).
- Needed by: [US-161 Telecom-Compliant SMS Messaging](../Notification/US-161%20Telecom-Compliant%20SMS%20Messaging.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
