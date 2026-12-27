# US-048 Define and Update System Settings

| Field | Value |
|---|---|
| ID | US-048 |
| Title | Define and Update System Settings |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-42 |

## Story

As a MoL / PEF Administrator, I want to define and update system settings when needed, so that the platform can be adjusted without a code change.

## Acceptance Criteria

1. **Update a setting**
   - **Given** I am an authorised administrator
   - **When** I change a system setting and save
   - **Then** the new value takes effect
2. **Unauthorised**
   - **Given** my role does not allow system settings
   - **When** I open system settings
   - **Then** access is refused
3. **Audit**
   - **Given** I changed a setting
   - **When** I open the admin audit log
   - **Then** the old and new values are recorded

## SRS Traceability

- **FR-42** (SHALL): “The system SHALL allow authorized administrators to define and update system settings if needed.”

## Notes

- Open question: the list of system settings is not stated; session timeout, password policy and match threshold are examples elsewhere in the SRS.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).
- Needed by: [US-058 Configurable Strong Password Policy](../Identity%20%26%20Access/US-058%20Configurable%20Strong%20Password%20Policy.md), [US-060 Configurable Session Timeout](../Identity%20%26%20Access/US-060%20Configurable%20Session%20Timeout.md), [US-123 Retention Policy for Activity Logs](../Activity%20Tracking/US-123%20Retention%20Policy%20for%20Activity%20Logs.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
