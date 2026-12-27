# US-161 Telecom-Compliant SMS Messaging

| Field | Value |
|---|---|
| ID | US-161 |
| Title | Telecom-Compliant SMS Messaging |
| Actor | System |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-160 |

## Story

As the System, I want to send SMS only in ways that comply with telecommunications regulations, so that the platform does not break the law when messaging users.

## Acceptance Criteria

1. **Consent**
   - **Given** a user has not opted in to optional SMS
   - **When** an optional SMS would be sent
   - **Then** it is not sent
2. **Allowed hours**
   - **Given** the regulations restrict sending hours for non-urgent SMS
   - **When** a non-urgent SMS is due outside those hours
   - **Then** it is held until the allowed hours

## SRS Traceability

- **FR-160** (SHALL): “The system SHALL comply with telecommunications regulations regarding SMS messaging.”

## Notes

- Assumption: consent and sending hours are examples; the applicable telecom regulations must be confirmed.
- Depends on: [US-158 Opt In to SMS Notifications](../Notification/US-158%20Opt%20In%20to%20SMS%20Notifications.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
