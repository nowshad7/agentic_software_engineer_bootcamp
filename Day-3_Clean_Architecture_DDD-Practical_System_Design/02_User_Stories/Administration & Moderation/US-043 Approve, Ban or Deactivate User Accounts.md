# US-043 Approve, Ban or Deactivate User Accounts

| Field | Value |
|---|---|
| ID | US-043 |
| Title | Approve, Ban or Deactivate User Accounts |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-39 |

## Story

As a MoL / PEF Administrator, I want to approve, ban or deactivate user accounts, so that only legitimate users stay active on the platform.

## Acceptance Criteria

1. **Approve**
   - **Given** an account is waiting for approval
   - **When** I approve it
   - **Then** the account becomes active
2. **Ban**
   - **Given** an account breaks platform policies
   - **When** I ban it
   - **Then** the user can no longer sign in
   - **And** the action and its reason are written to the admin audit log
3. **Deactivate**
   - **Given** an account is active
   - **When** I deactivate it
   - **Then** the user can no longer sign in
   - **And** their profile or jobs are hidden from other users

## SRS Traceability

- **FR-39** (SHALL): “The system SHALL provide user management capabilities for administrators, including the ability to view, approve, ban, or deactivate user accounts, reset account credentials, and monitor account statuses.”

## Notes

- Open question: the difference between ban and deactivate (for example whether a banned user may register again) is not stated.
- Depends on: [US-041 Administrator User Management Interface](../Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
