# US-149 Email Notification Log

| Field | Value |
|---|---|
| ID | US-149 |
| Title | Email Notification Log |
| Actor | MoL / PEF Administrator |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-147 |

## Story

As a MoL / PEF Administrator, I want every email notification logged, so that I can confirm what was sent and investigate complaints.

## Acceptance Criteria

1. **Logged**
   - **Given** an email notification is sent
   - **When** sending ends
   - **Then** the log records recipient, type, time and send result
2. **Search**
   - **Given** I am an authorised administrator
   - **When** I search the log by recipient or date
   - **Then** the matching emails are listed

## SRS Traceability

- **FR-147** (SHALL): “The system SHALL log all emails notifications.”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
