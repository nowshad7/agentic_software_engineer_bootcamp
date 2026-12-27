# US-142 Export Reports as PDF, Excel or CSV

| Field | Value |
|---|---|
| ID | US-142 |
| Title | Export Reports as PDF, Excel or CSV |
| Actor | Government Official |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-139 |

## Story

As a Government Official, I want to export reports as PDF, Excel or CSV, so that I can share and analyse them outside the platform.

## Acceptance Criteria

1. **Export**
   - **Given** I am viewing a report
   - **When** I export it as PDF, Excel or CSV
   - **Then** I receive a file in that format with the same data
2. **Offered formats**
   - **Given** I am viewing a report
   - **When** I look at the export options
   - **Then** only PDF, Excel and CSV are offered

## SRS Traceability

- **FR-139** (SHOULD): “The system SHOULD support export of reports in common formats (PDF, Excel, CSV).”

## Notes

- Depends on: [US-145 Role-Based Report Access](../Report%20Builder/US-145%20Role-Based%20Report%20Access.md).
- Needed by: [US-053 Download Job Posting Reports by Sector, Region or Industry](../Labour%20Market%20Analytics/US-053%20Download%20Job%20Posting%20Reports%20by%20Sector%2C%20Region%20or%20Industry.md), [US-054 Download Registration, Search, Interaction and System Reports](../Labour%20Market%20Analytics/US-054%20Download%20Registration%2C%20Search%2C%20Interaction%20and%20System%20Reports.md), [US-141 Schedule Recurring Reports with Automated Distribution](../Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
