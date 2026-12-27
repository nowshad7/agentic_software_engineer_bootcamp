# US-140 Reports as Tables, Charts and Visualisations

| Field | Value |
|---|---|
| ID | US-140 |
| Title | Reports as Tables, Charts and Visualisations |
| Actor | Government Official |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-137 |

## Story

As a Government Official, I want reports as tabular data, charts and visualisations, so that I can read the figures in the form that suits the question.

## Acceptance Criteria

1. **Table**
   - **Given** I run a report
   - **When** I choose the table view
   - **Then** the data is shown as a table
2. **Chart**
   - **Given** I run a report
   - **When** I choose a chart view
   - **Then** the same data is shown as a chart

## SRS Traceability

- **FR-137** (SHOULD): “The system SHOULD support various report formats including tabular data, charts, and visualizations.”

## Notes

- Depends on: [US-139 Report Templates with Parameters](../Report%20Builder/US-139%20Report%20Templates%20with%20Parameters.md).
- Needed by: [US-143 Report Builder Interface](../Report%20Builder/US-143%20Report%20Builder%20Interface.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
