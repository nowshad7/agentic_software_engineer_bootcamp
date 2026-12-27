# US-160 Track and Log SMS Delivery

| Field | Value |
|---|---|
| ID | US-160 |
| Title | Track and Log SMS Delivery |
| Actor | MoL / PEF Administrator |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-159 |

## Story

As a MoL / PEF Administrator, I want every SMS logged with its delivery status, so that I can monitor SMS delivery and troubleshoot problems.

## Acceptance Criteria

1. **Logged**
   - **Given** an SMS is sent
   - **When** the gateway reports its status
   - **Then** the log records the recipient, message type, time and delivery status
2. **Failed delivery**
   - **Given** an SMS was not delivered
   - **When** I search the log
   - **Then** I find it with its failure status

## SRS Traceability

- **FR-159** (SHALL): “The system SHALL track SMS delivery status for monitoring and troubleshooting. + loging as sms messages”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
