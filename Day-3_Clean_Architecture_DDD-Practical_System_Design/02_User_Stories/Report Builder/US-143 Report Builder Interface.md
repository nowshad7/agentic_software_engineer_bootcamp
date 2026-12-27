# US-143 Report Builder Interface

| Field | Value |
|---|---|
| ID | US-143 |
| Title | Report Builder Interface |
| Actor | Government Official |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-140 |

## Story

As a Government Official, I want a report builder interface, available to users with the right permissions, so that I can build the report I need myself.

## Acceptance Criteria

1. **Build a report**
   - **Given** I have report builder permission
   - **When** I choose data, filters and a layout
   - **Then** the report is built and shown
2. **No permission**
   - **Given** I lack report builder permission
   - **When** I open the report builder
   - **Then** access is refused

## SRS Traceability

- **FR-140** (SHOULD): “The system SHOULD provide a report builder interface for users with appropriate permissions.”

## Notes

- Depends on: [US-145 Role-Based Report Access](../Report%20Builder/US-145%20Role-Based%20Report%20Access.md), [US-140 Reports as Tables, Charts and Visualisations](../Report%20Builder/US-140%20Reports%20as%20Tables%2C%20Charts%20and%20Visualisations.md).
- Needed by: [US-144 Saved Report Library](../Report%20Builder/US-144%20Saved%20Report%20Library.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
