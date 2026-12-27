# US-131 Periodic Labour Market Reports

| Field | Value |
|---|---|
| ID | US-131 |
| Title | Periodic Labour Market Reports |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-127 |

## Story

As a Government Official, I want periodic labour market reports generated for government stakeholders, so that decision-makers receive regular evidence without asking for it.

## Acceptance Criteria

1. **Generated each period**
   - **Given** a reporting period ends
   - **When** the report runs
   - **Then** a labour market report for that period is generated
2. **Delivered**
   - **Given** a periodic report is generated
   - **When** distribution runs
   - **Then** it reaches the government stakeholders on its distribution list

## SRS Traceability

- **FR-127** (SHOULD): “The system SHOULD generate periodic labor market reports for government stakeholders.”

## Notes

- Open question: the reporting period (monthly, quarterly) is not stated.
- Depends on: [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md), [US-141 Schedule Recurring Reports with Automated Distribution](../Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
