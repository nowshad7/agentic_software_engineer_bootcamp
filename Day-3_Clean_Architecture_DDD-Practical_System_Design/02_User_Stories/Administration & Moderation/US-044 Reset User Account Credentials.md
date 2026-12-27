# US-044 Reset User Account Credentials

| Field | Value |
|---|---|
| ID | US-044 |
| Title | Reset User Account Credentials |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-39 |

## Story

As a MoL / PEF Administrator, I want to reset a user's account credentials, so that users who are locked out can regain access.

## Acceptance Criteria

1. **Reset**
   - **Given** a user cannot sign in
   - **When** I reset their credentials
   - **Then** the old password stops working
   - **And** the user receives a way to set a new password on their registered contact
2. **Audit**
   - **Given** I have reset credentials
   - **When** I open the admin audit log
   - **Then** the reset is recorded with my name and the time

## SRS Traceability

- **FR-39** (SHALL): “The system SHALL provide user management capabilities for administrators, including the ability to view, approve, ban, or deactivate user accounts, reset account credentials, and monitor account statuses.”

## Notes

- Assumption: the administrator never sees or sets the new password; the user sets it.
- Depends on: [US-041 Administrator User Management Interface](../Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md), [US-157 Reset Forgotten Password by SMS](../Identity%20%26%20Access/US-157%20Reset%20Forgotten%20Password%20by%20SMS.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).
- Needed by: [US-045 Assist Users with Account Recovery and Technical Issues](../Administration%20%26%20Moderation/US-045%20Assist%20Users%20with%20Account%20Recovery%20and%20Technical%20Issues.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
