# US-139 Report Templates with Parameters

| Field | Value |
|---|---|
| ID | US-139 |
| Title | Report Templates with Parameters |
| Actor | MoL / PEF Administrator |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-136 |

## Story

As a MoL / PEF Administrator, I want to define report templates with configurable parameters, so that the same report can be run for different periods, regions or sectors.

## Acceptance Criteria

1. **Define**
   - **Given** I am an authorised administrator
   - **When** I create a template with parameters such as period and region
   - **Then** the template is saved
2. **Run with parameters**
   - **Given** a template exists
   - **When** a user runs it with chosen parameter values
   - **Then** the report reflects those values

## SRS Traceability

- **FR-136** (SHOULD): “The system SHOULD allow administrators to define report templates with configurable parameters.”

## Notes

- Depends on: [US-145 Role-Based Report Access](../Report%20Builder/US-145%20Role-Based%20Report%20Access.md).
- Needed by: [US-140 Reports as Tables, Charts and Visualisations](../Report%20Builder/US-140%20Reports%20as%20Tables%2C%20Charts%20and%20Visualisations.md), [US-141 Schedule Recurring Reports with Automated Distribution](../Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
