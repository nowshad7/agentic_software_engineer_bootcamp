# US-060 Configurable Session Timeout

| Field | Value |
|---|---|
| ID | US-060 |
| Title | Configurable Session Timeout |
| Actor | MoL / PEF Administrator |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-52 |

## Story

As a MoL / PEF Administrator, I want to configure the session timeout, so that unattended sessions on shared or public devices are closed.

## Acceptance Criteria

1. **Configure**
   - **Given** I am an authorised administrator
   - **When** I set the session timeout value
   - **Then** the value is saved
2. **Idle session ends**
   - **Given** a user has been idle longer than the timeout
   - **When** they act again
   - **Then** they are asked to sign in again

## SRS Traceability

- **FR-52** (SHALL): “The system SHALL provide session management with configurable timeout settings.”

## Notes

- Open question: whether timeouts differ by role (for example shorter for administrators).
- Depends on: [US-048 Define and Update System Settings](../Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
