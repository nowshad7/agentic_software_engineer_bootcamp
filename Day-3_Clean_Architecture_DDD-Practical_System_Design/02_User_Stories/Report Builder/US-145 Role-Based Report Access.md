# US-145 Role-Based Report Access

| Field | Value |
|---|---|
| ID | US-145 |
| Title | Role-Based Report Access |
| Actor | MoL / PEF Administrator |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-142 |

## Story

As a MoL / PEF Administrator, I want access controls so each user can view only the reports appropriate to their role, so that sensitive figures are not exposed.

## Acceptance Criteria

1. **Allowed**
   - **Given** a report is assigned to a role
   - **When** a user with that role opens it
   - **Then** the report is shown
2. **Refused**
   - **Given** a report is not assigned to a user's role
   - **When** they try to open it
   - **Then** access is refused

## SRS Traceability

- **FR-142** (SHOULD): “The system SHOULD implement access controls to ensure users can only view reports appropriate to their role.”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-138 Power BI Reporting Integration](../Report%20Builder/US-138%20Power%20BI%20Reporting%20Integration.md), [US-139 Report Templates with Parameters](../Report%20Builder/US-139%20Report%20Templates%20with%20Parameters.md), [US-142 Export Reports as PDF, Excel or CSV](../Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md), [US-143 Report Builder Interface](../Report%20Builder/US-143%20Report%20Builder%20Interface.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
