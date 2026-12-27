# US-056 Verify Email Address

| Field | Value |
|---|---|
| ID | US-056 |
| Title | Verify Email Address |
| Actor | Job Seeker |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-49 |

## Story

As a Job Seeker, I want to verify my email address, so that the platform can rely on it for notifications and account recovery.

## Acceptance Criteria

1. **Verification email**
   - **Given** I registered with an email address
   - **When** registration completes
   - **Then** a verification link is sent to that address
2. **Verify**
   - **Given** I received the verification link
   - **When** I open it
   - **Then** my email address is marked verified
3. **Changed email**
   - **Given** my email is verified
   - **When** I change it
   - **Then** the new address is unverified until I verify it

## SRS Traceability

- **FR-49** (SHALL): “The system SHALL implement secure authentication mechanisms including username/password, email verification, and multi-factor authentication options.”

## Notes

- Assumption: verification uses a link; the SRS says only "email verification". Applies to employers too.
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
