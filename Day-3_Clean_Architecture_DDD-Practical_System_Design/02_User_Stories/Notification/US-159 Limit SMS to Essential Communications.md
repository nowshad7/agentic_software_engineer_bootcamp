# US-159 Limit SMS to Essential Communications

| Field | Value |
|---|---|
| ID | US-159 |
| Title | Limit SMS to Essential Communications |
| Actor | System |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-158 |

## Story

As the System, I want to limit SMS to essential communications, so that users are not overwhelmed and SMS costs stay controlled.

## Acceptance Criteria

1. **Essential types only**
   - **Given** an event is not on the essential SMS list
   - **When** the event is raised
   - **Then** no SMS is sent for it, only email or in-app
2. **Essential type**
   - **Given** an event is on the essential SMS list, such as a registration code
   - **When** the event is raised
   - **Then** an SMS is sent

## SRS Traceability

- **FR-158** (SHALL): “The system SHALL limit SMS notifications to essential communications to avoid overwhelming users.”

## Notes

- Assumption: an administrator-maintained list of essential SMS types; the SRS does not define "essential".
- Depends on: [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
