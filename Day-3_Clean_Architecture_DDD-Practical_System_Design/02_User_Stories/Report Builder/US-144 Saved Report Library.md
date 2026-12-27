# US-144 Saved Report Library

| Field | Value |
|---|---|
| ID | US-144 |
| Title | Saved Report Library |
| Actor | Government Official |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-141 |

## Story

As a Government Official, I want a library of saved reports, so that I can open the reports I use often in one step.

## Acceptance Criteria

1. **Save**
   - **Given** I have built or run a report
   - **When** I save it
   - **Then** it is added to the library
2. **Open**
   - **Given** the library holds saved reports
   - **When** I open one
   - **Then** it runs with its saved settings

## SRS Traceability

- **FR-141** (SHOULD): “The system SHOULD maintain a library of saved reports for quick access.”

## Notes

- Depends on: [US-143 Report Builder Interface](../Report%20Builder/US-143%20Report%20Builder%20Interface.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
