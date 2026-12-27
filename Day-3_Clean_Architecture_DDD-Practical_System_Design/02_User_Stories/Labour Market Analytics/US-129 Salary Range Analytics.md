# US-129 Salary Range Analytics

| Field | Value |
|---|---|
| ID | US-129 |
| Title | Salary Range Analytics |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-125 |

## Story

As a Government Official, I want salary range analytics by industry, position and location, so that I can see pay levels across the labour market.

## Acceptance Criteria

1. **Ranges**
   - **Given** job postings carry salary ranges
   - **When** I open salary analytics
   - **Then** I see salary ranges by industry, position and location
2. **Too little data**
   - **Given** a group has very few postings
   - **When** I view it
   - **Then** it is marked as having too little data

## SRS Traceability

- **FR-125** (SHOULD): “The system SHOULD provide salary range analytics by industry, position, and location.”

## Notes

- Assumption: small groups are marked to avoid misleading figures; the threshold is open.
- Depends on: [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
