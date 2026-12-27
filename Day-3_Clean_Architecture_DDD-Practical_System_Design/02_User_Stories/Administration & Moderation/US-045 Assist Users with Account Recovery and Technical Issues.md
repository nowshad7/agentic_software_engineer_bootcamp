# US-045 Assist Users with Account Recovery and Technical Issues

| Field | Value |
|---|---|
| ID | US-045 |
| Title | Assist Users with Account Recovery and Technical Issues |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-40 |

## Story

As a MoL / PEF Administrator, I want tools to help users recover their accounts and solve technical issues, so that users get support when self-service is not enough.

## Acceptance Criteria

1. **Look up the account**
   - **Given** a user reports a problem
   - **When** I find their account
   - **Then** I see its status, activation state and recent access log entries
2. **Resend activation**
   - **Given** a user never received the activation code
   - **When** I resend it
   - **Then** a new activation code is sent to their registered mobile number

## SRS Traceability

- **FR-40** (SHALL): “The system SHALL provide tools for administrators to assist users with account recovery and technical issues, view pending employer registrations and approve them based on submitted profile information.”

## Notes

- Assumption: the recovery tools are account lookup, resend activation and credential reset; the SRS does not list them.
- Depends on: [US-041 Administrator User Management Interface](../Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md), [US-044 Reset User Account Credentials](../Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md), [US-061 Access Logs for Security Monitoring](../Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
