# US-061 Access Logs for Security Monitoring

| Field | Value |
|---|---|
| ID | US-061 |
| Title | Access Logs for Security Monitoring |
| Actor | MoL / PEF Administrator |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-53 |

## Story

As a MoL / PEF Administrator, I want detailed access logs, so that I can monitor security and audit who accessed the platform.

## Acceptance Criteria

1. **Access recorded**
   - **Given** any user signs in, signs out or is refused access
   - **When** the event happens
   - **Then** the log records the user, the event, the time and the source address
2. **Search**
   - **Given** I am an authorised administrator
   - **When** I filter access logs by user or date
   - **Then** the matching entries are listed

## SRS Traceability

- **FR-53** (SHALL): “The system SHALL maintain detailed access logs for security monitoring and auditing.”

## Notes

- Assumption: the recorded fields; the SRS says "detailed access logs".
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-045 Assist Users with Account Recovery and Technical Issues](../Administration%20%26%20Moderation/US-045%20Assist%20Users%20with%20Account%20Recovery%20and%20Technical%20Issues.md), [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md), [US-124 MoL Live Dashboard of Current Logins](../Activity%20Tracking/US-124%20MoL%20Live%20Dashboard%20of%20Current%20Logins.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
